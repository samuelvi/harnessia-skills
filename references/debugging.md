# Diagnóstico de fallos

1. **Delimita el síntoma.** Identifica entrada, entorno, estado previo, resultado esperado y observado. Obtén un caso mínimo seguro. Si no puedes reproducirlo, explica qué evidencia falta y qué hipótesis siguen abiertas.
2. **Localiza la primera desviación.** Sigue los datos hacia atrás desde el fallo hasta el primer punto donde se incumple el contrato. Contrasta cada hipótesis con una observación que pueda descartarla. En fallos intermitentes comprueba orden, concurrencia, reloj, caché y dependencias externas antes de añadir esperas o reintentos.
3. **Corrige la causa.** Conserva errores que el llamador debe conocer. Evita capturas vacías, valores inventados y registros que permiten continuar con datos inválidos. Un valor por defecto es correcto si el dato es opcional y el contrato lo define. Por ejemplo, un importe obligatorio ausente no equivale a cero.
4. **Busca vías equivalentes.** Comprueba otros puntos de entrada y consumidores de la misma regla. Si el origen es común, corrígelo allí. Si una vía queda fuera del alcance, informa de ella sin modificarla.
5. **Demuestra el resultado.** Repite el caso original, contrasta un caso válido y comprueba efectos secundarios. Si una hipótesis falla, vuelve a la evidencia. No encadenes parches ni desactives controles para obtener un resultado positivo.

En un diagnóstico de solo lectura termina con causa confirmada o hipótesis, evidencia y siguiente comprobación. Para decidir si conservar una regresión, consulta [testing.md](testing.md).
