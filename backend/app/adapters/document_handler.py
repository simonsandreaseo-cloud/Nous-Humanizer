from abc import ABC, abstractmethod
from typing import List, Dict, Any
from dataclasses import dataclass

@dataclass
class DocumentSegment:
    text: str
    style: str  # 'heading1', 'heading2', 'normal', 'bold', 'italic', etc.
    metadata: Dict[str, Any]

class IDocumentAdapter(ABC):
    @abstractmethod
    def extract_text(self, file_path: str) -> List[DocumentSegment]:
        """Extracts text from a document while preserving structural markers."""
        pass

    @abstractmethod
    def assemble_document(self, segments: List[DocumentSegment], output_path: str) -> str:
        """Reassembles structured segments into a .docx file."""
        pass

# Implementation using python-docx
try:
    from docx import Document
except ImportError:
    Document = None

class DocxAdapter(IDocumentAdapter):
    def extract_text(self, file_path: str) -> List[DocumentSegment]:
        if Document is None:
            raise ImportError("python-docx is not installed. Please run 'pip install python-docx'.")
        
        doc = Document(file_path)
        segments = []
        
        for para in doc.paragraphs:
            if not para.text.strip():
                continue
                
            # Basic style detection
            style = para.style.name
            # We can expand this to detect bold/italic inside runs
            segments.append(DocumentSegment(
                text=para.text,
                style=style,
                metadata={"paragraph_index": len(segments)}
            ))
            
        return segments

    def assemble_document(self, segments: List[DocumentSegment], output_path: str) -> str:
        if Document is None:
            raise ImportError("python-docx is not installed. Please run 'pip install python-docx'.")
            
        doc = Document()
        for seg in segments:
            # Map styles back to docx styles
            style_lower = seg.style.lower()
            if 'heading 1' in style_lower or 'h1' in style_lower:
                doc.add_heading(seg.text, level=1)
            elif 'heading 2' in style_lower or 'h2' in style_lower:
                doc.add_heading(seg.text, level=2)
            elif 'heading 3' in style_lower or 'h3' in style_lower:
                doc.add_heading(seg.text, level=3)
            else:
                # Basic paragraph. In a real impl, we'd parse bold/italic tags here.
                doc.add_paragraph(seg.text)
                
        doc.save(output_path)
        return output_path

