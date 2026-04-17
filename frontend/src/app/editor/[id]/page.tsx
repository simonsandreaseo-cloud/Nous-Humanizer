// frontend/src/app/editor/[id]/page.tsx
'use client'

import { useEffect, useState } from 'react'
import { useParams } from 'next/navigation'
import DiffEditor from '@/components/editor/DiffEditor'
import ExportButton from '@/components/editor/ExportButton'
import { useEditorSync } from '@/hooks/useEditorSync'
import { JobResponse } from '@/types/jobs'

export default function EditorPage() {
  const { id } = useParams()
  const [job, setJob] = useState<JobResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const { saveContent, isSaving, error } = useEditorSync(id as string)

  useEffect(() => {
    async function fetchJobData() {
      try {
        // Mocking the fetch from backend /api/jobs/{id}
        // In a real app: const res = await fetch(`/api/jobs/${id}`)
        const mockJob: JobResponse = {
          id: id as string,
          status: 'completed',
          progress: 100,
          created_at: new Date().toISOString(),
          original_content: 'This is the original text that needs to be humanized. It has some AI-like markers and lacks burstiness.',
          humanized_content: 'Here is the humanized version of the text. It feels more natural, uses varied sentence lengths, and avoids common AI patterns.',
        }
        setJob(mockJob)
      } catch (err) {
        console.error('Failed to fetch job:', err)
      } finally {
        setLoading(false)
      }
    }

    fetchJobData()
  }, [id])

  if (loading) return <div className="flex items-center justify-center min-h-screen text-white">Cargando editor...</div>
  if (!job) return <div className="flex items-center justify-center min-h-screen text-white">No se encontró el documento.</div>

  return (
    <div className="min-h-screen bg-slate-950 text-slate-200 p-6 lg:p-12">
      <div className="max-w-7xl mx-auto h-full flex flex-col">
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold text-white">Editor de Humanización</h1>
            <p className="text-slate-400">Revisa y ajusta el resultado final antes de exportar</p>
          </div>
          <ExportButton jobId={id as string} />
        </div>

        {error && (
          <div className="mb-4 p-4 bg-red-500/20 border border-red-500/50 text-red-200 rounded-lg">
            {error}
          </div>
        )}
        <DiffEditor 
          job={job} 
          onSave={async (content) => {
            await saveContent(content)
          }} 
        />
      </div>
    </div>
  )
}
