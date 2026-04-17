# Job Orchestration & State Machine Specification

## Purpose

This domain manages the asynchronous lifecycle of a humanization job, ensuring reliability, visibility, and recovery from failures.

## Requirements

### Requirement: Job Lifecycle Management

The system MUST implement a strict state machine to track the progress of every document processing job.

#### Scenario: Happy Path Lifecycle

- GIVEN a new job is created
- WHEN the job enters the queue
- THEN the system SHALL transition the status through the following sequence:
  `pending` $\rightarrow$ `parsing` $\rightarrow$ `humanizing` $\rightarrow$ `assembling` $\rightarrow$ `completed`
- AND update the `updated_at` timestamp at each transition

#### Scenario: Job Failure

- GIVEN a job is in any processing state (`parsing`, `humanizing`, `assembling`)
- WHEN an unrecoverable error occurs (e.g., LLM API failure after retries, file corruption)
- THEN the system MUST transition the status to `failed`
- AND record the error message in the `error_log` column of the job record

### Requirement: Real-time Progress Tracking

The system MUST provide live updates to the frontend regarding the progress of the job.

#### Scenario: Progress Update Stream

- GIVEN a user is viewing the job status page
- WHEN the worker completes a chunk or transitions a state
- THEN the system SHALL update the `progress_percentage` in the `jobs` table
- AND the frontend MUST receive this update in real-time via Supabase Realtime (Postgres Changes)

### Requirement: Failure Recovery and Retries

The system MUST be resilient to transient failures, particularly from external LLM APIs.

#### Scenario: Transient Error Retry

- GIVEN a chunk processing request fails due to a rate limit (HTTP 429) or temporary server error (HTTP 5xx)
- WHEN the worker detects the failure
- THEN the system SHALL implement an exponential backoff retry strategy (up to 3 attempts)
- AND only mark the chunk as failed if all retry attempts are exhausted

#### Scenario: Partial Job Recovery

- GIVEN a job that failed during the `humanizing` phase
- WHEN the user requests a "Retry"
- THEN the system SHOULD attempt to resume from the last successfully processed chunk rather than restarting the entire document from scratch
