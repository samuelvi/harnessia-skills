# Python

- Comprueba `requires-python`, dependencias, entorno virtual, archivos de bloqueo y CI. Sigue [PEP 8](https://peps.python.org/pep-0008/) y [PEP 257](https://peps.python.org/pep-0257/) con las reglas locales de formato, análisis y tipos.
- Evita argumentos mutables por defecto y efectos de E/S al importar módulos. Usa gestores de contexto para recursos. Distingue `None` de valores válidos como `0`, `False` o una colección vacía.
- Captura excepciones específicas en el límite que pueda resolverlas. Conserva la causa al traducir errores. Evita llamadas bloqueantes en flujos asíncronos.
- Ejecuta las pruebas relevantes con el intérprete del proyecto. Comprueba empaquetado y puntos de entrada cuando cambien imports o distribución. No asumas que una dependencia del entorno global forma parte del producto.
