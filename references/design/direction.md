# Dirección visual y experiencia de uso

Empieza por la decisión que debe tomar la persona. Diseña con contenido representativo, incluidas las excepciones. El resultado debe funcionar antes de añadir decoración.

## Establecer el contrato visual

1. Identifica usuario, tarea principal, dispositivo, frecuencia de uso y contexto. Distingue exploración, lectura, comparación y operación repetitiva. Una portada editorial y una herramienta de trabajo necesitan densidades distintas.
2. Examina pantallas cercanas, sistema de diseño, componentes, tokens, iconos, tipografía y convenciones de plataforma. Reutiliza sus estados y comportamiento. Si hay una referencia, extrae principios de composición, ritmo y jerarquía. No inventes activos, testimonios, métricas ni una identidad de marca.
3. Para una interfaz nueva formula una dirección en una frase y tradúcela a decisiones visibles. Por ejemplo, «comparar muchas filas sin perder contexto» implica columnas alineadas, datos numéricos tabulares, filtros persistentes y acciones cercanas a la selección.
4. Ordena el contenido antes de dibujar contenedores. Define qué se ve primero, qué acción corresponde y qué puede esperar. Usa espacio, agrupación y tipografía antes de añadir tarjetas, bordes, sombras o distintivos. Evita repetir el título en navegación, cabecera y tarjeta.
5. Si hay una decisión visual importante y faltan preferencias, presenta dos composiciones con la misma información y explica el coste de cada una. Si el lenguaje visual ya está decidido, continúa sin abrir otra ronda.

## Sistema mínimo

- **Tipografía:** asigna funciones a títulos, cuerpo, etiquetas y datos. Comprueba longitud real, acentos, cifras, zoom, fuentes de reserva e internacionalización. No reduzcas el texto para resolver un problema de espacio.
- **Color:** separa valores base de funciones como superficie, texto, borde, acción, foco y peligro. Diseña también los estados deshabilitado, seleccionado y error. No dependas solo del color.
- **Espaciado:** reutiliza una escala corta. Acerca etiqueta y valor más que grupos distintos. Alinea por contenido. Explica las excepciones por necesidades de interacción, no por gusto.
- **Componentes:** define variantes por diferencias reales. Comprueba teclado, lector de pantalla, selección, mensajes, espera y acciones reversibles antes de crear otro componente.
- **Movimiento:** úsalo para indicar continuidad o resultado. Respeta reducción de movimiento. La información esencial debe sobrevivir sin animación.

## Ejemplo: asignar plazas

En escritorio, muestra disponibilidad por sesión en una lista y un inspector de la selección. En una ventana estrecha, conserva el contexto de la lista al abrir y cerrar el detalle. Distingue «sin sesiones», «sin resultados» y «no se pudo cargar». Si la última plaza se ocupa mientras se confirma, recupera disponibilidad y conserva los datos introducidos. Una respuesta lenta no debe permitir dos confirmaciones.

Aplica la [guía de maquetación](layout.md). Usa la [ficha de interfaz](../../templates/interface.md) solo cuando aporte una decisión que convenga compartir.
