// frontend/src/components/editor/ExportButton.tsx
'use client'

import { useState } from 'react'

interface ExportButtonProps {
  jobId: string
}

export default function ExportButton({ jobId }: ExportButtonProps) {
  const [isExporting, setIsExporting] = useState(false)

  const handleExport = async () => {
    setIsExporting(true)
    try {
      const response = await fetch(`/api/jobs/${jobId}/export`, {
        method: 'POST',
      })
      const data = await response.json()
      
      if (data.download_url) {
        window.open(data.download_url, '_blank')
      }
    } catch (error) {
      console.error('Export failed:', error)
      alert('Error al exportar el documento')
    } finally {
      setIsExporting(false)
    }
  }

  return (
    <button 
      onClick={handleExport}
      disabled={isExporting}
      className="px-6 py-2 bg-emerald-500 hover:bg-emerald-600 disabled:bg-slate-600 text-white font-bold rounded-lg transition-all flex items-center gap-2"
    >
      {isExporting ? (
        <>
          <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
          Exportando...
        </>
      ) : (
        <>
          <span>Descargar .docx</span>
        </>
      )}
    </button>
  )
}
