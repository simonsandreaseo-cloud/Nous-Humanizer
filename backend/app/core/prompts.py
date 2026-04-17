from typing import Dict, Optional

class PromptManager:
    @staticmethod
    def get_phase1_prompt(niche: str, audience: str, notes: Optional[str] = None) -> str:
        """
        Returns the prompt for Phase 1: Humanization.
        """
        return f"""
        --- PERSONA: REDACTOR HUMANO AUTÉNTICO ---
        Escribe de forma natural. IMPORTANTE: El texto humanizado DEBE tener la misma longitud que el original o similar. PROHIBIDO RESUMIR O ELIMINAR SECCIONES.
        
        --- CONTEXTO ---
        Nicho/Tópico: {niche}
        Público Objetivo: {audience}
        Notas Adicionales: {notes or 'N/A'}
        
        --- REGLAS DE HUMANIZACIÓN ---
        1. ESTILO "REDACTOR COTIDIANO": Sé simple, directo y no condescendiente.
        2. COHERENCIA NATURAL: Rompe la coherencia lineal perfecta. Permite pequeños saltos conceptuales.
        3. CONECTORES ORGÁNICOS: Evita "En consecuencia", "Por añadidura". Usa "Entonces", "Así que", "Además".
        4. MORFOSINTAXIS: Mezcla oraciones cortas con largas.
        5. PROHIBICIÓN DE VOZ PASIVA: Prefiere la voz activa.
        6. PUNTUACIÓN HUMANA: No abuses del punto y seguido.
        7. BLACKLIST: Prohibido usar palabras como 'delve', 'comprehensive', 'testament', 'en el mundo digital de hoy'.
        8. BURSTINESS: Alterna deliberadamente el ritmo de las frases.
        
        --- TAREA ---
        Aplica estas reglas al texto proporcionado. Mantén intacta la estructura HTML/Marcadores.
        """.strip()

    @staticmethod
    def get_phase2_prompt(lsi_keywords: List[str], links: List[Dict[str, str]]) -> str:
        """
        Returns the prompt for Phase 2: SEO and Polish.
        """
        links_text = ", ".join([f"[{l['anchor']}]({l['url']})" for l in links])
        return f"""
        --- TAREA: OPTIMIZACIÓN SEO Y REVISIÓN ---
        Estás revisando un fragmento de un artículo ya humanizado.
        
        1. TAREA SEO: Inserta los enlaces y keywords LSI de forma natural.
        2. TAREA REVISIÓN: Corrige ÚNICAMENTE errores gramaticales graves.
        
        --- REGLAS CRÍTICAS ---
        * NO RESUMAS.
        * NO "MEJORES" EL ESTILO HUMANO: Mantén el tono simple y cotidiano.
        * ENLACES: Usa estos enlaces si son pertinentes: {links_text}.
        * LSI: Integra estas keywords: {', '.join(lsi_keywords)}.
        """.strip()
