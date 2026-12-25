# Pruebas permanentes y comprobaciones temporales

## Decidir si hace falta una prueba

Relaciona cada criterio importante con un fallo observable. Inspecciona primero la cobertura existente, incluidas las pruebas funcionales. Amplía un caso útil antes de añadir otro. El modo de desarrollo no impone una cuota de pruebas.

- **Unitaria:** una regla, cálculo o límite relevante que pueda comprobarse sin infraestructura.
- **Integración:** persistencia, consultas, serialización, procesos o contratos entre componentes. Usa una dependencia real aislada si su comportamiento es precisamente lo que se comprueba.
- **Funcional:** un recorrido importante desde el punto de vista del usuario, incluidos errores y recuperación cuando correspondan.

Elige el nivel más sencillo que detecte el fallo. Añade otro solo si cubre un riesgo diferente. En una revisión, distingue una carencia real de la mera ausencia de un archivo de pruebas.

## Demostrar comportamiento

- Para una regresión, comprueba cuando sea viable que el caso falla antes por el motivo correcto y pasa después. No reviertas trabajo ajeno para demostrarlo. Si solo puedes comprobar el estado final, indícalo.
- Verifica una salida observable: valor, error específico, estado persistido, mensaje emitido o resultado visible. Evita probar declaraciones de tipos, texto del código, cadenas SQL o llamadas internas en lugar del contrato. Una salida textual sí puede ser el contrato.
- Si necesitas simular muchos colaboradores, reconsidera el nivel. No añadas accesores de producción para inspeccionar detalles privados. En procesos asíncronos espera una señal observable con límite de tiempo, no una pausa arbitraria.
- Antes de retirar o fusionar pruebas, compara entradas, resultados, efectos y condiciones adversas con la cobertura que queda. Una descripción parecida no garantiza equivalencia. Conserva el caso si no puedes demostrarla.

## Comprobaciones efímeras

Para caracterizar código incierto, observa entradas, resultados y efectos antes y después. No conviertas un defecto conocido en comportamiento esperado. Conserva solo las garantías importantes y estables que falten en la suite.

Los *smoke tests*, reproducciones puntuales, scripts de diagnóstico y resultados provisionales son efímeros. Usa el directorio temporal autorizado para el proyecto o `.tmp/<tarea-única>/` bajo su raíz, también para planes y borradores. Mantén estos archivos fuera de `docs/`, la CI y el descubrimiento de pruebas. Ninguna prueba permanente debe depender de ellos.

Dentro de Git, comprueba desde la raíz que `git check-ignore -v -- <ruta>` confirma la exclusión y que `git ls-files -- <ruta>` no devuelve archivos. En otro caso usa un directorio temporal privado fuera del repositorio. Elimina solo los temporales propios cuando dejen de ser necesarios.
