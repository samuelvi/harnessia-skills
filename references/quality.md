# Mejorar la calidad del código

Referencia bajo demanda de los tres modos de desarrollo. Consulta solo los apartados aplicables. No crees commits sin petición expresa.

## Alcance

Si el usuario pide una revisión, presenta los hallazgos sin modificar archivos. Si pide mejoras generales, aplica los seis apartados al objetivo indicado. Si concreta una tarea, limítate a ella. Combina los filtros expresados en lenguaje natural:

- **Solo un lenguaje**, por ejemplo «solo Go»: limita el análisis y las modificaciones al lenguaje indicado. Consulta otros archivos únicamente para verificar contratos y dependencias.
- **Solo producción**: modifica exclusivamente código de producción. Omite los apartados 3 y 6. Conserva pruebas, datos y auxiliares, incluso en archivos mixtos. Ejecuta las pruebas existentes para validar el resultado.
- **Solo documentación**: aplica el apartado 6. Puedes consultar código y configuración, pero limita los cambios a las skills, los documentos y los ejemplos.

Respeta los filtros también al formatear, regenerar archivos o aplicar correcciones automáticas. Si una solución exige cambios fuera del alcance, déjala pendiente y explica el motivo.

## Principios de desarrollo

Aplica estos criterios al diseñar, implementar y revisar, dentro del alcance solicitado. En una revisión, señala los problemas sin editar. No amplíes una tarea para hacer limpieza general.

- **Reutilización y DRY.** Antes de escribir código, busca coincidencias exactas, estructuras parecidas y reglas equivalentes con nombres distintos. Compara entradas, salidas, efectos y casos límite. Unifica solo la misma regla de negocio cuando deba evolucionar en conjunto. Prioriza soluciones del proyecto, la biblioteca estándar y dependencias ya disponibles.
- **Simplicidad y KISS.** Reduce condiciones redundantes, anidamientos, estados intermedios y capas que solo reenvían llamadas. Evalúa la complejidad ciclomática (caminos de ejecución) y cognitiva (dificultad de seguir la lógica). Si el proyecto las mide, compara los valores antes y después. No ocultes complejidad repartiendo una regla entre funciones sin propósito claro.
- **Necesidad y YAGNI.** Evita abstracciones, opciones y extensiones para escenarios hipotéticos. No incrementes versiones ni crees variantes como `v2`, adaptadores o rutas de retrocompatibilidad por defecto. Exige una necesidad concreta del contrato, de consumidores vigentes o del proceso de entrega. Respeta las versiones soportadas y las políticas de publicación.
- **Mantenibilidad y SOLID.** Separa responsabilidades que cambian por motivos distintos. Conserva los contratos al sustituir implementaciones, limita las interfaces a lo que usan sus consumidores y aísla dependencias variables. Introduce puntos de extensión solo si simplifican un caso real.
- **Código muerto.** Comprueba usos directos, dinámicos y externos antes de retirar ramas, funciones, imports, parámetros, dependencias o configuración. Si hay dudas sobre un consumidor, conserva el elemento e indica qué falta verificar.
- **Contratos compartidos.** Localiza al propietario de cada regla y sus consumidores antes de cambiar comportamientos predeterminados. Comprueba el efecto en las demás rutas. Consulta [arquitectura](architecture.md) si el cambio cruza límites.
- **Errores visibles.** No sustituyas datos obligatorios ausentes por valores plausibles ni silencies fallos. Si desconoces la causa, sigue el [diagnóstico](debugging.md).

Al terminar, comprueba que la simplificación conserva el comportamiento esperado, incluidos errores y efectos secundarios. Prefiere la solución más fácil de entender y modificar, aunque tenga más líneas.

## Preparación

1. Identifica el proyecto activo y su raíz según las instrucciones del entorno. Si usa Git, ejecuta `git status --short --branch` en el repositorio correspondiente. Respeta las restricciones de rama y conserva los cambios ajenos.
2. Identifica los contratos públicos, las versiones soportadas y las comprobaciones pertinentes. Antes de editar, establece una referencia con esas comprobaciones para distinguir fallos previos de regresiones. En una revisión usa únicamente comprobaciones de lectura.
3. Para una revisión de estructura que necesite más detalle, considera `clean-code` y su lista de revisión según las [reglas de selección](skill-routing.md#especialistas-opcionales). Si falta, aplica esta guía con las herramientas del proyecto.

## Estándares por lenguaje

Comprueba primero las convenciones del proyecto, el framework, los formateadores, la configuración de análisis y la integración continua (CI). Aplica las referencias compatibles con las versiones declaradas. Si hay discrepancias, documenta la diferencia y conserva la convención acordada hasta que se solicite una migración.

Consulta solo la ficha del componente afectado: [PHP y PSR](standards/php.md), [Swift](standards/swift.md), [Go](standards/go.md), [Rust](standards/rust.md), [Python](standards/python.md), [JavaScript y TypeScript](standards/typescript.md) o [C# y .NET](standards/csharp.md). Para otros lenguajes identifica la guía oficial o la convención mantenida por el ecosistema. En proyectos mixtos aplica las reglas por componente. Evita reformatear código ajeno a la tarea.

## 1. Mejorar el análisis estático y los controles de calidad

- Revisa los lenguajes, los scripts, los formatos documentales y los controles existentes. Identifica qué fallos relevantes quedan sin detectar.
- Cuando el alcance lo permita, ajusta las herramientas existentes e integra los controles que falten en los comandos locales y la CI. Incluye la estructura, los enlaces y los ejemplos de la documentación cuando corresponda. Documenta cómo ejecutarlos.
- Corrige las causas de los avisos sin rebajar reglas, ampliar exclusiones ni desactivar controles de seguridad.

## 2. Refactorizar, deduplicar y extraer constantes

Usa nombres del dominio, una responsabilidad por unidad y límites claros entre lógica, presentación, persistencia e integraciones. Consulta las [señales de diseño](code-smells.md) pertinentes antes de introducir una abstracción.

Compara los casos límite de las implementaciones repetidas. Unifica solo las que representan la misma regla y deben cambiar juntas. Extrae constantes con significado; conserva separados los valores que pueden evolucionar por motivos distintos. Verifica que la refactorización preserve el comportamiento observable. Comprueba por separado las correcciones lógicas.

## 3. Retirar auxiliares exclusivos de pruebas

Rastrea llamadas directas e indirectas, exportaciones, registros dinámicos y consumidores externos. Si el auxiliar solo sirve a las pruebas, trasládalo a la suite o sustitúyelo por sus mecanismos de preparación y limpieza.

Al retirar un auxiliar, elimina las pruebas que solo verificaban ese auxiliar. Conserva las comprobaciones de comportamiento real. Por ejemplo, para probar persistencia tras un reinicio, vuelve a abrir el almacén y comprueba el estado recuperado. Nunca suprimas una prueba por el hecho de que falle.

## 4. Retirar código heredado o de compatibilidad

Contrasta las ramas, los alias y las adaptaciones antiguas con las versiones soportadas, los formatos de datos, las migraciones y las integraciones vigentes. Retira solo lo que esté obsoleto de forma demostrable. Actualiza las referencias, pruebas y documentación afectadas dentro del alcance. Si desconoces el impacto sobre un consumidor, conserva la ruta e indica qué falta comprobar.

## 5. Corregir errores lógicos

Aplica el [diagnóstico de fallos](debugging.md) y comprueba la corrección en las rutas equivalentes afectadas.

## 6. Revisar la documentación, las skills y los ejemplos

- Reserva `docs/` para documentación necesaria del proyecto y especificaciones que se mantendrán vigentes. Actualiza la fuente existente antes de crear otra. Los planes, borradores, notas de trabajo e informes provisionales son temporales. Si un plan da lugar a una especificación, incorpora solo el contrato y los criterios acordados.
- Localiza `SKILL.md`, sus referencias, los documentos Markdown, los bloques de código y ejemplos independientes, incluidos archivos como `.env.example`. Corrige los documentos generados en su fuente y regénéralos con las herramientas del proyecto.
- Contrasta los procedimientos con la implementación, la ayuda de los comandos, los scripts y la configuración. Verifica requisitos, versiones, rutas, opciones, valores predeterminados y resultados esperados.
- Compara README, guías, skills y ejemplos entre sí. Corrige las contradicciones y explica las diferencias intencionadas entre versiones o entornos. Si el comportamiento contradice un contrato vigente, señala la discrepancia antes de tratarlo como correcto.
- Aclara los pasos ambiguos, completa los que falten y repara enlaces y anclas. Prueba los ejemplos reproducibles en un entorno aislado con datos de muestra. Compara los resultados con lo documentado. Para el resto, valida la sintaxis o el esquema disponibles e indica qué queda sin verificar.

## Pruebas permanentes y comprobaciones temporales

Usa la [guía de pruebas](testing.md) para seleccionar cobertura, demostrar regresiones y gestionar archivos efímeros.

## Validar y entregar

Ejecuta primero la comprobación más pequeña que demuestre el comportamiento. Amplía la validación según el riesgo y las comprobaciones obligatorias del proyecto. Ejecutar una comprobación no exige incorporarla a la suite permanente.

En cambios de permisos, datos persistentes, concurrencia o entradas externas, sigue el flujo desde la entrada hasta el efecto. Comprueba autorización, validación, fallos parciales y recuperación. Si el alcance impide comprobar un riesgo, decláralo.

Compara los resultados iniciales y finales y ejecuta las pruebas específicas de los cambios. Revisa las diferencias finales frente al alcance, los filtros y los estándares aplicables.

Aplica la [revisión funcional y técnica](review.md) al evaluar cambios. Tras una mejora, resume los cambios, las comprobaciones ejecutadas, sus resultados y lo pendiente.

## Referencias de diseño

- [Agent Skills: carga progresiva](https://agentskills.io/specification#progressive-disclosure): cargar únicamente las referencias necesarias.
- [Google: qué revisar](https://google.github.io/eng-practices/review/reviewer/looking-for.html) y [cómo comunicarlo](https://google.github.io/eng-practices/review/reviewer/comments.html): separar corrección, diseño y sugerencias.
- [OWASP: revisión de seguridad](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html): distinguir una revisión del diff de una evaluación del sistema.
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html): escoger el nivel de prueba según el comportamiento y el coste.
