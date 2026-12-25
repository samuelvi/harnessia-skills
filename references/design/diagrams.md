# Diagramas que explican decisiones

Define audiencia, pregunta y límite. Usa una figura solo si aclara una relación mejor que el texto. No mezcles arquitectura actual y propuesta sin distinguirlas.

- Contextos y dependencias: vista de módulos o mapa de contextos. Etiqueta quién consume y quién publica. Distingue dirección de dependencia de ejecución.
- Orden, reintentos y fallos: secuencia con actor, autoridad de escritura, consumidor y límite transaccional. Incluye la alternativa que cambia la decisión.
- Ciclo de vida: estados y transiciones con condiciones. Comprueba que cada estado tenga una entrada y una salida válida o sea terminal.
- Datos: modelo de entidades si interesan relaciones; flujo si interesa procedencia. No conviertas una tabla por entidad en una afirmación sobre agregados.

Prefiere el formato que el destino pueda editar y renderizar. Si admite Mermaid, una secuencia breve puede vivir en la especificación. Para SVG o HTML usa tipografía legible, contraste, etiquetas y texto equivalente. Evita líneas cruzadas y relaciones que solo se distingan por color. Verifica la vista exportada cuando sea posible.

Ejemplo mínimo de proyección asíncrona:

```mermaid
sequenceDiagram
    participant C as Cliente
    participant A as Aplicación
    participant S as Registro
    participant V as Vista
    C->>A: Reservar con clave idempotente
    A->>S: Añadir con revisión esperada
    alt Revisión confirmada
        S-->>A: Nueva revisión
        A-->>C: Reserva confirmada
        S-->>V: Hecho disponible para proyectar
    else Conflicto
        S-->>A: Revisión obsoleta
        A-->>C: Actualizar disponibilidad
    end
```

La confirmación no espera a la vista. Una lectura inmediata puede quedar rezagada. El diagrama muestra una secuencia posible, no una garantía de orden entre canales independientes.
