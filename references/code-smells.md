# Señales para refactorizar

Una señal inicia una comprobación, no obliga a modificar código. Exige un efecto concreto: errores repetidos, dificultad para probar, cambios dispersos o un contrato difícil de entender.

| Señal | Qué comprobar | Cambio mínimo si se confirma |
| --- | --- | --- |
| Duplicidad y condiciones repetidas | ¿Varios `switch` o predicados representan la misma política? | Reutilizar la decisión de su propietario. |
| Feature Envy / Tell, Don’t Ask | ¿Un consumidor lee varios campos ajenos para decidir por otro objeto? | Mover la decisión al propietario sin ocultar E/S. |
| Data Clumps | ¿Viajan juntos los mismos parámetros porque forman un concepto? | Nombrar el concepto si tiene reglas propias. |
| Primitive Obsession | ¿Se repiten validaciones, unidades o conversiones de un valor? | Centralizar la regla o crear un tipo cuando evite estados inválidos. |
| Shotgun Surgery | ¿Una regla exige cambiar muchos archivos por el mismo motivo? | Concentrar la decisión y conservar los adaptadores necesarios. |
| Divergent Change | ¿Una unidad cambia por razones independientes? | Separar solo la responsabilidad que evoluciona por su cuenta. |
| Message Chains / ley de Demeter | ¿El consumidor depende de la estructura interna de varios objetos? | Exponer la operación necesaria, sin confundir cadenas fluidas con acoplamiento. |
| Middle Man | ¿Una capa delega sin adaptar, proteger ni aislar nada? | Eliminarla si no sostiene un contrato público. |
| Speculative Generality | ¿Hay opciones, fábricas o versiones sin uso demostrado? | Volver al caso real tras verificar consumidores. |
| Anidamiento y callbacks | ¿Se pierde el camino principal o el manejo de errores? | Usar salidas tempranas y pasos con nombre, conservando orden, cancelación y errores. |

Si el comportamiento es incierto, [caracterízalo](testing.md) antes de editar. Trabaja en pasos pequeños y reversibles. Compara resultados y efectos después de cada cambio significativo. Detente cuando desaparezca el problema. No mezcles una refactorización con una corrección funcional sin distinguirlas.
