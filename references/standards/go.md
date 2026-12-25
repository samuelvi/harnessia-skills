# Go

- Detecta módulo, workspace, versión y etiquetas de compilación con `go.mod`, `go.work` y CI. Usa `gofmt` y las [Go Code Review Comments](https://go.dev/wiki/CodeReviewComments). No reformatees paquetes ajenos.
- Prefiere interfaces pequeñas donde se consumen. Da contexto a errores sin romper `errors.Is` o `errors.As` cuando el contrato exige reconocer la causa. Evita registrar y devolver el mismo error en cada capa.
- Propaga cancelación y plazos. Define quién cierra recursos y canales, cómo terminan las goroutines y qué ocurre si se interrumpe una operación.
- Empieza por el paquete afectado. Usa `go vet` y el detector de carreras cuando corresponda y el entorno lo soporte. En código multiplataforma, separa compilación cruzada de ejecución real.
