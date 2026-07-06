# Plan de pruebas autorizado

## Reglas

Registrar fecha, operador, snapshot, IP origen, modo y resultado. No efectuar fuerza bruta,
persistencia, evasión, escaneo fuera de la IP de la VM ni usar datos reales.

| Caso | Modo | Acción | Resultado esperado |
|---|---|---|---|
| T01 | Seguro | Iniciar sesión con credenciales inválidas | Acceso rechazado |
| T02 | Seguro | Usuario `analista` solicita `/audit` | HTTP 403 |
| T03 | Seguro | `analista` abre `/transactions/2001` | No revela el movimiento |
| T04 | Lab | `analista` abre `/transactions/2001` | Evidencia IDOR intencional |
| T05 | Seguro | Enviar POST sin token CSRF | Solicitud rechazada |
| T06 | Lab | Enviar POST sin token CSRF | Evidencia del control desactivado |
| T07 | Ambos | Buscar texto con caracteres especiales | Sin error SQL ni datos ajenos |
| T08 | Ambos | Monto 0, negativo o mayor a 5.000 | Validación rechaza la operación |
| T09 | Seguro | Revisar cabeceras | CSP y protección de frame presentes |
| T10 | Infra | Probar puerto desde origen no autorizado | Firewall bloquea conexión |
| T11 | Recuperación | Restaurar snapshot limpio | Servicio recuperado y datos de sesión eliminados |

Las diferencias T03/T04 y T05/T06 constituyen la demostración antes/después para medir la eficacia
de los controles. Conserve capturas, hora, resultado y hash de archivos exportados.
