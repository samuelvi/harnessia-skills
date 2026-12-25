# Revisión funcional y técnica

Una revisión solicitada es de solo lectura. En una implementación, aplica las mismas dos comprobaciones al resultado final. Hazlas de forma secuencial en la sesión actual. Dos pasadas no equivalen a dos revisores independientes.

## Delimitar la revisión

Identifica objetivo, requisitos y base. Primero enumera las rutas con `git status --short` o `git diff --name-only`. No abras archivos de credenciales sin necesidad y autorización explícita. Filtra los valores sensibles antes de que la salida llegue al chat, a los registros o a un archivo. Si no puedes hacerlo con seguridad, indica la parte pendiente sin mostrar el contenido.

Para una rama o PR, confirma que la base indicada o la rama destino se resuelve. Examina `git diff <base>...HEAD` desde el ancestro común. Este diff no incluye trabajo local. Para cambios locales, comprueba `git diff --cached`, `git diff` y los archivos nuevos pertinentes. No mezcles ambos alcances sin indicarlo.

Contrasta el inventario con los archivos revisados. Recupera las partes truncadas por fragmentos. Si faltan archivos, una base válida o evidencia relevante, delimita la conclusión. No declares una aprobación completa por inferencia.

## 1. ¿Cumple el objetivo?

Usa los criterios aceptados, la petición y los contratos vigentes. Relaciona cada criterio con el cambio y su evidencia. Busca requisitos omitidos, parciales o erróneos, regresiones y comportamiento extra. Si no existe un criterio verificable, explica el límite sin inventar requisitos.

## 2. ¿Es correcta la solución?

Comprueba solo las áreas afectadas: estándares locales, claridad, duplicidad, fallos ocultos, permisos, compatibilidad, efectos parciales, rendimiento y recuperación. Si cambia un valor predeterminado, revisa los demás consumidores. Verifica cobertura por riesgo y documentación del contrato aunque el diff no incluya pruebas ni documentos. Diferencia problemas introducidos de defectos anteriores.

## Cierre

Antes de crear un commit, revisa lo preparado en el índice. Antes de publicar, comprueba también cada commit saliente y los artefactos: borrar un secreto del último estado no lo elimina del historial. Si sospechas una filtración, detén la entrega, indica solo el tipo y la ubicación y recomienda revocar o rotar la credencial expuesta.

Prioriza los hallazgos por impacto. Para cada problema indica ubicación, desencadenante, consecuencia y corrección concreta. Distingue requisito incumplido, defecto técnico y mejora opcional. Si no hay hallazgos, indica alcance y límites reales. No ocultes un incumplimiento funcional porque el código sea limpio ni un fallo técnico porque pase el caso principal.
