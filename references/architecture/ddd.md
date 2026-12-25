# DDD: descubrir el modelo antes de diseñar clases

Aplica Domain-Driven Design donde las decisiones de negocio importan más que almacenar datos. Primero resuelve el significado. Un CRUD puede compartir lenguaje con el dominio sin requerir agregados complejos.

## Del relato al límite

1. Pide o extrae un escenario real y otro que deba rechazarse. Escribe quién intenta qué, qué hechos conoce y por qué podría fallar. Usa el vocabulario de quienes toman la decisión.
2. Si hay incertidumbre, ordena hechos pasados en una línea temporal. Para cada uno localiza intención, actor, regla, decisión y consecuencia. Separa observaciones de políticas propuestas. Un taller de EventStorming no obliga a almacenar eventos.
3. Detecta términos que cambian de significado, autoridad o ritmo de cambio. Marca el contexto delimitado que decide cada regla. Distingue el subdominio del problema de los límites concretos del modelo. Un contexto puede vivir en un módulo del mismo proceso.
4. Mapea relaciones: quién publica qué contrato, quién consume y quién traduce. Si un proveedor modela otra realidad, coloca la traducción en el límite. Comparte un núcleo solo cuando ambas partes acepten evolucionarlo juntas.

## Elegir el agregado

Formula la invariante como una afirmación que debe seguir siendo cierta tras cada escritura, incluidas las concurrentes. El agregado es la menor unidad que puede preservarla atómicamente. No equivale al árbol de relaciones de una base de datos.

- Una entidad conserva identidad en el tiempo. Un objeto valor se compara por su significado y se construye válido. No envuelvas cada primitivo por sistema.
- Expón operaciones de intención en la raíz y protege las transiciones internas. Usa identificadores para otros agregados. Si una regla siempre exige modificar dos raíces a la vez, revisa el límite o explicita la transacción real.
- Mantén en el dominio las decisiones puras. El caso de uso coordina identidad, autorización, tiempo, repositorios y efectos externos. Un servicio de dominio solo se justifica si la política no tiene propietario natural.
- Define compensación y plazo para reglas que toleran demora. No sustituyas una invariante estricta por consistencia eventual sin acordarlo.

## Ejemplo: plazas de una sesión

En **Aforo**, «confirmada» consume una plaza. En **Facturación**, «pagada» indica que se ha recibido dinero. No uses un único estado para ambos. La raíz `CupoDeSesion` acepta `ReservarPlazas` si la cantidad es positiva, la referencia es nueva y hay capacidad. Dos solicitudes concurrentes para la última plaza no pueden confirmarse ambas. Usa una escritura condicional, un bloqueo acotado o una revisión esperada; una comprobación previa en pantalla no basta.

`PlazasReservadas` comunica un hecho. El contexto de notificaciones puede reintentar un envío sin modificar el aforo. Una cancelación posterior libera plazas mediante otra decisión explícita, no eliminando la reserva original.

Comprueba el caso válido, el límite exacto, el rechazo sin cambios y el conflicto concurrente según el riesgo. Para concretarlo usa la [ficha de caso de uso](../../templates/use-case.md).
