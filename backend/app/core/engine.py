from typing import List, Dict, Any
from .chunker import ChunkingService
from .prompts import PromptManager
from ..adapters.llm_client import ILLMClient
from ..adapters.document_handler import IDocumentAdapter, DocumentSegment

class HumanizationEngine:
    def __init__(
        self, 
        llm_client: ILLMClient, 
        doc_adapter: IDocumentAdapter,
        chunking_service: ChunkingService
    ):
        self.llm = llm_client
        self.doc_adapter = doc_adapter
        self.chunker = chunking_service
        self.prompts = PromptManager()

    async def process_document(
        self, 
        file_path: str, 
        config: Dict[str, Any]
    ) -> List[DocumentSegment]:
        # 1. Extract
        segments = self.doc_adapter.extract_text(file_path)
        
        # 2. Chunk
        chunks = self.chunker.create_chunks(segments)
        
        processed_chunks = []
        
        # 3. Pipeline (Phase 1 -> Phase 2)
        for chunk in chunks:
            # Combine segment text for LLM
            chunk_text = "\n".join([s.text for s in chunk])
            
            # Phase 1: Humanize
            sys_prompt = self.prompts.get_phase1_prompt(
                config.get("niche", "General"),
                config.get("audience", "General"),
                config.get("notes")
            )
            humanized_text = await self.llm.generate_content(chunk_text, sys_prompt)
            
            # Phase 2: SEO/Polish
            seo_prompt = self.prompts.get_phase2_prompt(
                config.get("lsi_keywords", []),
                config.get("links", [])
            )
            final_text = await self.llm.generate_content(humanized_text, seo_prompt)
            
            # Re-map final_text back to segments (simplified for MVP: 1 chunk = 1 segment)
            # In a real impl, we'd split the final_text to maintain segment structure
            processed_chunks.append(DocumentSegment(
                text=final_text,
                style="normal",
                metadata={"chunk_id": len(processed_chunks)}
            ))
            
        return processed_chunks
