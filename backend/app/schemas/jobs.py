from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List
from uuid import UUID
from datetime import datetime
from enum import Enum

class JobStatus(str, Enum):
    PENDING = "pending"
    PARSING = "parsing"
    HUMANIZING = "humanizing"
    ASSEMBLING = "assembling"
    COMPLETED = "completed"
    FAILED = "failed"

class ChunkStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class JobCreateRequest(BaseModel):
    file_url: Optional[HttpUrl] = None
    drive_file_id: Optional[str] = None
    niche: str = "General"
    audience: str = "Público General"
    notes: Optional[str] = None

class JobResponse(BaseModel):
    id: UUID
    status: JobStatus
    progress: int
    result_file_url: Optional[HttpUrl] = None
    error_message: Optional[str] = None
    created_at: datetime

class ChunkSchema(BaseModel):
    id: UUID
    job_id: UUID
    sequence_id: int
    original_text: str
    humanized_text: Optional[str] = None
    status: ChunkStatus

class CreditBalanceResponse(BaseModel):
    credits: int
    subscription_status: str
