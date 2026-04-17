// frontend/src/app/page.tsx
import Link from 'next/link'

export default function LandingPage() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen text-center p-6">
      <h1 className="text-6xl font-extrabold tracking-tighter mb-4 bg-gradient-to-r from-emerald-400 to-cyan-500 bg-clip-text text-transparent">
        Humanizador PRO
      </h1>
      <p className="text-xl text-slate-400 max-w-2xl mb-8">
        Convierte textos generados por IA en contenido humano, natural y optimizado para SEO. 
        Soporta documentos de hasta 300 páginas con precisión quirúrgica.
      </p>
      <div className="flex gap-4">
        <Link 
          href="/dashboard" 
          className="px-8 py-3 bg-emerald-500 hover:bg-emerald-600 text-white font-bold rounded-full transition-all transform hover:scale-105"
        >
          Empezar ahora
        </Link>
        <Link 
          href="/pricing" 
          className="px-8 py-3 bg-slate-800 hover:bg-slate-700 text-white font-bold rounded-full transition-all"
        >
          Ver Planes
        </Link>
      </div>
    </div>
  )
}
