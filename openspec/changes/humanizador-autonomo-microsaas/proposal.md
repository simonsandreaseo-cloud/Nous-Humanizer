# Proposal: Humanizador Autónomo MicroSaaS

## Intent

Transition the "Humanization" feature from the Nous app into a standalone, scalable MicroSaaS. The goal is to provide a professional service capable of asynchronously processing large documents while maintaining formatting and bypassing AI detection.

## Scope

### In Scope
- **Backend Worker**: FastAPI application with `python-docx` parsing, asynchronous job state machine, and Gemini LLM adapters.
- **Frontend**: Next.js 16 application featuring a Tiptap editor with Diff view and Supabase Realtime progress tracking.
- **Infra & Integrations**: Supabase (DB/Auth/Storage), Google Drive OAuth2, Stripe credit-based billing, and Vercel/Render deployment pipelines.

### Out of Scope
- Support for PDF or other non-text/docx formats in V1.
- Native mobile applications.
- Enterprise SSO / SAML integration.

## Capabilities

### New Capabilities
- `document-parsing`: Semantic chunking of large documents with overlap.
- `humanization-engine`: LLM processing with "Burstiness" and "AI-isms Blacklist" prompting.
- `job-orchestration`: Asynchronous lifecycle management (Pending $\rightarrow$ Processing $\rightarrow$ Completed/Failed).
- `credit-system`: Stripe-integrated credit ledger for monetization.
- `document-editor`: Rich text editor with side-by-side diff comparison.
- `external-storage-integration`: Google Drive OAuth2 flow for seamless imports.

### Modified Capabilities
- None

## Approach

- **Processing Pipeline**: "Chunk-Process-Reassemble" strategy. Documents are split into semantic segments with overlap to preserve context, processed in parallel/sequence, and merged.
- **AI Detectability**: Specialized prompting layer implementing burstiness (varying sentence length) and a strict blacklist of common AI transition words.
- **Architecture**: Hexagonal Architecture in the backend to decouple the core domain from the LLM provider (Gemini) and persistence layer (Supabase).
- **Monetization**: Credit-based flow: Stripe Payment $\rightarrow$ Credit Accrual $\rightarrow$ Job Consumption.

## Affected Areas

| Area | Impact | Description |
|------|--------|-------------|
| `backend/worker/` | New | FastAPI worker for async processing. |
| `frontend/app/` | New | Next.js 16 frontend and Tiptap integration. |
| `supabase/` | New | Database schema, RLS policies, and storage buckets. |
| `infra/` | New | Vercel (Frontend) and Render (Worker) configs. |

## Risks

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| LLM Rate Limits | High | Implement Redis-backed queueing and exponential backoff. |
| Formatting Loss | Medium | Use `python-docx` for style preservation; map to Tiptap nodes. |
| Worker Stability | Medium | Render background worker health checks and auto-restarts. |

## Rollback Plan

- **Infrastructure**: Deployment to `staging` before `production`.
- **Database**: Supabase migration versioning and snapshots for quick restoration.
- **Code**: Git-based rollbacks to previous stable tags on Vercel/Render.

## Dependencies

- Google Cloud Console (Gemini API, OAuth2).
- Stripe Account (Payment Gateway).
- Supabase Project.
- Render Account (Worker hosting).

## Success Criteria

- [ ] Successfully humanize documents > 10k words without timeouts.
- [ ] Humanized output bypasses primary AI detectors (GPTZero/Originality).
- [ ] End-to-end flow: Payment $\rightarrow$ Credit $\rightarrow$ Humanize $\rightarrow$ Export.
- [ ] Document styles (bold, italics) preserved in the final export.
