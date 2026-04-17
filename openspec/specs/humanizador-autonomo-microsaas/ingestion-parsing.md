# Document Ingestion & Parsing Specification

## Purpose

This domain manages the acquisition of source documents from various inputs and their conversion into a structured format suitable for the humanization pipeline.

## Requirements

### Requirement: .docx File Upload

The system MUST allow users to upload `.docx` files directly to the platform.

#### Scenario: Successful .docx Upload

- GIVEN a user is authenticated and has sufficient credits
- WHEN the user uploads a valid `.docx` file
- THEN the system SHALL upload the file to the `documents/raw` Supabase Storage bucket
- AND create a job record in the `jobs` table with status `pending`
- AND link the file path to the job record

#### Scenario: Invalid File Format

- GIVEN a user attempts to upload a file
- WHEN the file extension is not `.docx` (e.g., `.pdf`, `.txt`)
- THEN the system MUST reject the upload
- AND return a validation error "Unsupported file format. Please upload a .docx file."

### Requirement: Google Drive Import

The system MUST integrate with Google Drive to allow users to import documents without manual downloads.

#### Scenario: Google Drive OAuth2 Authorization

- GIVEN a user selects "Import from Google Drive"
- WHEN the user is not yet authorized
- THEN the system SHALL redirect the user to the Google OAuth2 consent screen
- AND request the `https://www.googleapis.com/auth/drive.readonly` scope

#### Scenario: Successful File Import

- GIVEN an authorized user selects a file from the Google Drive picker
- WHEN the user confirms the import
- THEN the system SHALL fetch the file content via the Google Drive API
- AND store the resulting `.docx` file in the `documents/raw` Supabase Storage bucket
- AND create a job record in the `jobs` table with status `pending`

### Requirement: Document Parsing and Structural Preservation

The system MUST extract text from `.docx` files while preserving key structural markers to ensure the final export remains professional.

#### Scenario: Structural Text Extraction

- GIVEN a `.docx` file containing headings, bold text, and italics
- WHEN the parsing engine (using `python-docx`) processes the document
- THEN the system SHALL extract the raw text
- AND map structural elements (e.g., `Heading 1`, `Bold`, `Italic`) to internal metadata tags (e.g., `<h1`, `<b>`, `<i>`)
- AND maintain the relative order of paragraphs and sections

#### Scenario: Large Document Parsing

- GIVEN a document exceeding 100 pages
- WHEN the parsing engine starts processing
- THEN the system SHALL update the job status to `parsing`
- AND stream the processed text to a temporary storage area to avoid memory overflow
