// frontend/src/types/jobs.ts
import { UUID } from 'crypto'

export type JobStatus = 'pending' | 'parsing' | 'humanizing' | 'assembling' | 'completed' | 'failed';

export interface JobResponse {
  id: string;
  status: JobStatus;
  progress: number;
  original_file_url?: string;
  result_file_url?: string;
  error_message?: string;
  created_at: string;
  original_content?: string;
  humanized_content?: string;
}
