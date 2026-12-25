# Caso de uso: [intención]

- **Actor y objetivo:** [quién necesita qué y por qué].
- **Lenguaje y ámbito:** [contexto, significado de los términos, traducciones].
- **Entrada y autoridad:** [datos recibidos, identidad verificada y origen del estado actual].
- **Invariante y propietario:** [qué nunca puede ocurrir y quién lo impide].
- **Éxito y rechazo:** [resultado observable y qué permanece intacto].
- **Persistencia y efectos:** [unidad atómica, conflicto, repetición y recuperación].
- **Evidencia:** [caso relevante, prueba existente o limitación].

Ejemplo: una persona autorizada reserva una plaza. El cupo impide superar la capacidad. Con una plaza libre y dos solicitudes distintas, solo una queda confirmada. Repetir la solicitud confirmada devuelve su resultado. Si la notificación falla, la reserva sigue confirmada y solo se reintenta la notificación.
