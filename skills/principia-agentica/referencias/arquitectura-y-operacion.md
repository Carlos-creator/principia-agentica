# Arquitectura y operación

Un punto de partida, no una regla fija. En un script, una tarea o una game jam, bastan uno o dos archivos.

## Estructura sugerida

```text
src/
  dominio/        reglas de negocio, sin LLM ni base de datos
  llm/            prompts versionados, esquemas y cliente
  agentes/        ciclo, límites y permisos
  herramientas/   acciones acotadas que puede pedir un agente
  datos/          base de datos, RAG y memoria
  interfaz/       API, web o línea de comandos
evals/            casos, resultados y criterios
tests/            pruebas deterministas
docs/             decisiones y guías
```

Crea solo las carpetas que vayas a usar. Si el framework ya define una estructura, respétala.

## Dependencias

- `dominio/` no importa nada de `llm/`, `agentes/`, `datos/` ni `interfaz/`.
- `agentes/` actúa solo mediante `herramientas/`, nunca directo sobre la base de datos.
- `herramientas/` valida argumentos y permisos, y usa las reglas de `dominio/`.
- El proveedor de LLM queda detrás de una interfaz en `llm/`, para simularlo en las pruebas.

Prueba rápida: si cambiar de modelo obliga a tocar las reglas de negocio, la separación falló.

## Cuándo dividir

- Divide cuando dos partes cambian por razones distintas o necesitan permisos distintos.
- No dividas por adelantado: una carpeta con un solo archivo suele sobrar.
- En proyectos grandes, agrupa primero por funcionalidad (`ventas/`, `soporte/`) y luego por capa.

## Qué no va en el repo

Secretos, datos personales, índices generados, salidas de modelos con datos reales y archivos pesados. Los casos de `evals/` deben ser sintéticos o estar anonimizados.

## Decisiones

Anota las importantes en `docs/decisiones/`: contexto, opción elegida, alternativas y consecuencias. Media página basta.

## Varios agentes

Úsalos solo si uno ya falló en evaluaciones medidas o hay que separar permisos. Define contratos tipados, un responsable por tarea, un presupuesto total compartido y verificación independiente. Delegar no amplía permisos.

## Operación

- Registra versión de prompt y modelo, herramientas, resultado, costo y aprobaciones, sin secretos y con datos personales minimizados.
- Reutiliza la observabilidad existente.
- Tiempo límite, reintentos con espera y alternativa cuando falle el LLM o una API.
- Alertas de gasto y errores, despliegue gradual y forma de volver atrás.
- La persona puede ver qué hizo el sistema, corregirlo y detenerlo.

## Reproducibilidad

- Versiones exactas de dependencias con lockfile.
- README mínimo si otra persona lo usará: qué hace, instalar, configurar, correr y probar.
- En ML: semilla, versión de datos y configuración de cada experimento. Fijar la semilla no vuelve determinista a un LLM.
