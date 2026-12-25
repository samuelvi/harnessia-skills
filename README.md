# Harnessia Skills

Tres modos manuales para diseñar, implementar, probar y revisar software con OpenCode o Claude Code. Elige un modo y describe el resultado que necesitas. El agente usa las convenciones del proyecto y consulta solo las guías pertinentes. No necesitas instalar otros catálogos ni configurar agentes adicionales.

## Primer uso

Abre el proyecto o el Space configurado y escribe **un comando por tarea** en el chat:

| Comando | Alcance | Ejemplo |
| --- | --- | --- |
| [`/harnessia-develop-low`](skills/harnessia-develop-low/SKILL.md) | Cambio local, contexto inmediato y respuesta breve | `/harnessia-develop-low revisa el diff, solo Swift, sin editar` |
| [`/harnessia-develop-mid`](skills/harnessia-develop-mid/SKILL.md) | Caso de uso, módulo y consumidores directos | `/harnessia-develop-mid corrige la reserva duplicada y prueba el reintento` |
| [`/harnessia-develop-high`](skills/harnessia-develop-high/SKILL.md) | Decisiones de arquitectura, dependencias indirectas y riesgos | `/harnessia-develop-high diseña la migración del historial y su reversión, sin modificar archivos` |

Empieza por `mid` si el cambio recorre un módulo. El modo determina la profundidad, no los permisos. Sin argumentos se revisa el diff local sin editar. Si hay varios proyectos, indica cuál. Las revisiones, los análisis y los planes son de solo lectura. Ningún modo se hereda de la tarea anterior.

Puedes combinar filtros: `solo PHP`, `solo producción`, `solo documentación`, `sin modificar archivos`. Pide por separado acciones como crear un commit, publicar o desplegar. Los planes se presentan en el chat; los borradores, comprobaciones puntuales y resultados provisionales siguen las [reglas de temporales](references/testing.md#comprobaciones-efímeras).

**Protección de credenciales obligatoria en los tres modos.** El agente no debe pedir secretos por chat ni exponer sus valores. Solo puede acceder a archivos de credenciales cuando sea necesario y tenga autorización explícita. Debe ocultar los valores con `<REDACTED>` antes de mostrar o guardar cualquier salida y [detener la entrega](references/review.md#cierre) si sospecha una filtración. Estas instrucciones guían al agente; no instalan un detector de secretos ni un bloqueo automático en Git.

## Instalación

Conserva el repositorio completo. Las referencias se resuelven desde la ubicación real de cada `SKILL.md`, después de seguir los enlaces simbólicos. Elige **una** vía por proyecto.

### Space gestionado por Harnessia

Para una Source propia de la instancia, declara el repositorio en su `REPOSITORIES.yaml` con la URL de `origin`, la rama y el SHA completo de la revisión aprobada. Instala el checkout en `repositories/harnessia-skills/` bajo la raíz de la instancia. Añade estas entradas a la lista `skills` de `SPACE.md`. Cada `path` parte de la raíz de la Source.

```yaml
skills:
  - source: instance/harnessia-skills
    path: skills/harnessia-develop-low
  - source: instance/harnessia-skills
    path: skills/harnessia-develop-mid
  - source: instance/harnessia-skills
    path: skills/harnessia-develop-high
```

Prepara el Space según el procedimiento de su instancia. No edites las proyecciones generadas. Para una instancia registrada, el comando desde `Core/` es `make prepare INSTANCE=<id> SPACE=<space-id>`. Comprueba los tres IDs en ambos clientes y revisa los avisos de capacidades asociadas. Para actualizar, revisa los cambios antes de sustituir la revisión fijada y vuelve a comprobar los consumidores.

### Proyecto independiente

Requiere Python 3.10+ y un sistema que admita enlaces simbólicos. Desde la raíz de **este repositorio**, indica la carpeta existente del proyecto. Una ruta relativa de la línea de comandos se interpreta desde el directorio de ejecución.

```sh
python3 -B scripts/link.py link /ruta/al/proyecto --client both
python3 -B scripts/link.py check /ruta/al/proyecto --client both
```

Usa `--client opencode` o `--client claude` para un solo cliente. El [enlazador](scripts/link.py) crea enlaces relativos locales. Repetir `link` conserva los enlaces válidos y un destino ocupado por otro archivo bloquea la operación. `check` verifica los enlaces, no ejecuta el modelo. Antes de mover solo uno de los dos directorios, desvincula y vuelve a enlazar desde la nueva ubicación:

```sh
python3 -B scripts/link.py unlink /ruta/al/proyecto --client both
```

`unlink` retira los enlaces correspondientes a esta instalación. Los directorios quedan disponibles para otros usos. No publiques enlaces locales que el resto del equipo no pueda resolver.

### Qué ve cada cliente

- **OpenCode:** los comandos envían los argumentos a la skill del mismo nombre. Harnessia genera los comandos desde los metadatos manuales. En un proyecto independiente se enlazan los [adaptadores](adapters/opencode/) en `.opencode/commands/` y las skills en `.opencode/skills/`.
- **Claude Code:** los enlaces de `.claude/skills/` exponen las skills directamente como comandos `/`. No hace falta duplicarlas en `.claude/commands/`.

Abre una sesión nueva en la raíz correcta. Escribe `/harnessia-develop-` y comprueba que aparecen los tres modos. Prueba `/harnessia-develop-low revisa los cambios locales sin editar`. Si falta alguno, comprueba los enlaces, los permisos de lectura de la Source y posibles IDs duplicados. En un Space, revisa la selección y vuelve a preparar el cliente.

## Cómo se organiza

| Necesidad | Referencias |
| --- | --- |
| Entender el flujo y escoger ayuda | [Ciclo de desarrollo](references/lifecycle.md) · [Selección de especialistas](references/skill-routing.md) |
| Modelar reglas y aislar infraestructura | [Arquitectura](references/architecture.md) · [DDD](references/architecture/ddd.md) · [Hexagonal](references/architecture/hexagonal.md) |
| Elegir persistencia y consistencia | [CQRS y auditoría](references/architecture/cqrs.md) · [Event Sourcing](references/architecture/event-sourcing.md) |
| Diseñar interfaces | [Dirección visual](references/design/direction.md) · [Maquetación y accesibilidad](references/design/layout.md) · [Diagramas](references/design/diagrams.md) |
| Mejorar la implementación | [Calidad y estándares por lenguaje](references/quality.md) · [Problemas de diseño](references/code-smells.md) · [Diagnóstico](references/debugging.md) |
| Validar resultados | [Pruebas](references/testing.md) · [Revisión funcional y técnica](references/review.md) |
| Consultar ejemplos y fuentes | [Plantillas](templates/README.md) · [Autores y bibliografía](references/bibliography.md) |

Las guías son referencias, no comandos adicionales. Las plantillas de caso de uso, API, evento e interfaz comparten un ejemplo de reserva de plazas. Para observar confirmación, reintento, conflicto y reconstrucción, ejecuta `python3 -B examples/capacity.py` desde este repositorio. El [ejemplo](examples/capacity.py) conserva un único flujo en memoria y no necesita una base de datos.

## Combinar capacidades

```text
/harnessia-develop-high modela el aforo con DDD y puertos y adaptadores. Compara auditoría SQL con Event Sourcing. Solo diseño.
/harnessia-develop-mid implementa la consulta de disponibilidad. Solo PHP de producción. Ejecuta las pruebas existentes.
/harnessia-develop-mid adapta la vista de reservas a ventanas estrechas. Comprueba teclado, errores y estados vacíos.
/harnessia-develop-high revisa el contrato de eventos y explica con un diagrama qué ocurre al reintentar. Solo documentación.
```

El agente principal conserva el objetivo. Si el proyecto ya dispone de una skill especializada, se puede pedir por nombre dentro del encargo. Por ejemplo: «Usa `frontend-design` si está seleccionada; conserva los componentes actuales». Los [catálogos opcionales](references/bibliography.md#catálogos-opcionales) no se instalan ni activan al enlazar este repositorio. Respeta las restricciones de invocación de cada skill.

## Agentes

Por defecto trabaja **un agente**. Primero revisa el resultado funcional y después la calidad técnica. Estas dos pasadas no constituyen una revisión independiente. El repositorio no instala agentes ni servidores MCP.

Para una segunda opinión, si el cliente y el proyecto lo permiten, pide expresamente: «Usa un segundo agente de solo lectura para contrastar el diff con los requisitos. Devuelve hallazgos con archivo, impacto y evidencia». En OpenCode puedes mencionar un subagente configurado con `@`; en Claude Code puedes consultar los disponibles con `/agents` y solicitar uno por nombre. Si no está disponible, identifica la revisión como propia. Reserva el trabajo paralelo para tareas con límites independientes y un responsable de integración. Consulta las [reglas de delegación](references/skill-routing.md#agentes).
