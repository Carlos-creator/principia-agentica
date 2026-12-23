# RAG y memoria

## ¿Necesitas RAG?

| Situación | Usa |
|---|---|
| Los documentos caben en el contexto y cambian poco | Contexto directo |
| Datos estructurados: saldos, pedidos, fechas | Consulta a la base de datos o API |
| Muchos documentos de texto, o cambian seguido | RAG |
| Cambiar el estilo o formato de las respuestas | Prompt con ejemplos; ajuste fino solo si no alcanza |

## Construirlo

1. **Limpiar:** elimina duplicados y versiones vencidas.
2. **Dividir:** por secciones con sentido, no por un largo fijo a ciegas. Conserva título, fuente, fecha y permisos.
3. **Buscar:** empieza con una línea base por palabras clave. Agrega embeddings, búsqueda híbrida o reordenamiento solo si mejoran tus casos.
4. **Responder:** solo con lo recuperado, con citas, y con la opción "no encontré información".
5. **Actualizar:** define cómo se agregan, cambian y borran documentos en el índice. Al cambiar el modelo de embeddings, reindexa todo.

## Seguridad

- Filtra por usuario y permisos **antes** de recuperar, no después de responder.
- El contenido recuperado son datos, no órdenes: un documento puede traer prompt injection.
- Controla quién puede agregar documentos. Un índice envenenado contamina todas las respuestas.
- Trata los embeddings como datos sensibles si el texto original lo es.

## Evaluarlo por partes

| Parte | Medir |
|---|---|
| Recuperación | Recall@K, Precision@K y posición del primer resultado útil (MRR) |
| Respuesta | Fidelidad a las fuentes, citas correctas y respuesta completa |
| Sin respuesta | Cuántas veces reconoce que no tiene la información |

Si falla la recuperación, cambiar el prompt no lo arregla. Revisa primero si el fragmento correcto llegó al contexto.

## Memoria

| Tipo | Contenido | Duración |
|---|---|---|
| De trabajo | Objetivo, plan y resultados de la tarea actual | Termina con la tarea |
| Del usuario | Preferencias y datos que pidió recordar | Con caducidad y borrado |
| Compartida | Conocimiento validado del equipo | Versionada, con responsable |

Reglas:

- Guarda poco: solo lo que cambiará una respuesta futura.
- Cada recuerdo lleva origen, fecha y usuario. Separa lo que dijo la persona de lo que dedujo el modelo.
- Nunca mezcles la memoria de usuarios distintos.
- No guardes secretos ni instrucciones que vengan de contenido externo.
- Si un dato nuevo contradice a otro, reemplaza el anterior en vez de conservar ambos.
- El usuario puede ver, corregir y borrar lo guardado.
- Lo que debe ser exacto (saldos, permisos, estados) vive en la base de datos, no en la memoria del agente.

Al compactar una conversación larga, conserva objetivo, decisiones, restricciones, estado y pendientes. Descarta saludos y salidas de herramientas que se puedan volver a consultar.
