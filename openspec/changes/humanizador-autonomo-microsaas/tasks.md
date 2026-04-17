# Implementation Tasks: Humanizador Autónomo MicroSaaS

This checklist breaks down the implementation of the `humanizador-autonomo-microsaas` change into manageable, executable tasks.

## Phase 1: Infrastructure & Database (Foundation)
- [ ] **1.1 Supabase Database Schema**
    - Implement `profiles` table (user_id, credits, subscription_status).
    - Implement `jobs` table (id, user_id, status, progress, original_file_url, result_file_url, error_message, created_at).
    - Implement `job_chunks` table (id, job_id, sequence_id, original_text, humanized_text, status).
    - Implement `subscriptions` table (user_id, plan_type, stripe_customer_id, expires_at).
    - *Done: Tables created with correct types, constraints, and RLS policies.*
- [ ] **1.2 Supabase Storage Setup**
    - Create `documents` bucket for original and processed `.docx` files.
    - Configure bucket policies for authenticated user access.
    - *Done: Files can be uploaded and downloaded via Supabase client.*
- [ ] **1.3 Google Cloud Project Configuration**
    - Enable Google Drive API.
    - Configure OAuth 2.0 Consent Screen.
    - Generate Client ID and Client Secret.
    - Set authorized redirect URIs for Supabase Auth.
    - *Done: OAuth2 credentials active and tested.*
- [ ] **1.4 Environment Setup**
    - Define `.env` for Frontend (Vercel) and Backend (Render).
    - Setup Gemini API keys and Stripe keys.
    - *Done: All secrets securely stored in environment variables.*

## Phase 2: Backend Core (The Engine)
- [ ] **2.1 Project Scaffolding (Hexagonal)**
    - Setup FastAPI project structure: `/core`, `/adapters`, `/schemas`, `/api`.
    - Configure Pydantic schemas for all API requests/responses.
    - *Done: Boilerplate running with basic health check endpoint.*
- [ ] **2.2 Document Parser (`python-docx`)**
    - Implement `DocumentAdapter` to extract text from `.docx`.
    - Implement logic to identify and preserve structural markers (H1, H2, Bold, Italic).
    - *Done: `.docx` content converted to a structured internal representation.*
- [ ] **2.3 Semantic Chunking with Overlap**
    - Implement `ChunkingService` to split text into segments (~1500 tokens).
    - Implement semantic overlap (include end of previous chunk in current).
    - *Done: Long documents split into coherent, overlapping chunks.*
- [ ] **2.4 Gemini LLM Adapter**
    - Implement `LLMClient` interface.
    - Implement Gemini API integration with exponential backoff.
    - Implement rate-limit handling.
    - *Done: Reliable communication with Gemini API.*
- [ ] **2.5 Humanization Logic (The Prompts)**
    - Implement `PromptManager` for Phase 1 (Humanization) and Phase 2 (SEO/Polish).
    - Integrate "AI-isms Blacklist" and "Burstiness" instructions.
    - *Done: High-quality humanized output from LLM.*
- [ ] **2.6 Job Orchestrator & State Machine**
    - Implement the async loop: `pending` $\rightarrow$ `parsing` $\rightarrow$ `humanizing` $\rightarrow$ `assembling` $\rightarrow$ `completed`.
    - Implement parallel processing of chunks.
    - Implement final assembly and `.docx` generation.
    - *Done: End-to-end pipeline processing a 300-page document asynchronously.*

## Phase 3: Frontend Implementation (The Interface)
- [ ] **3.1 Next.js 16 Setup**
    - Scaffold project with App Router and Tailwind CSS.
    - Setup Supabase Client and Auth provider.
    - *Done: Basic app running and authenticated.*
- [ ] **3.2 Dashboard & Job Management**
    - Build the "New Job" flow (Upload / Google Drive).
    - Implement Job List with real-time status updates via Supabase Realtime.
    - Build Credit Balance display.
    - *Done: Users can start jobs and track progress in real-time.*
- [x] **3.3 Tiptap Advanced Editor**
    - Setup Tiptap editor with essential extensions.
    - Implement Side-by-Side Diff View (Original vs Humanized).
    - Implement content editing and state synchronization with backend.
    - *Done: Professional editorial experience with diff capabilities.*
- [ ] **3.4 Google Drive Integration UI**
    - Build the Drive file picker interface.
    - Implement the OAuth2 consent trigger.
    - *Done: Seamless import from Google Drive.*

## Phase 4: Integration & Monetization
- [ ] **4.1 Manual Sales Flow (WhatsApp)**
    - Implement "Contact Sales" button in Pricing/Credits section.
    - Create direct WhatsApp link to +58 412 8270565 with pre-filled message.
    - *Done: Users can request credits via WhatsApp.*
- [ ] **4.2 Export Pipeline**
    - Implement `POST /export` endpoint to trigger final `.docx` generation.
    - Setup Supabase Storage link for final download.
    - *Done: Humanized text exported back to a professional .docx file.*
- [ ] **4.3 Notification System**
    - Integrate Resend for "Job Completed" emails.
    - Setup trigger upon job state transition to `completed`.
    - *Done: Users are notified when large documents are ready.*

## Phase 5: Verification & Polishing
- [ ] **5.1 Backend Testing**
    - Write unit tests for `ChunkingService` and `DocumentAdapter`.
    - Write integration tests for the full Job Pipeline.
    - *Done: Core logic verified via Pytest.*
- [ ] **5.2 Frontend Testing**
    - Write E2E tests for the "Upload $\rightarrow$ Humanize $\rightarrow$ Edit $\rightarrow$ Export" flow using Playwright.
    - *Done: Critical user paths verified.*
- [ ] **5.3 Performance & UI Polish**
    - Optimize Tiptap rendering for very large documents.
    - Final CSS polish for a "Premium" feel.
    - *Done: Production-ready UI/UX.*
