# Design: Humanizador Autónomo MicroSaaS

## Technical Approach

The system implements an asynchronous "Chunk-Process-Reassemble" pipeline to handle large document humanization (up to 300 pages) without timeouts. The architecture separates the user-facing frontend (Next.js) from the heavy-lifting worker (FastAPI) using a state-driven orchestration managed in Supabase.

The core strategy involves parsing `.docx` files into semantic chunks with overlap, processing these chunks in parallel via Gemini LLM with a strict human-persona prompt, and reassembling them while preserving original structural markers (bold, italics, headings).

## Architecture Decisions

| Decision | Choice | Alternatives | Rationale |
|----------|--------|-------------|------------|
| **Job Execution** | Asynchronous State Machine | Synchronous API | Processing 100+ pages takes minutes; async prevents timeouts and allows recovery. |
| **Text Splitting** | Semantic Chunking w/ Overlap | Fixed-length splitting | Preserves context and continuity; avoids "seams" or repetition at chunk boundaries. |
| **Backend Pattern** | Hexagonal Architecture | Layered Architecture | Decouples core humanization logic from Gemini API and Supabase, easing future LLM swaps. |
| **Real-time Updates** | Supabase Realtime | Polling / WebSockets | Native integration with Postgres; reduces backend complexity for progress tracking. |
| **Editor UI** | Side-by-Side Tiptap Diff | Single Editor | Professional review experience; allows users to verify humanization quality against source. |
| **Monetization** | Credit-based Ledger | Subscription-based | Aligns cost with usage (LLM tokens); easier for occasional high-volume users. |

## Data Flow

```mermaid
graph TD
    User[User] -->|Upload .docx| FE[Frontend: Next.js]
    FE -->|Store File| SS[Supabase Storage]
    FE -->|Create Job| DB[(Supabase DB)]
    DB -->|Trigger/Poll| BW[Backend Worker: FastAPI]
    BW -->|Parse| DX[python-docx]
    DX -->|Chunked Text| LLM[Gemini API]
    LLM -->|Humanized Text| BW
    BW -->|Update Status/Progress| DB
    DB -->|Real-time Event| FE
    FE -->|Edit Content| DB
    FE -->|Request Export| BW
    BW -->|Generate .docx| DX
    DX -->|Final File| SS
    SS -->|Download| User
```

## File Changes

### Backend (FastAPI)
| File | Action | Description |
|------|--------|-------------|
| `backend/main.py` | Create | Entry point and API route definitions. |
| `backend/core/domain/job.py` | Create | Job state machine and domain entities. |
| `backend/core/domain/humanizer.py` | Create | Humanization logic and persona prompt management. |
| `backend/adapters/llm/gemini.py` | Create | Adapter for Google Gemini API. |
| `backend/adapters/persistence/supabase.py` | Create | Supabase DB and Storage interactions. |
| `backend/adapters/parser/docx.py` | Create | `python-docx` wrapper for parsing and exporting. |
| `backend/worker/main.py` | Create | Background processing loop and retry logic. |

### Frontend (Next.js)
| File | Action | Description |
|------|--------|-------------|
| `frontend/app/dashboard/page.tsx` | Create | Job listing and credit management. |
| `frontend/app/editor/[id]/page.tsx` | Create | Tiptap side-by-side editor with diff view. |
| `frontend/components/editor/DiffEditor.tsx` | Create | Wrapper for Tiptap instances and diffing logic. |
| `frontend/hooks/useJobRealtime.ts` | Create | Supabase Realtime subscription hook. |
| `frontend/store/jobStore.ts` | Create | Zustand store for active job state. |

## Interfaces / Contracts

### Database Schema (PostgreSQL)

```sql
-- User profiles and credits
CREATE TABLE profiles (
    id UUID PRIMARY KEY REFERENCES auth.users(id),
    email TEXT,
    credits INTEGER DEFAULT 0,
    stripe_customer_id TEXT,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Job lifecycle tracking
CREATE TABLE jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES profiles(id),
    status TEXT CHECK (status IN ('pending', 'parsing', 'humanizing', 'assembling', 'completed', 'failed')),
    progress_percentage INTEGER DEFAULT 0,
    raw_file_path TEXT,
    processed_file_path TEXT,
    error_log TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Processed chunks for recovery and editor
CREATE TABLE job_chunks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id UUID REFERENCES jobs(id) ON DELETE CASCADE,
    sequence INTEGER,
    original_text TEXT,
    humanized_text TEXT,
    status TEXT CHECK (status IN ('pending', 'processed', 'failed')),
    UNIQUE(job_id, sequence)
);

-- Credit ledger
CREATE TABLE credit_transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES profiles(id),
    amount INTEGER,
    type TEXT CHECK (type IN ('topup', 'consumption')),
    stripe_payment_id TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

### API Contracts

**POST `/api/jobs`**
- Request: `{ file: File, metadata: { ... } }`
- Response: `201 { job_id: "...", estimated_credits: 20 }`

**GET `/api/jobs/{id}`**
- Response: `200 { status: "humanizing", progress: 45, error: null }`

**PATCH `/api/jobs/{id}/content`**
- Request: `{ content: "updated text..." }`
- Response: `200 { success: true }`

**POST `/api/jobs/{id}/export`**
- Response: `202 { export_id: "...", status: "processing" }`

## Testing Strategy

| Layer | What to Test | Approach |
|-------|-------------|----------|
| Unit | Parsing logic, Chunking, Prompt formatting | Pytest for backend, Jest for frontend. |
| Integration | Supabase $\rightarrow$ Worker $\rightarrow$ Gemini loop | Integration tests using a test DB and Gemini mock. |
| E2E | Upload $\rightarrow$ Humanize $\rightarrow$ Edit $\rightarrow$ Export | Playwright flow covering the full user journey. |

## Migration / Rollout

- **Phase 1**: Deploy Supabase schema and Auth.
- **Phase 2**: Deploy Backend Worker to Render and verify Gemini integration.
- **Phase 3**: Deploy Frontend to Vercel and connect to Worker API.
- **Phase 4**: Enable Stripe webhooks for live credit top-ups.
- No data migration required (greenfield project).

## Open Questions

- [ ] Determine the optimal chunk size for Gemini's context window to minimize API calls while maximizing quality.
- [ ] Verify if `python-docx` can preserve complex tables or if they should be simplified.
