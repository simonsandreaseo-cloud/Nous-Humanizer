// frontend/src/app/pricing/page.tsx
import Link from 'next/link'

export default function PricingPage() {
  const whatsappNumber = "584128270565"
  const message = encodeURIComponent("Me interesa adquirir un plan de Humanicer Pro")
  const whatsappUrl = `https://wa.me/${whatsappNumber}?text=${message}`

  const plans = [
    { name: 'Starter', price: '$19', credits: '50,000 palabras', features: ['Humanización básica', 'Soporte email', 'Exportación .docx'] },
    { name: 'Professional', price: '$49', credits: '200,000 palabras', features: ['Humanización Pro', 'Soporte prioritario', 'Exportación .docx', 'Google Drive'] },
    { name: 'Enterprise', price: 'Custom', credits: 'Ilimitado', features: ['Soporte 24/7', 'API Access', 'Gestión de equipo', 'White label'] },
  ]

  return (
    <div className="py-20 px-6 max-w-7xl mx-auto">
      <div className="text-center mb-16">
        <h1 className="text-5xl font-extrabold mb-4 bg-gradient-to-r from-emerald-400 to-cyan-500 bg-clip-text text-transparent">
          Planes Flexibles
        </h1>
        <p className="text-slate-400 text-xl">Elige el plan que mejor se adapte a tu volumen de contenido</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {plans.map((plan) => (
          <div key={plan.name} className="p-8 bg-slate-900 border border-slate-800 rounded-2xl hover:border-emerald-500 transition-all group">
            <h3 className="text-2xl font-bold mb-2">{plan.name}</h3>
            <div className="text-4xl font-black mb-4">{plan.price}</div>
            <p className="text-emerald-400 font-medium mb-6">{plan.credits}</p>
            
            <ul className="space-y-4 mb-8 text-slate-400">
              {plan.features.map(f => (
                <li key={f} className="flex items-center gap-2">
                  <span className="text-emerald-500">✓</span> {f}
                </li>
              ))}
            </ul>
            
            <a 
              href={whatsappUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="block text-center px-6 py-3 bg-emerald-500 hover:bg-emerald-600 text-white font-bold rounded-xl transition-all transform group-hover:scale-105"
            >
              Adquirir Plan
            </a>
          </div>
        ))}
      </div>

      <div className="mt-20 p-8 bg-slate-900/50 border border-slate-800 rounded-3xl text-center">
        <h2 className="text-2xl font-bold mb-4">¿Necesitas algo a medida?</h2>
        <p className="text-slate-400 mb-6">Hablemos sobre las necesidades de tu agencia o empresa</p>
        <a 
          href={whatsappUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 px-8 py-3 bg-slate-800 hover:bg-slate-700 text-white font-bold rounded-full transition-all"
        >
          Contactar Ventas
        </a>
      </div>
    </div>
  )
}
