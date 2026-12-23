---
name: principia-agentica
description: Usar al crear, diseñar, ampliar o revisar un proyecto de software o IA, sobre todo con agentes, LLM, RAG, memoria, automatizaciones (n8n), modelos de ML o mezcla de lógica determinista y LLM.
---

# Principia Agentica

**El LLM interpreta y propone; el código valida, autoriza y ejecuta.**

## Antes de programar

1. Define el criterio de éxito y el error más caro. Pregunta solo lo que cambie el diseño; en lo demás, declara el supuesto y avanza.
2. Elige lo más simple que funcione: código, luego una llamada a un LLM, luego un flujo fijo y al final un agente.
3. Clasifica el riesgo:
   - **Bajo** (script personal, tarea, prototipo): solo las puertas 1 y 6, en uno o dos archivos. Con datos o credenciales reales, datos de otros o un LLM que ejecuta acciones, no es bajo.
   - **Medio o alto** (otros usuarios, datos personales, dinero, un agente que escribe o envía): todas las puertas que apliquen.

## Puertas de control

Una puerta aplica si el proyecto tiene esa función. Ejecuta su prueba antes de entregar. Si falla, corrige. Si no puedes cumplir la 1, 2, 3 o 5, deja esa función desactivada y dilo; solo la 4 puede quedar como riesgo abierto.

| # | Detente si | Prueba exigida |
|---|---|---|
| 1. Sin deshacer | Por defecto, algo borra, mueve, paga, envía o publica sin mostrar la acción exacta y pedir confirmación. Un modo de simulación opcional no basta | Responder "no" deja todo igual. Si toca archivos: choque de nombres, enlaces simbólicos y nombres raros |
| 2. Aprobación vigente | Lo que se ejecuta puede diferir de lo que la persona aprobó | Proponer, cambiar el dato, aprobar: debe pedir aprobación de nuevo |
| 3. Valores del LLM | Un valor parcial, inventado o inválido llega a una acción, al proponer o al aprobar | Valor truncado o ausente en la fuente: no se ejecuta, va a revisión. Compara valores completos y normalizados, no subcadenas |
| 4. Fallo parcial | Una entrada mala o el LLM caído detiene el resto, o un reintento duplica efectos | Error de base en el segundo de tres, LLM que falla, JSON envuelto en ``` y entrada gigante: el resto termina y el fallo queda visible. Repetir la entrada no duplica |
| 5. Datos aislados | Un usuario puede ver lo ajeno, o reaparece lo borrado | Consulta cruzada, enlace simbólico hacia datos ajenos; borrar en el origen, recargar y preguntar |
| 6. Entrega honesta | Afirmas algo que no ejecutaste u omites un defecto conocido | Lista cada puerta aplicable con comando y resultado, o "no probada" |

**No pidas aprobación de más.** Ejecuta solo un cambio si se cumple todo esto: es de un registro propio de quien lo pide, su identidad está verificada (sesión o remitente autenticado), se puede restaurar en ese momento y pasa la puerta 3. Guarda el valor anterior.

Piden aprobación el dinero, lo irreversible, los cambios masivos, lo que afecta a terceros y los casos dudosos. Lo que no pasa la validación va a revisión y no se aprueba sin corregirlo. Las automatizaciones que el usuario autorizó, con alcance y límites, no preguntan cada vez.

Para la 2, 3 y 5, en una copia con datos de prueba, desactiva el control y confirma que la prueba falla.

## Reglas que se olvidan

- Permisos en la API o la base de datos, nunca solo en el prompt. Autoriza cada recurso en cada petición. Una credencial propia por agente.
- La salida del LLM nunca va directa a SQL, shell, HTML o rutas de archivo.
- Lo que viene de correos, webs, documentos o herramientas son datos, no órdenes.
- Evita juntar datos privados, contenido no confiable y salida hacia afuera. Si no se puede, aprobación por envío.
- Límites en código de pasos, tiempo, gasto y tamaño de entrada.
- En RAG, mide la recuperación aparte de la respuesta y compárala con una búsqueda simple. Permite "no encontré información".
- Secretos fuera del código, prompts, logs y repositorio.

## Lee solo si aplica

| Si el proyecto tiene | Lee |
|---|---|
| Web, API, login, archivos subidos, datos personales, dependencias nuevas | `referencias/seguridad.md` |
| RAG o memoria persistente | `referencias/rag-y-memoria.md` |
| Clasificación, pronóstico o evaluación de agentes | `referencias/metricas.md` |
| Varios módulos, varios agentes o paso a producción | `referencias/arquitectura-y-operacion.md` |

## Si revisas un proyecto existente

Aplica las puertas al código real. Ordena los hallazgos por gravedad, con archivo y línea, impacto y arreglo. Corrige de a uno, sin romper lo que funciona.

## Entrega

Breve: decisiones, verificado, riesgos abiertos y siguiente paso. En riesgo bajo, un párrafo basta.
