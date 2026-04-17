// frontend/src/hooks/useEditorSync.ts
import { useState } from 'react'

export function useEditorSync(jobId: string) {
  const [isSaving, setIsSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const saveContent = async (content: string) => {
    setIsSaving(true)
    setError(null)
    try {
      const response = await fetch(`/api/jobs/${jobId}/content`, {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ content }),
      })

      if (!response.ok) {
        throw new Error(`Error saving content: ${response.statusText}`)
      }

      return await response.json()
    } catch (err: any) {
      setError(err.message)
      throw err
    } finally {
      setIsSaving(false)
    }
  }

  return { saveContent, isSaving, error }
}
