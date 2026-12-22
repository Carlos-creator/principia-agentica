# Buenos principios para proyectos

Skill y guías para crear proyectos de software e IA simples, seguros y verificables, sobre todo si contienen agentes o combinan lógica determinista con LLM.

> **El LLM interpreta y propone; el código valida, autoriza y ejecuta.**

## Contenido

| Archivo | Para qué |
|---|---|
| [`SKILL.md`](skills/buenos-principios-proyectos/SKILL.md) | La skill completa |
| [`docs/metricas.md`](docs/metricas.md) | Elegir métricas de clasificación, pronóstico y agentes |
| [`docs/seguridad-agentes.md`](docs/seguridad-agentes.md) | Permisos, prompt injection y tríada letal |
| [`plantillas/AGENTS.md`](plantillas/AGENTS.md) | Reglas breves para copiar en la raíz de otro repo |

## Instalar

**Claude Code, para todos tus proyectos** (desde la raíz de este repo):

```bash
mkdir -p ~/.claude/skills
cp -r skills/buenos-principios-proyectos ~/.claude/skills/
```

**Solo en un proyecto:** copia la misma carpeta en `.claude/skills/` de ese proyecto.

**Otros agentes:** copia `plantillas/AGENTS.md` a la raíz del proyecto y completa los campos entre corchetes.

## Usar

La skill puede activarse sola al crear o revisar un proyecto. En trabajos importantes, pídela por su nombre:

> Revisa este proyecto con buenos-principios-proyectos y ordena los hallazgos por gravedad.

## Límites

- Guía al modelo, pero no garantiza que cumpla. Los permisos y límites reales van en el código y la infraestructura.
- Todavía no está evaluada en proyectos reales.

## Referencias

Redacción propia, con ideas tomadas de:

- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- [openai/skills](https://github.com/openai/skills)
- [DenisSergeevitch/agents-best-practices](https://github.com/DenisSergeevitch/agents-best-practices)
- [OWASP Top 10 para aplicaciones LLM](https://genai.owasp.org/llm-top-10/)
