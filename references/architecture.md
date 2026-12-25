# Arquitectura y contratos compartidos

Empieza por una operación concreta. Identifica quién toma la decisión, qué regla debe mantenerse y qué efectos son observables. Sigue las entradas hasta el resultado, incluidos los caminos de error. Con un cambio local basta comprobar el límite afectado.

## Elegir sin imponer patrones

Separa cuatro decisiones. Pueden combinarse, pero ninguna exige las demás.

| Pregunta que cambia el diseño | Referencia | Alternativa sencilla |
| --- | --- | --- |
| ¿El negocio tiene vocabularios o reglas en conflicto? | [DDD y límites de consistencia](architecture/ddd.md) | Una función o módulo con lenguaje claro |
| ¿La lógica depende del transporte o del proveedor? | [Hexagonal: puertos y adaptadores](architecture/hexagonal.md) | Una función que reciba datos ya normalizados |
| ¿La consulta y la modificación necesitan modelos distintos? | [CQRS y eventos de dominio](architecture/cqrs.md) | Mismo almacenamiento, consulta dirigida |
| ¿El historial debe poder reconstruir el estado? | [Event Sourcing](architecture/event-sourcing.md) | Estado actual y auditoría transaccional |

Si el usuario elige un patrón, aplícalo al caso solicitado. Si falta una decisión material, plantea primero la alternativa mínima y qué requisito justificaría complicarla. Identifica qué está implementado, qué está documentado y qué propones. Para explicar una decisión, consulta las [fuentes y autores](bibliography.md).

## Antes de cambiar un contrato

- Contrasta la firma, los valores predeterminados y los efectos con la versión realmente publicada o soportada. Una propuesta dentro del mismo cambio no demuestra que existan clientes anteriores.
- Localiza consumidores directos, registros dinámicos, trabajos diferidos y lectores de datos persistidos, según el alcance. Si el cambio beneficia a uno, preserva el comportamiento de los demás. Opta por una variante explícita solo si resuelve una diferencia real. No crees una API `v2` por precaución.
- Antes de crear otra implementación, compara la alternativa existente más cercana. Si no sirve, indica en una frase la diferencia de contrato, seguridad, coste o ciclo de vida que impide reutilizarla.

## Responsabilidades y dependencias

- La regla de negocio tiene un propietario. Las interfaces, los controladores y los trabajos en segundo plano traducen datos y delegan la decisión. Evita repetir sus condiciones en cada consumidor.
- Evita que el dominio dependa de la interfaz, el transporte, una base de datos o un SDK concreto. Aísla una dependencia cuando facilite sustituirla o verificar una regla. No añadas una capa que solo reenvía llamadas.
- Usa DDD cuando el lenguaje, los límites del negocio o las invariantes lo justifiquen. Para una operación sencilla, conserva el diseño más directo que mantenga los contratos.

## Efectos y recuperación

Identifica dónde se comprueban permisos, quién controla la transacción y qué ocurre si la operación se interrumpe. Mantén visibles escrituras, llamadas externas y reintentos. Para operaciones repetibles, comprueba si un reintento puede duplicar un efecto. Si cambia un formato persistente, valida lectura de datos anteriores, orden de despliegue y recuperación. Distingue revertir código de recuperar datos.

Ejemplo: si una limpieza falla tras mover tres archivos, el resultado debe identificar qué se movió y qué queda pendiente. Reintentar no debe sobrescribir el destino ni perder el registro de recuperación.
