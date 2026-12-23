# Principia Agentica

Skill y guías para crear proyectos de software e IA simples, seguros y verificables, sobre todo si contienen agentes o combinan lógica determinista con LLM.

> **El LLM interpreta y propone; el código valida, autoriza y ejecuta.**

## Contenido

| Archivo | Para qué |
|---|---|
| [`SKILL.md`](skills/principia-agentica/SKILL.md) | La skill: puertas de control y reglas centrales |
| [`referencias/arquitectura-y-operacion.md`](skills/principia-agentica/referencias/arquitectura-y-operacion.md) | Carpetas, dependencias, varios agentes y operación |
| [`referencias/rag-y-memoria.md`](skills/principia-agentica/referencias/rag-y-memoria.md) | Cuándo usar RAG, cómo evaluarlo y tipos de memoria |
| [`referencias/metricas.md`](skills/principia-agentica/referencias/metricas.md) | Elegir métricas de clasificación, pronóstico y agentes |
| [`referencias/seguridad.md`](skills/principia-agentica/referencias/seguridad.md) | Permisos, prompt injection, tríada letal, web y datos personales |
| [`plantillas/AGENTS.md`](plantillas/AGENTS.md) | Reglas breves para copiar en la raíz de otro repo |
| [`herramientas/evaluar.py`](herramientas/evaluar.py) | Evaluar un clasificador binario desde un CSV |

## Instalar

**Claude Code, para todos tus proyectos** (desde la raíz de este repo):

```bash
mkdir -p ~/.claude/skills
cp -r skills/principia-agentica ~/.claude/skills/
```

**Solo en un proyecto:** copia la misma carpeta en `.claude/skills/` de ese proyecto.

**Otros agentes:** copia `plantillas/AGENTS.md` a la raíz del proyecto y completa los campos entre corchetes.

## Usar

La skill puede activarse sola al crear o revisar un proyecto. En trabajos importantes, pídela por su nombre:

> Revisa este proyecto con principia-agentica y ordena los hallazgos por gravedad.

## Evaluar un clasificador

Requiere Python 3.9 o superior, sin dependencias. Los CSV llevan las columnas `y` (0 o 1) y `p` (probabilidad de la clase 1):

```bash
python herramientas/evaluar.py test.csv --validacion val.csv --costo-fp 1 --costo-fn 5
```

Entrega métricas de probabilidad, orden y decisión, intervalos de confianza y línea base. Elige el umbral en validación según tus costos.

Correr las pruebas:

```bash
cd herramientas && python -m unittest
```

## Límites

- Guía al modelo, pero no garantiza que cumpla. Los permisos y límites reales van en el código y la infraestructura.

## Referencias

Redacción propia, con ideas tomadas de:

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- [openai/skills](https://github.com/openai/skills)
- [DenisSergeevitch/agents-best-practices](https://github.com/DenisSergeevitch/agents-best-practices)
- [OWASP Top 10 para aplicaciones LLM](https://genai.owasp.org/llm-top-10/)

## Licencia

[MIT](LICENSE)
