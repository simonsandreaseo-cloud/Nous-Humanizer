from typing import List
from ..adapters.document_handler import DocumentSegment

class ChunkingService:
    def __init__(self, tokens_per_chunk: int = 1500, overlap_paragraphs: int = 1):
        self.tokens_per_chunk = tokens_per_chunk
        self.overlap_paragraphs = overlap_paragraphs

    def create_chunks(self, segments: List[DocumentSegment]) -> List[List[DocumentSegment]]:
        """
        Splits document segments into chunks with semantic overlap.
        """
        chunks = []
        current_chunk = []
        current_length = 0
        
        # Approximation: 1 word ~= 1.3 tokens
        for i, seg in enumerate(segments):
            seg_len = len(seg.text.split()) * 1.3
            
            if current_length + seg_len > self.tokens_per_chunk and current_chunk:
                chunks.append(current_chunk)
                
                # Create overlap: start next chunk with previous N paragraphs
                overlap = segments[max(0, i - self.overlap_paragraphs):i]
                current_chunk = list(overlap)
                current_length = sum(len(s.text.split()) * 1.3 for s in overlap)
            
            current_chunk.append(seg)
            current_length += seg_len
            
        if current_chunk:
            chunks.append(current_chunk)
            
        return chunks
