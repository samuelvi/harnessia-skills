# Swift

- Sigue las [Swift API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/). Contrasta `Package.swift`, proyecto o workspace de Xcode, versión de Swift, plataforma mínima y configuración de `swift-format` o SwiftLint.
- Comprueba disponibilidad de API para el destino real. Respeta el aislamiento de actores y la cancelación. Evita bloquear la interfaz con operaciones de disco. Distingue un opcional legítimo de un error oculto con `try?`.
- Para archivos, verifica límites de rutas, enlaces simbólicos, permisos, fallos parciales y recuperación. Usa directorios de prueba aislados. No pruebes borrados sobre datos reales.
- Distingue las pruebas portables del núcleo de la compilación, permisos e integración nativos. `swift test` en Linux no valida AppKit, SwiftUI, sandbox ni el comportamiento de Finder en macOS. Indica qué destino se ejecutó.
