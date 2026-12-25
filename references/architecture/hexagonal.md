# Arquitectura hexagonal: puertos y adaptadores

Un puerto representa una conversación relevante con la aplicación. El adaptador traduce el protocolo concreto. La dirección del flujo de ejecución puede salir hacia la infraestructura; la dependencia del código debe apuntar al contrato que necesita el núcleo.

## Diseñar una operación vertical

1. Describe el resultado sin mencionar HTTP, interfaz, ORM o cola. Empieza por una operación que pueda invocarse desde una prueba.
2. **Entrada:** el adaptador interpreta el protocolo, obtiene la identidad de una fuente de confianza, valida la forma y construye una solicitud. El puerto de entrada puede ser una función. No exijas una interfaz vacía adicional.
3. **Aplicación:** comprueba que el actor puede actuar sobre el recurso, carga datos del ámbito correcto, establece la transacción y pide al dominio una decisión. Conserva errores distinguibles.
4. **Salida:** define en el interior el contrato mínimo que necesita el caso de uso. Expresa ausencia, conflicto, fallos y atomicidad. Un adaptador externo implementa ese contrato con SQL, archivo o API. No devuelvas filas, solicitudes HTTP ni excepciones del proveedor al dominio.
5. **Composición:** enlaza implementaciones en el arranque. Traduce errores de negocio a cada interfaz en su borde. Verifica al menos una ruta completa cuando el riesgo esté en el ensamblaje.

## Dos organizaciones válidas

**Por capacidad y operación** cuando varias operaciones tienen contratos o ritmos distintos:

```text
Capacity/
  ReserveSeats/
    UI/Http/              request, endpoint, response mapper
    Application/          command, handler, output ports
  GetAvailability/
    UI/Http/              filters, endpoint, response
    Application/          query, read port, view
  Domain/                 capacity, policies, errors
  Infrastructure/         SQL repository, availability reader
```

**Por capa y después por capacidad** si es la convención existente:

```text
Domain/Capacity/                     model, events, contracts
Application/Capacity/ReserveSeats/   command, handler
Application/Capacity/Availability/   query, view
Infrastructure/Persistence/Capacity/ adapters
Infrastructure/Http/Capacity/        input validation, mapping
```

Elige una organización, no ambas. Las carpetas son ilustrativas. No generes capas vacías, un bus por operación ni un directorio para cada verbo. Comparte una política donde tenga propietario, no en un cajón global.

## Ejemplo de verificación

Una CLI y un controlador envían la misma intención con el actor autenticado. Ambos deben respetar permisos, aforo y semántica de conflicto. Un adaptador en memoria demuestra la lógica. Un caso de integración comprueba el contrato que solo el almacenamiento real puede garantizar, por ejemplo, que dos escrituras simultáneas no superan el aforo.

Consulta el [ejemplo de API](../../templates/api-operation.md) para separar contrato público y decisión interna.
