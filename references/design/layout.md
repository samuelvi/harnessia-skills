# Maquetación, accesibilidad y comprobación visual

## Web

- Empieza por estructura semántica y orden de lectura. Prefiere controles nativos, etiquetas asociadas y nombres accesibles. Usa ARIA para expresar estados reales, no para disimular un elemento sin comportamiento.
- Elige Grid para relaciones bidimensionales y Flexbox para una secuencia. Permite que las columnas encojan con `minmax(0, 1fr)` o `min-inline-size: 0`. Ajusta el salto cuando el contenido deja de caber, no por modelos de dispositivo. Usa propiedades lógicas si cambia la dirección del texto.
- Evita alturas rígidas para contenido variable. Comprueba palabras largas, números grandes, traducciones, imágenes ausentes, zoom al 200 % y redistribución a 320 píxeles CSS. Si una tabla requiere dos dimensiones, limita el desplazamiento horizontal a su región y conserva encabezados y contexto.
- Conserva navegación por teclado, orden lógico, foco visible y no oculto por barras fijas. En diálogos modales sitúa el foco dentro, permite salida apropiada y devuélvelo al origen. Asocia errores a campos, anuncia cambios relevantes sin robar el foco y no borres valores válidos.
- Como referencia WCAG 2.2 AA: contraste de texto normal de al menos 4,5:1, texto grande 3:1 y componentes visuales necesarios 3:1 cuando corresponda. Objetivos de puntero de 24 × 24 píxeles CSS o una excepción válida, como separación suficiente. No conviertas esos mínimos en una medida universal de comodidad.
- Reserva espacio para medios y contenido asíncrono. Comprueba el coste de imágenes, fuentes y listas extensas con medidas del destino real. Una captura no mide rendimiento.

## Escritorio y móvil nativos

Respeta los controles, barras, menús y convenciones del sistema. En escritorio comprueba tamaño mínimo y redimensionado de ventana, barra lateral, selección, inspector, atajos, foco, barra de menús, contraste y lector de pantalla. En móvil comprueba áreas seguras, teclado virtual, tamaño de texto, orientación, toque y alternativa a gestos. Usa las unidades y mecanismos de accesibilidad de la plataforma, no valores CSS trasladados directamente.

En SwiftUI elige primero contenedores nativos y dimensiones adaptativas. Considera `ViewThatFits`, `Grid` o `Layout` según disponibilidad y necesidad real. Verifica selección y restauración en la versión mínima soportada. Una previsualización no demuestra el comportamiento de ventanas, permisos o VoiceOver en ejecución.

## Cierre proporcional

1. Prueba el flujo principal y los estados relevantes: vacío, cargando, parcial, error, sin permiso, éxito, reintento y cancelación.
2. Contrasta al menos el tamaño más restrictivo y el habitual si cambia el diseño adaptable. Comprueba textos reales, truncado, foco, desbordamiento, contraste, temas admitidos y reducción de movimiento.
3. Usa solo herramientas autorizadas. Distingue inspección de código, captura, interacción real y tecnología de asistencia. Si no puedes renderizar, indica las vistas pendientes sin afirmar conformidad. Las capturas de trabajo son temporales.

Fuentes: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [patrones WAI-ARIA](https://www.w3.org/WAI/ARIA/apg/patterns/), [diseño adaptable](https://web.dev/learn/design/) y [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/).
