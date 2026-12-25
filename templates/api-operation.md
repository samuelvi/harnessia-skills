# Operación de API: [nombre]

Describe el contrato público por separado de la implementación. Adapta códigos y nomenclatura al protocolo vigente. No publiques versiones nuevas por defecto.

| Decisión | Ejemplo de escritura | Ejemplo de lectura |
| --- | --- | --- |
| Operación | `POST /sessions/{id}/reservations` | `GET /sessions/{id}/availability` |
| Actor | Identidad autenticada con permiso de reserva | Identidad con permiso de consulta |
| Entrada | `quantity` positiva, clave de idempotencia | Identificador y ámbito autorizado |
| Caso de uso | `ReserveSeats` | `GetAvailability` |
| Puerto | Añadir hechos con revisión esperada o guardar estado condicionalmente | Obtener una vista mínima filtrada por ámbito |
| Éxito | `201` con referencia y revisión confirmada | `200` con plazas disponibles y revisión observada |
| Error | `422` cantidad inválida, `409` conflicto o clave reutilizada con otra intención | Ausencia o acceso denegado según política de divulgación |

Ejemplo de error de formulario:

```json
{"code":"invalid_quantity","violations":[{"path":"quantity","message":"Indica al menos una plaza."}]}
```

Comprueba que el cliente asocia el error al campo adecuado y conserva los demás valores. Distingue el código estable del texto traducido. Verifica documentación, serialización, consumidores, autorización por recurso y reintentos. Una vista retrasada no debe invalidar la confirmación de escritura.
