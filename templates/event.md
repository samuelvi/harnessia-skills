# Evento: [hecho en pasado]

Determina si es un hecho interno, registro autoritativo, mensaje público o asiento de auditoría. Define productor y consumidores. No envíes el objeto interno completo como contrato público.

```json
{
  "eventId": "evt-17",
  "type": "SeatsReserved",
  "schemaVersion": 1,
  "stream": "capacity/session-07",
  "revision": 3,
  "occurredAt": "2026-01-15T10:00:00Z",
  "causationId": "cmd-42",
  "correlationId": "flow-05",
  "data": {"reservationId": "r-09", "quantity": 1}
}
```

- **Decisión:** [qué comando e invariante produjeron el hecho; cómo se autoriza al actor].
- **Persistencia:** [lote atómico, revisión esperada, clave idempotente y respuesta repetida].
- **Lectura:** [vista, posición de suscripción y retraso aceptable]. La revisión de un flujo no ordena todos los flujos.
- **Fallo:** [duplicado, hueco, consumidor caído, mensaje inválido y recuperación].
- **Evolución:** [lector histórico, dato ausente, compatibilidad y tratamiento de información sensible].
- **Reproducción:** [estado esperado, efectos suprimidos y comparación con una reconstrucción independiente].
