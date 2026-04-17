// frontend/src/hooks/useJobs.ts
import { useState, useEffect } from 'react'
import { supabase } from '@/lib/supabase'
import { JobResponse } from '@/types/jobs' // We need to define this type

export function useJobs() {
  const [jobs, setJobs] = useState<JobResponse[]>([])
  const [loading, setLoading] = useState(true)

  const fetchJobs = async () => {
    setLoading(true)
    // In real impl: call our FastAPI backend /api/jobs
    // For MVP/Theoretical: fetch from Supabase directly
    const { data, error } = await supabase
      .from('jobs')
      .select('*')
      .order('created_at', { ascending: false })

    if (!error && data) {
      setJobs(data)
    }
    setLoading(false)
  }

  useEffect(() => {
    fetchJobs()

    // Subscribe to real-time updates on the jobs table
    const channel = supabase
      .channel('jobs-updates')
      .on(
        'postgres_changes', 
        { event: '*', schema: 'public', table: 'jobs' }, 
        (payload) => {
          console.log('Job updated!', payload)
          fetchJobs() // Refresh list on any change
        }
      )
      .subscribe()

    return () => {
      supabase.removeChannel(channel)
    }
  }, [])

  return { jobs, loading, refresh: fetchJobs }
}
