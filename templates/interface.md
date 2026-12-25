# Interfaz: [tarea principal]

- **Objetivo y contexto:** [persona, entorno, frecuencia, acción principal].
- **Referencia:** [pantalla existente, componentes reutilizables, tokens y restricciones].
- **Jerarquía:** [qué debe identificarse primero, después y solo bajo demanda].
- **Composición:** [distribución habitual, redistribución estrecha, orden de lectura y foco].
- **Estados:** [carga, vacío, éxito, error recuperable, conflicto, permisos, desconexión].
- **Validación:** [destinos comprobados, entradas por teclado, contraste, zoom, localización y pendientes].

Ejemplo: el número de plazas libres y el botón de reserva comparten contexto. Al confirmar, evita el envío doble. Ante un conflicto, conserva la cantidad, actualiza el aforo y ofrece una nueva decisión. No comuniques éxito solo cambiando el color del botón.
