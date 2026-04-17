'use client'

import React, { useEffect, useState } from 'react'
import { useEditor, EditorContent } from '@tiptap/react'
import StarterKit from '@tiptap/starter-kit'
import Link from '@tiptap/extension-link'
import { diff_match_patch } from 'diff-match-patch'
import { JobResponse } from '@/types/jobs'

interface DiffEditorProps {
  job: JobResponse
  onSave: (content: string) => Promise<void>
}

export default function DiffEditor({ job, onSave }: DiffEditorProps) {
  const dmp = new diff_match_patch()
  const [originalText, setOriginalText] = useState(job.original_content || '')
  const [humanizedText, setHumanizedText] = useState(job.humanized_content || '')
  const [diffs, setDiffs] = useState<any[]>([])
  const [isSaving, setIsSaving] = useState(false)

  const editor = useEditor({
    extensions: [
      StarterKit,
      Link.configure({
        openOnClick: false,
      }),
    ],
    content: job.humanized_content || '',
    onUpdate: ({ editor }) => {
      setHumanizedText(editor.getHTML())
    },
    editorProps: {
      attributes: {
        class: 'prose prose-invert max-w-none focus:outline-none min-h-[500px] p-4',
      },
    },
  })

  useEffect(() => {
    if (job.original_content) setOriginalText(job.original_content)
    if (job.humanized_content) {
      setHumanizedText(job.humanized_content)
      editor?.commands.setContent(job.humanized_content)
    }
  }, [job, editor])

  useEffect(() => {
    const diffs = dmp.diff_main(originalText, humanizedText)
    dmp.diff_cleanupEfficiency(diffs)
    setDiffs(diffs)
  }, [originalText, humanizedText, dmp])

  const handleSave = async () => {
    if (!editor) return
    setIsSaving(true)
    try {
      await onSave(editor.getHTML())
    } catch (error) {
      console.error('Failed to save content:', error)
    } finally {
      setIsSaving(false)
    }
  }

  const renderDiff = (diffs: any[]) => {
    return diffs.map((part, index) => {
      const [type, text] = part
      if (type === 0) return <span key={index}>{text}</span>
      if (type === -1) return <span key={index} className="bg-red-500/30 text-red-200 line-through px-0.5 rounded">{text}</span>
      if (type === 1) return <span key={index} className="bg-emerald-500/30 text-emerald-200 px-0.5 rounded">{text}</span>
      return null
    })
  }

  if (!editor) return null

  return (
    <div className="flex flex-col h-full space-y-4">
      <div className="flex justify-between items-center">
        <h2 className="text-xl font-bold text-white">Revisión de Humanización</h2>
        <button
          onClick={handleSave}
          disabled={isSaving}
          className="px-4 py-2 bg-emerald-500 text-white font-bold rounded-lg hover:bg-emerald-600 disabled:opacity-50 transition-all"
        >
          {isSaving ? 'Guardando...' : 'Guardar Cambios'}
        </button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 h-full">
        {/* Left Pane: Original Text (Read Only) */}
        <div className="flex flex-col space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Texto Original</span>
          <div className="bg-slate-900 border border-slate-800 rounded-xl p-4 h-full overflow-auto prose prose-invert max-w-none">
            <div className="whitespace-pre-wrap text-slate-300">
              {renderDiff(diffs)}
            </div>
          </div>
        </div>

        {/* Right Pane: Humanized Text (Editable) */}
        <div className="flex flex-col space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Texto Humanizado (Editable)</span>
          <div className="bg-slate-800/50 border border-slate-700 rounded-xl h-full overflow-auto">
            <EditorContent editor={editor} />
          </div>
        </div>
      </div>
    </div>
  )
}
