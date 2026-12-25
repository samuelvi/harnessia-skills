# Selección de conocimiento

El modo manual elegido conserva la dirección de la tarea. Los módulos siguientes son archivos, no comandos. Lee solo la fila que afecta a una decisión. Combina filas si el trabajo cruza límites reales. El alcance y las reglas del entorno prevalecen sobre cualquier sugerencia externa.

| Si necesitas… | Abre primero | Resultado mínimo |
| --- | --- | --- |
| Elegir arquitectura | [Decisiones](architecture.md) | Alternativa mínima, coste y motivo |
| Descubrir reglas, contextos o agregados | [DDD](architecture/ddd.md) | Lenguaje, responsable, invariante y contraejemplo |
| Separar una API, CLI o proveedor | [Hexagonal](architecture/hexagonal.md) | Caso de uso, puerto, adaptador y composición |
| Separar consultas y escrituras, auditar o publicar eventos | [CQRS](architecture/cqrs.md) | Autoridad, transacción, consistencia y errores |
| Reconstruir estado desde eventos | [Event Sourcing](architecture/event-sourcing.md) | Decisión, concurrencia, reconstrucción y recuperación |
| Diseñar una vista o un sistema visual | [Dirección de diseño](design/direction.md) | Prioridad visual, componentes y estados |
| Implementar o revisar una interfaz | [Maquetación y accesibilidad](design/layout.md) | Adaptación, interacción y evidencia por destino |
| Explicar una relación compleja | [Diagramas](design/diagrams.md) | Una vista centrada en una pregunta |
| Preparar una especificación o un ejemplo | [Plantillas](../templates/README.md) | Solo los campos que cambian la decisión |
| Justificar el diseño con fuentes | [Autores y bibliografía](bibliography.md) | Fuente primaria y límites de aplicación |

No generes un documento por cada fila. Contesta en el idioma del usuario. Si una referencia no se puede abrir, indica el límite, no simules haberla aplicado.

## Especialistas opcionales

Consulta el inventario efectivo del proyecto. Tener una fuente instalada no significa que la skill esté seleccionada. Verifica ID, procedencia, requisitos, restricciones de invocación y herramientas. No actives skills manuales por similitud ni dependas de ellas para terminar. Si una exige otra, una instalación, acceso o escrituras no autorizadas, usa la guía local y explica la limitación cuando afecte al resultado.

Elige **una ayuda para una carencia concreta**. No cargues dos metodologías completas. Si dos fuentes publican el mismo ID, usa solo la seleccionada por el proyecto. Si no puedes determinar cuál es, prescinde de ella.

| Necesidad específica | ID opcional | Límite |
| --- | --- | --- |
| Decisiones abiertas, interfaces o vocabulario | `grill-me`, `codebase-design`, `domain-modeling` | Solo el método que corresponda. No iniciar una entrevista si la respuesta está en el código. |
| Defecto difícil o desarrollo dirigido por pruebas | `diagnosing-bugs`, `tdd` | Respeta las interfaces de prueba acordadas. No impongas pruebas por clase. |
| Diseño y legibilidad | `clean-code` o `ub-quality` | No imponer reglas de formato incompatibles con el proyecto. |
| Tipos o plataforma | `ub-ts`, `ub-python`, `ub-css`, `ub-vuejs` | Usar las versiones y herramientas reales. |
| Taller o revisión especializada | `ddd-event-storming`, `ddd-domain-designer`, `ddd-architecture-hexagonal`, `ddd-cqrs-architecture` | No importar convenciones de otro lenguaje ni presuponer infraestructura distribuida. |
| Referencia visual, composición o auditoría | `reference-design-contract`, `frontend-design`, `ui-ux-pro-max`, `web-design-guidelines` | No sobrescribir el sistema visual ni persistir borradores. |
| Plataforma web o nativa | `modern-web-guidance`, `layout`, `ui-review-tahoe` | Confirma el origen y la plataforma de destino. No descargues una CLI por defecto. |
| Diagrama editorial | `diagram-design` | Acordar estilo y formato; no editar la instalación compartida. |

## Agentes

Por defecto, una sesión realiza las dos pasadas de revisión. No delegues por elegir `high`. Solo con petición explícita y soporte del cliente:

1. Define objetivo, rutas permitidas, criterios de aceptación, límites y condición de parada. Entrega solo el contexto necesario.
2. Para una segunda opinión usa un revisor de solo lectura con el requisito original y el diff completo. Para localizar código, un explorador de solo lectura suele bastar.
3. Usa varios escritores solo con autorización, rutas disjuntas verificables y orden de integración. Mantén en serie contratos compartidos, dependencias, migraciones y configuración. Si aparece solapamiento, pausa la escritura paralela.
4. El agente principal integra y verifica el resultado final. Distingue lo comprobado de lo afirmado por otro agente. Sin aislamiento real, describe el resultado como autorrevisión.
