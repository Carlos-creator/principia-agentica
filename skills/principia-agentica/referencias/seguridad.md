# Seguridad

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

## Aplicaciones y datos

**Siempre**
- Secretos en variables de entorno o gestor. Incluye `.env.example` y `.gitignore`. Si un secreto llegó a un repositorio remoto, rótalo primero y limpia el historial después.
- Valida entradas en el servidor con esquema. Consultas parametrizadas y salida escapada.
- Autorización por recurso en cada petición, no solo autenticación.
- Contraseñas con argon2, scrypt o bcrypt, con una biblioteca de autenticación probada.
- Errores genéricos al usuario y detalle solo en logs.

**Cuando aplique**
- URL dada por el usuario: lista permitida, bloqueo de IP privadas y sin redirecciones (SSRF).
- Webhooks: verifica la firma y evita procesar repetidos.
- Archivos subidos: limita tipo y tamaño, y verifica el contenido.
- Rutas: resuelve enlaces simbólicos y exige que el destino quede dentro de una carpeta permitida.
- Cookies `httpOnly`, `sameSite` y `secure` en producción; CORS con orígenes explícitos; límite de intentos en el login.

**Dependencias y skills de terceros**
- Verifica que existan, su nombre exacto, su mantenimiento y sus scripts de instalación. Una auditoría limpia no prueba que un paquete sea confiable.
- Lee completas las skills y servidores MCP antes de instalarlos, fija su versión y desconfía de los que se actualizan solos.

**Datos personales**
- Recolecta solo lo que tenga un propósito. Define retención y borrado real, incluidos copias e historiales.
- Enviar datos a un proveedor de LLM es compartirlos con un tercero: minimiza o anonimiza.
- Con datos de personas en Chile, menciona la Ley 21.719 y verifica su estado vigente antes de afirmar obligaciones.
