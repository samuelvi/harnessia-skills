# CQRS, eventos y auditoría

Separa modelos de lectura y escritura cuando cambien por motivos distintos. Separar métodos de consulta y modificación por sí solo no exige modelos independientes. CQRS no exige dos bases de datos, mensajería asíncrona ni Event Sourcing.

## Determinar la fuente de verdad

Rastrea una escritura, la consulta posterior y una recuperación tras reinicio. ¿Qué lee el proceso para decidir la siguiente modificación? Un archivo o tabla llamado `events` no demuestra que sea la autoridad.

| Necesidad | Elección inicial | Garantía que verificar |
| --- | --- | --- |
| Formulario y lectura de la misma entidad | Estado actual y consulta directa | Validación, permisos y concurrencia |
| Listado con filtros o vistas distintas del modelo de escritura | Comandos y consultas con proyecciones SQL sobre la misma base | Ámbito, orden estable, paginación y coste |
| Publicar cambios sin perder mensajes | Estado y bandeja de salida en una transacción | Reintentos, duplicados y retraso |
| Reconstruir decisiones y estado histórico | [Event Sourcing](event-sourcing.md) si compensa | Reproducción determinista y evolución histórica |

## Ejemplo: estado actual con eventos

`ReservarPlazas` carga la raíz, aplica la regla y guarda el estado con control de concurrencia. Puede devolver el identificador y la revisión confirmada. La consulta `Disponibilidad` usa una vista con los campos que necesita, sin reconstruir el agregado. El adaptador traduce filtros y respuesta. Un bus es opcional.

- El evento de dominio expresa un hecho interno pasado. El mensaje de integración es un contrato público explícito, estable y con los datos mínimos. Una entrada de auditoría registra quién hizo qué y cuándo, según política. No son intercambiables.
- Si estado y auditoría deben ser indivisibles, verifica que ambos participan en la misma transacción física. `flush`, un bus síncrono o un middleware configurado no lo demuestran. Comprueba también caminos que omiten el bus.
- Si hay publicación remota, escribe la intención de publicación en la misma transacción que el estado. Un emisor posterior puede publicar dos veces si falla antes de registrar el envío. El consumidor debe deduplicar de forma atómica con su efecto o usar una clave idempotente del proveedor.
- Si una vista se actualiza después, especifica la demora tolerable y la experiencia tras escribir: respuesta confirmada, revisión mínima o estado pendiente. No prometas lectura inmediata desde una réplica sin comprobarla.

## Qué comprobar

Traza el resultado si falla el guardado, el registro de auditoría, la publicación o el consumidor. Distingue un rechazo sin cambios de una escritura confirmada con notificación pendiente. Verifica que un fallo opcional de comunicación no incita al cliente a repetir una operación ya confirmada.
