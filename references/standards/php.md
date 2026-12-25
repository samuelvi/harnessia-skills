# PHP

- Comprueba la versión mínima y las extensiones declaradas en `composer.json`, las dependencias resueltas en `composer.lock` y la matriz de CI. Una dependencia de desarrollo no garantiza disponibilidad en producción. En una biblioteca comprueba el rango soportado por los consumidores, no solo el entorno local.
- Sigue las [recomendaciones aceptadas de PHP-FIG](https://www.php-fig.org/psr/): [PSR-1](https://www.php-fig.org/psr/psr-1/) para convenciones básicas, [PSR-4](https://www.php-fig.org/psr/psr-4/) para autocarga y [PSR-12](https://www.php-fig.org/psr/psr-12/) para estilo. Aplica otras PSR solo a contratos implementados.
- Respeta la política de tipos del proyecto. Normaliza y valida entradas HTTP, campos nulos y valores de base de datos antes de aplicar reglas. Distingue ausencia, cero, cadena vacía y `false`.
- Comprueba namespaces y rutas de pruebas según `autoload` y `autoload-dev`. Reutiliza los comandos definidos para Composer, el analizador, el formateador y las pruebas. Comprueba persistencia y consultas con el motor compatible cuando el resultado dependa de él.
