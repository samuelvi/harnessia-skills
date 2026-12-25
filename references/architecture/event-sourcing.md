# Event Sourcing: decidir, registrar y reconstruir

Aquí la secuencia ordenada de hechos aceptados es la fuente de verdad de cada flujo. El estado se obtiene al aplicar esos hechos. Si se recupera cargando filas actuales y los eventos solo sirven para auditoría, usa [estado con eventos](cqrs.md).

## Cuándo merece el coste

Exige una necesidad concreta de reconstrucción histórica, correcciones temporales o nuevas proyecciones desde hechos almacenados. Compara con tablas de estado más auditoría. Incluye coste de retención, compatibilidad de lectores, tiempo de recuperación, soporte y tratamiento de datos sensibles. Aplica la decisión al contexto que la necesita, no a toda la plataforma.

## Camino de escritura

1. Identifica actor, ámbito, agregado, intención e identificador idempotente. Autoriza antes de devolver resultados previos. Vincula la clave al ámbito y al contenido de la solicitud. Una repetición idéntica devuelve el resultado original; una clave reutilizada con otra intención se rechaza.
2. Carga la secuencia ordenada del agregado, opcionalmente desde una instantánea compatible más los eventos posteriores. Rechaza huecos o datos desconocidos que afecten al estado. La revisión del flujo no es la versión del esquema.
3. Separa `decide(estado, comando)` de `apply(estado, evento)`. La decisión valida reglas actuales y produce hechos o un rechazo. La aplicación reconstruye sin reevaluar políticas actuales ni consultar red, reloj o aleatoriedad. Guarda valores históricos necesarios, como el importe realmente aplicado.
4. Añade el lote atómicamente con revisión esperada. Guarda resultado idempotente e intención de entrega en la misma frontera o usa una suscripción duradera del almacén. Ante conflicto, busca primero el resultado de la misma petición. Si no existe, recarga y reevalúa solo cuando lo permita el contrato. No reenvíes ciegamente eventos calculados sobre un estado obsoleto.
5. Devuelve identificador y revisión confirmada. Una proyección retrasada no debe decidir si la última plaza sigue disponible.

## Proyecciones y recuperación

- Distingue posición de suscripción y revisión por flujo. Mantén cursor por consumidor o partición. Actualiza vista y cursor de forma atómica o haz la aplicación idempotente. No avances sobre un hueco. Aísla y diagnostica eventos ilegibles sin descartarlos en silencio.
- Para reconstruir, crea una vista paralela desde el origen, bloquea efectos externos, alcanza una posición de referencia y compara totales e invariantes con la anterior. Alcanza la cola actual antes de cambiar lectores. Conserva el camino de vuelta hasta verificar el cambio.
- Las instantáneas son una optimización desechable. Verifica que reconstruir con y sin ellas produce el mismo estado. Mide antes de elegir frecuencia.
- Prefiere cambios de esquema compatibles. Si cambia un significado, usa lectores históricos o transformaciones puras al leer. No edites hechos históricos como corrección ordinaria: registra un hecho compensatorio. Define minimización y retención antes de persistir datos personales en un historial duradero.

## Ejemplo y criterios de aceptación

En un flujo con capacidad inicial 2 y una reserva de 1, dos escritores observan la revisión 2. Solo uno puede añadir la última plaza con esa revisión. El otro recibe un conflicto y, tras recargar, carece de capacidad. Repetir la petición ganadora no consume otra plaza. Reproducir el flujo no envía notificaciones.

Usa el [ejemplo ejecutable](../../examples/capacity.py) para la decisión y reproducción, y la [ficha de evento](../../templates/event.md) para contratos. El ejemplo en memoria no demuestra durabilidad, entrega distribuida ni exclusión entre procesos. Valida esas garantías contra el adaptador real en un entorno autorizado.
