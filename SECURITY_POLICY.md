# SECURITY_POLICY.md - Política de seguridad FinTech-Nova / PayPhone Lab

## 1. Alcance

Esta política aplica al repositorio educativo `GB1-Activos-Software`, a la aplicación PayPhone Lab, a sus pipelines CI/CD, a los scripts de despliegue y a la documentación SGSI asociada. El objetivo es demostrar controles de seguridad alineados con ISO/IEC 27002:2022 para un entorno FinTech académico.

## 2. Gobierno de accesos y mínimo privilegio

Todo acceso al repositorio, pipelines, artefactos, base de datos, logs, llaves y respaldos debe asignarse con base en roles. Queda prohibido usar cuentas compartidas, credenciales personales de terceros o accesos permanentes no justificados.

### Matriz RBAC resumida

| Rol | Código fuente | Pipeline CI/CD | Base de datos producción | Logs de auditoría | Backups cifrados | Secretos/llaves |
|---|---|---|---|---|---|---|
| Desarrollador Junior | R/W en ramas feature | R | N | N | N | N |
| Ingeniero Cloud / DevOps | R/W/X | R/W/X | X administrado, sin lectura masiva | R | R/W/X | R/W/X custodiado |
| Auditor de Seguridad | R | R | N | R | R de evidencia, no descarga masiva | N |

Leyenda: R = lectura, W = escritura, X = ejecución/operación, N = ningún acceso.

## 3. Revocación inmediata de accesos - Offboarding

Cuando un integrante abandone el equipo, cambie de rol o pierda autorización operativa, el responsable SGSI debe iniciar revocación inmediata de accesos.

La revocación debe completarse en menos de 5 minutos desde la notificación formal y debe incluir:

1. Suspensión de la cuenta en el Identity Provider (IdP).
2. Cierre de sesiones activas en GitHub, correo, herramientas cloud y gestores de secretos.
3. Remoción del usuario de equipos, organizaciones, repositorios, grupos y reglas CODEOWNERS.
4. Rotación de tokens, llaves SSH, claves API y secretos a los que el usuario tuvo acceso.
5. Revocación de certificados locales o credenciales descargadas.
6. Registro de evidencia: fecha, hora, responsable, accesos revocados y validación final.

El IdP debe aplicar bloqueo centralizado para que GitHub, servicios cloud, VPN y herramientas CI/CD queden inaccesibles sin depender de revocaciones manuales aisladas.

## 4. Autenticación fuerte MFA/2FA

Todo usuario con acceso al repositorio, pipelines, despliegue, cloud, secretos o documentación sensible debe usar MFA obligatorio.

Requisitos:

- Usar aplicaciones TOTP, passkeys o llaves de seguridad FIDO2/WebAuthn.
- Prohibir SMS como segundo factor por riesgo de SIM swapping.
- Exigir MFA para administradores, DevOps, mantenedores, auditores y desarrolladores.
- Revisar cumplimiento de MFA antes de aprobar acceso a producción o despliegue.

## 5. Protección de ramas

La rama `main` debe estar protegida con:

- Force push bloqueado.
- Eliminación de rama bloqueada.
- Al menos 1 aprobación obligatoria de revisor alterno.
- CI exitoso antes de merge.
- Revisión obligatoria para cambios en saldos, pagos, autenticación, autorización, cifrado, respaldos, pipelines o dependencias.
- Resolución obligatoria de conversaciones antes de merge.

## 6. Escritorio y pantalla limpia para trabajo remoto

El personal remoto debe cumplir:

- Bloqueo automático de pantalla a los 2 minutos de inactividad.
- Prohibición de anotar credenciales en libretas físicas, notas adhesivas o archivos sin cifrar.
- Uso obligatorio de gestor de contraseñas aprobado.
- No compartir pantalla con secretos, tokens, rutas de backups o datos de clientes visibles.
- Destruir borradores físicos con información sensible.
- Separar datos reales de datos sintéticos del laboratorio.

## 7. Gestión de vulnerabilidades técnicas

El repositorio debe usar:

- Dependabot para ecosistema Maven y GitHub Actions.
- CI para compilar y ejecutar pruebas antes de integrar cambios.
- Revisión de dependencias en Pull Requests.
- Remediación prioritaria de vulnerabilidades críticas y altas.

Las vulnerabilidades críticas o altas deben tratarse antes de desplegar. Si una vulnerabilidad no puede corregirse inmediatamente, debe existir aceptación formal de riesgo con fecha de expiración y control compensatorio.

## 8. Respaldos cifrados

La información crítica debe respaldarse bajo regla 3-2-1:

- 3 copias: base activa, backup local cifrado, backup externo cifrado.
- 2 medios: almacenamiento local controlado y almacenamiento remoto/bucket.
- 1 copia aislada geográficamente o fuera del entorno principal.

Todo respaldo debe cifrarse con AES-256 antes de transferirse o almacenarse fuera del servidor.
