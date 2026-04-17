from fastapi import FastAPI, BackgroundTasks, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from uuid import uuid4

from .schemas.jobs import JobCreateRequest, JobResponse, CreditBalanceResponse
from .core.engine import HumanizationEngine
from .adapters.llm_client import GeminiClient
from .adapters.document_handler import DocxAdapter
from .adapters.storage_client import SupabaseStorageClient
from .core.chunker import ChunkingService

app = FastAPI(title="Humanizador PRO API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency Injection / Singleton Setup
# In a real app, these would be configured via environment variables
storage = SupabaseStorageClient(url="https://xyz.supabase.co", key="service_role_key")
llm = GeminiClient(api_key="gemini-api-key")
doc_adapter = DocxAdapter()
chunker = ChunkingService()
engine = HumanizationEngine(llm, doc_adapter, chunker)

async def run_humanization_job(job_id: str, file_url: str, config: dict):
    try:
        # 1. Update status to 'parsing'
        # (DB call: update jobs set status='parsing' where id=job_id)
        
        # 2. Download file
        content = await storage.download_file("documents", f"{job_id}.docx")
        with open(f"temp_{job_id}.docx", "wb") as f:
            f.write(content)
            
        # 3. Process
        result_segments = await engine.process_document(f"temp_{job_id}.docx", config)
        
        # 4. Assemble & Upload
        output_path = f"processed_{job_id}.docx"
        doc_adapter.assemble_document(result_segments, output_path)
        
        with open(output_path, "rb") as f:
            final_url = await storage.upload_file("documents", f"results/{job_id}.docx", f.read())
            
        # 5. Update status to 'completed'
        # (DB call: update jobs set status='completed', result_file_url=final_url where id=job_id)
        
    except Exception as e:
        # (DB call: update jobs set status='failed', error_message=str(e) where id=job_id)
        print(f"Job {job_id} failed: {e}")

@app.post("/api/jobs", response_model=JobResponse)
async def create_job(request: JobCreateRequest, background_tasks: BackgroundTasks):
    job_id = uuid4()
    
    # Create job in DB (theoretical)
    # db.jobs.insert({id: job_id, status: 'pending', ...})
    
    # Start async process
    background_tasks.add_task(
        run_humanization_job, 
        str(job_id), 
        str(request.file_url) if request.file_url else "", 
        request.dict()
    )
    
    return {
        "id": job_id,
        "status": "pending",
        "progress": 0,
        "created_at": "now" # mock
    }

@app.get("/api/jobs/{job_id}", response_model=JobResponse)
async def get_job_status(job_id: str):
    # Mock DB lookup
    return {
        "id": job_id,
        "status": "humanizing",
        "progress": 45,
        "created_at": "now"
    }

@app.get("/api/credits/balance", response_model=CreditBalanceResponse)
async def get_balance():
    # Mock DB lookup
    return {
        "credits": 100,
        "subscription_status": "premium"
    }

@app.post("/api/jobs/{job_id}/export", response_model=dict)
async def export_job(job_id: str):
    # 1. Fetch the latest humanized content from DB
    # (Mock: In real impl, fetch from job_chunks or a final_content column)
    final_text_segments = [
        {"text": "Este es un documento humanizado profesional.", "style": "Heading 1"},
        {"text": "El contenido ha sido optimizado para sonar natural y orgánico.", "style": "normal"},
        {"text": "Se han eliminado los patrones típicos de la IA.", "style": "normal"},
    ]
    
    # 2. Convert to DocumentSegment objects
    from ..adapters.document_handler import DocumentSegment
    segments = [DocumentSegment(text=s["text"], style=s["style"], metadata={}) for s in final_text_segments]
    
    # 3. Generate .docx
    output_filename = f"final_{job_id}.docx"
    output_path = f"/tmp/{output_filename}"
    doc_adapter.assemble_document(segments, output_path)
    
    # 4. Upload to Storage
    with open(output_path, "rb") as f:
        download_url = await storage.upload_file("documents", f"results/{output_filename}", f.read())
        
    return {"download_url": download_url}

