# Autores, bibliografía y criterios de uso

Usa una fuente para resolver una pregunta concreta. Distingue la propuesta del autor de la adaptación al proyecto. Una cita no sustituye la comprobación de código, versiones y restricciones.

## Modelado y arquitectura

- **Eric Evans**, autor de *Domain-Driven Design: Tackling Complexity in the Heart of Software* y fundador de Domain Language. Su aportación central es elaborar el modelo con quienes conocen el negocio y delimitar dónde vale su lenguaje. Consulta [el libro](https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217) y [DDD Reference](https://www.domainlanguage.com/ddd/reference/) para precisar lenguaje ubicuo, contexto delimitado y relaciones entre modelos.
- **Vaughn Vernon**, arquitecto y autor de [*Implementing Domain-Driven Design*](https://www.informit.com/store/implementing-domain-driven-design-9780321834577). Su serie [*Effective Aggregate Design*](https://www.dddcommunity.org/library/vernon_2011/) ayuda a decidir qué debe permanecer consistente en una transacción y qué referencias pueden ser externas.
- **Alberto Brandolini**, creador de [EventStorming](https://www.eventstorming.com/). Su formato de taller ayuda a descubrir hechos, políticas, actores y desacuerdos antes de fijar la estructura del software. No prescribe un mecanismo de almacenamiento.
- **Alistair Cockburn**, autor de la arquitectura hexagonal y coautor del Manifiesto Ágil. [*Hexagonal Architecture*](https://alistaircockburn.com/hexagonal-architecture) explica cómo aislar la aplicación de sus dispositivos de entrada y salida. Úsalo para razonar sobre dependencias, no para exigir seis lados ni seis capas.
- **Martin Fowler**, autor de *Refactoring* y *Patterns of Enterprise Application Architecture*. Sus [notas sobre CQRS](https://martinfowler.com/bliki/CQRS.html) y [*What do you mean by “Event-Driven”?*](https://martinfowler.com/articles/201701-event-driven.html) ayudan a separar decisiones que suelen confundirse. [*Event Sourcing*](https://martinfowler.com/eaaDev/EventSourcing.html) desarrolla reconstrucción, consultas temporales y límites de los efectos externos.
- **Greg Young**, arquitecto que formuló CQRS y divulgó su combinación con Event Sourcing. Contrasta la [atribución y explicación de Fowler](https://martinfowler.com/bliki/CQRS.html) con los problemas de evolución que aborda Young en *Versioning in an Event Sourced System*. Distingue evolución de eventos, revisiones de flujo y versiones públicas.
- **Chris Richardson**, autor de *Microservices Patterns*. El patrón [Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) describe cómo evitar la doble escritura no atómica y por qué los consumidores deben tolerar duplicados.
- **Mathias Verraes**, diseñador de sistemas y docente de DDD. [*Explicit Public Events*](https://verraes.net/2019/05/patterns-for-decoupling-distsys-explicit-public-events/) ayuda a separar los hechos internos del contrato de integración.

Para una revisión operativa, contrasta estos patrones con [Event Sourcing, Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing): concurrencia, proyecciones, evolución y coste. Los ejemplos de proveedor no son requisitos del arnés.

## Interfaz y experiencia

- **Heydon Pickering**, autor de [*Inclusive Components*](https://inclusive-components.design/), analiza controles interactivos desde su semántica y comportamiento. Comprueba las recomendaciones con los estándares vigentes.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) establece criterios comprobables. [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/) ofrece patrones de interacción informativos, no una certificación.
- [Learn Responsive Design](https://web.dev/learn/design/) y las [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) orientan decisiones específicas para web y plataformas nativas.

## Catálogos opcionales

Para ampliar una capacidad concreta: [Matt Pocock](https://github.com/mattpocock/skills), [Uncle Bob](https://github.com/robert-hoffmann/uncle-bob), [Clean Code](https://github.com/btseee/clean-code-skills), [DDD Skills](https://github.com/full-stack-skills/ddd-skills), [Anthropic Skills](https://github.com/anthropics/skills), [OpenDesign](https://github.com/nexu-io/open-design), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance), [Apple Skills](https://github.com/rshankras/claude-code-apple-skills) y [Diagram Design](https://github.com/cathrynlavery/diagram-design). No se distribuye su código aquí. Consulta [cómo elegir](skill-routing.md#especialistas-opcionales) antes de combinar métodos.
