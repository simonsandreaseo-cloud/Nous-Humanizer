# Editor & Export Specification

## Purpose

This domain provides the interface for users to review, edit, and export their humanized documents, ensuring high quality and formatting preservation.

## Requirements

### Requirement: Side-by-Side Diff View

The system MUST provide a visual comparison between the original AI text and the humanized version.

#### Scenario: Diff Visualization

- GIVEN a completed humanization job
- WHEN the user opens the document in the editor
- THEN the system SHALL display two Tiptap editor instances side-by-side:
  - Left: Original text (Read-only)
  - Right: Humanized text (Editable)
- AND highlight significant changes (additions/removals) using a diffing algorithm (e.g., `diff-match-patch`)

### Requirement: Final Document Export

The system MUST allow users to export their final edited content back into a `.docx` file while maintaining styles.

#### Scenario: Successful .docx Export

- GIVEN a user has finished editing the humanized text in Tiptap
- WHEN the user clicks "Export to .docx"
- THEN the system SHALL convert the Tiptap JSON/HTML content back into a `.docx` structure using `python-docx`
- AND re-apply the structural markers (headings, bold, italics) associated with the original document
- AND provide a downloadable file to the user

#### Scenario: Exporting Large Documents

- GIVEN a document with over 200 pages
- WHEN the user requests an export
- THEN the system SHOULD process the export asynchronously in the background
- AND notify the user via a toast notification or email once the file is ready for download
