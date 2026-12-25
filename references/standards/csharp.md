# C# y .NET

- Confirma SDK, marcos de destino y versiones con `global.json`, `.csproj`, `Directory.Build.props` y CI. Aplica las [convenciones de C#](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions), `.editorconfig` y analizadores del proyecto.
- Respeta la configuración de nulabilidad. No uses `!` para ocultar datos obligatorios ausentes. Conserva la traza al propagar excepciones. En operaciones asíncronas propaga `CancellationToken` cuando corresponda y evita esperas bloqueantes.
- Distingue la propiedad de recursos propios e inyectados. Libera los propios con `using` o `await using`. Revisa compatibilidad de contratos públicos, serialización y persistencia cuando cambien tipos.
- Usa el proyecto de pruebas y destino relevantes. Respeta los límites del entorno antes de restaurar, compilar o ejecutar. Una compilación correcta no demuestra equivalencia funcional ni compatibilidad con otros destinos.
