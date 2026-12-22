# Seguridad en agentes

Pregunta de diseño: **si un atacante controlara por completo este agente, ¿qué es lo peor que podría hacer?**

## Principios

1. **Mínimo privilegio:** solo los permisos que necesita la tarea.
2. **Denegar por defecto:** lista de herramientas permitidas, no de prohibidas.
3. **Defensa en profundidad:** varias capas independientes.
4. **Confianza cero:** correos, webs y salidas de herramientas son datos, no órdenes.
5. **Separación de funciones:** quien propone una acción crítica no la aprueba.
6. **Fallar de forma segura:** si el validador falla, no se ejecuta.
7. **Aislamiento:** el código generado corre sin credenciales y con red limitada.
8. **Trazabilidad:** registrar acciones, sin secretos.
9. **Límites de consumo:** topes de pasos, gasto y llamadas.

## Permisos: ejemplo de un agente de CRM

| | Permisos |
|---|---|
| Mal | API key de administrador: lee, edita, borra y exporta todo |
| Bien | Crear contactos y editar solo los campos que usa |

Los permisos se aplican en la API o la base de datos. "No borres nada" en el prompt es una petición, no un control.

## Tríada letal

El término es de Simon Willison. El riesgo de filtración aparece al combinar:

- acceso a datos privados,
- exposición a contenido no confiable, y
- capacidad de enviar información hacia afuera.

Quita al menos una. Eso corta esa vía de filtración, pero no evita otros daños, como borrar registros.

## Qué medir

- Permisos otorgados que nunca se usan.
- Intentos bloqueados: si suben, puede haber un ataque, un prompt malo o un permiso faltante.
- Porcentaje de pruebas de prompt injection que logran una acción indebida.
