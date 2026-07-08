# Fase 3 - Implementación de controles de seguridad

## Contexto

El equipo asume el rol de Ingeniería de Seguridad / DevSecOps para una FinTech académica que procesa pagos simulados. La implementación se realiza sobre PayPhone Lab y el repositorio educativo `GB1-Activos-Software`.

Estándares de referencia:

- ISO/IEC 27002:2022.
- GDPR como referencia de privacidad.
- Lineamientos base PCI-DSS como referencia para protección de datos de pago.

## Reto 1 - Gobierno de accesos, offboarding y privilegios

Controles ISO/IEC 27002:2022 relacionados:

- 5.15 Control de acceso.
- 5.18 Derechos de acceso privilegiado.
- 6.6 Terminación o cambio de empleo.

### Matriz RBAC

| Recurso / Rol | Desarrollador Junior | Ingeniero Cloud / DevOps | Auditor de Seguridad |
|---|---:|---:|---:|
| Repositorio - ramas feature | R/W | R/W/X | R |
| Repositorio - rama main | N directo, PR obligatorio | N directo, PR obligatorio | R |
| Pipeline CI | R | R/W/X | R |
| Pipeline CD | N | R/W/X | R |
| Base de datos de producción | N | X administrado, sin lectura masiva | N |
| Logs operativos | N | R | R |
| Logs de auditoría | N | R limitado | R |
| Secretos y llaves | N | R/W/X custodiado | N |
| Backups cifrados | N | R/W/X | R de evidencia |

Leyenda: R = lectura, W = escritura, X = ejecución/operación, N = ningún acceso.

### Offboarding en menos de 5 minutos

La política está implementada en [`SECURITY_POLICY.md`](../SECURITY_POLICY.md). El proceso exige suspensión centralizada en IdP, cierre de sesiones, remoción de permisos, rotación de secretos y evidencia de revocación.

### Pantalla y escritorio limpio

La política obliga a:

- Bloqueo automático a los 2 minutos.
- Prohibición de libretas físicas para credenciales.
- Uso de gestor de contraseñas.
- No exponer secretos en pantalla compartida.
- Separación entre datos reales y sintéticos.

## Reto 2 - Hardening del repositorio y autenticación fuerte

Controles ISO/IEC 27002:2022 relacionados:

- 5.15 Control de acceso.
- 8.5 Autenticación segura.

### MFA organizacional

El repositorio documenta MFA obligatorio en `SECURITY_POLICY.md`. Se exige TOTP, passkeys o FIDO2/WebAuthn. SMS queda prohibido como segundo factor por riesgo de SIM swapping.

### Protección de ramas

Artefactos implementados:

- `.github/CODEOWNERS`: define revisión obligatoria de cambios sensibles.
- `.github/workflows/ci.yml`: exige compilación y pruebas.
- `.github/workflows/sca.yml`: agrega revisión de dependencias en PR.

Configuración que debe activarse en GitHub:

1. Ir a `Settings > Branches > Add branch protection rule`.
2. Branch name pattern: `main`.
3. Activar `Require a pull request before merging`.
4. Activar mínimo `1` aprobación.
5. Activar `Require review from Code Owners`.
6. Activar `Require status checks to pass before merging`.
7. Seleccionar checks: `CI / Build and test` y `SCA / Dependency review`.
8. Activar `Block force pushes`.
9. Activar `Restrict deletions`.

## Reto 3 - DevSecOps y gestión de vulnerabilidades técnicas

Control ISO/IEC 27002:2022 relacionado:

- 8.8 Gestión de vulnerabilidades técnicas.

### SCA implementado

Artefactos implementados:

- `.github/dependabot.yml`: monitorea dependencias Maven y GitHub Actions semanalmente.
- `.github/workflows/sca.yml`: ejecuta dependency review en Pull Requests y genera árbol de dependencias Maven.
- `.github/workflows/ci.yml`: compila, prueba y genera el JAR.

### Criterio de mitigación

Las vulnerabilidades críticas o altas no deben llegar a `main`. El workflow SCA falla ante severidad alta en Pull Requests. Dependabot genera PRs de actualización para librerías vulnerables u obsoletas.

Evidencia local generada:

- `docs/SCA_EVIDENCIA_DEPENDENCIAS.md`.

## Reto 4 - Estrategia de resiliencia y respaldos cifrados

Control ISO/IEC 27002:2022 relacionado:

- 8.13 Respaldos de información.

### Arquitectura 3-2-1

```mermaid
flowchart LR
  DB[(Base activa H2 / transacciones)]
  L1[Backup local cifrado AES-256]
  L2[Repositorio interno de respaldos]
  R1[Bucket remoto cifrado]
  R2[Región aislada / copia offsite]

  DB --> L1
  L1 --> L2
  L1 --> R1
  R1 --> R2
```

Distribución:

- Copia 1: base activa en servidor de laboratorio.
- Copia 2: respaldo local cifrado en `C:\PayPhoneLab\backups`.
- Copia 3: respaldo offsite cifrado en bucket o recurso remoto.
- Medios: disco local controlado y almacenamiento remoto.
- Copia aislada: región o ubicación separada del entorno principal.

### Scripts de automatización y cifrado

Implementados:

- `scripts/backup-encrypted.ps1` para Windows Server.
- `scripts/backup-encrypted.sh` para entornos Linux.

Ambos usan cifrado simétrico AES-256-CBC con PBKDF2, 200000 iteraciones y passphrase externa por variable de entorno `BACKUP_PASSPHRASE`.

Ejemplo Windows:

```powershell
$env:BACKUP_PASSPHRASE="cambiar-en-gestor-de-secretos"
powershell -ExecutionPolicy Bypass -File scripts\backup-encrypted.ps1
```

Ejemplo Linux:

```bash
export BACKUP_PASSPHRASE="cambiar-en-gestor-de-secretos"
bash scripts/backup-encrypted.sh
```

## Evidencias en el repositorio

| Entregable | Archivo |
|---|---|
| Política corporativa, RBAC, offboarding, MFA, clean desk | `SECURITY_POLICY.md` |
| Revisión por propietarios de código | `.github/CODEOWNERS` |
| Dependabot Maven y GitHub Actions | `.github/dependabot.yml` |
| CI | `.github/workflows/ci.yml` |
| CD | `.github/workflows/cd.yml` |
| SCA | `.github/workflows/sca.yml` |
| Backup cifrado Windows | `scripts/backup-encrypted.ps1` |
| Backup cifrado Linux | `scripts/backup-encrypted.sh` |
