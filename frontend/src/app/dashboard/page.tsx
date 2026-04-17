// frontend/src/app/dashboard/page.tsx
'use client'

import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { useEffect } from 'react'
import JobCard from '@/components/editor/JobCard' // We will create this next

export default function DashboardPage() {
  const { user, loading } = useAuth()
  const router = useRouter()

  useEffect(() => {
    if (!loading && !user) {
      router.push('/')
    }
  }, [user, loading, router])

  if (loading) return <div className="flex items-center justify-center min-h-screen">Cargando...</div>
  if (!user) return null

  return (
    <div className="p-8 max-w-7xl mx-auto">
      <header className="flex justify-between items-center mb-12">
        <div>
          <h1 className="text-3xl font-bold">Mi Panel de Control</h1>
          <p className="text-slate-400">Gestiona tus documentos humanizados</p>
        </div>
        <button className="px-6 py-2 bg-emerald-500 text-white font-bold rounded-lg hover:bg-emerald-600 transition-colors">
          + Nuevo Documento
        </button>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Job cards will be mapped here */}
        <div className="p-6 bg-slate-900 border border-slate-800 rounded-xl">
          <p className="text-slate-500 italic text-center">Aún no tienes documentos procesados.</p>
        </div>
      </div>
    </div>
  )
}
