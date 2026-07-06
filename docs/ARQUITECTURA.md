# Arquitectura y flujo del laboratorio

## Alcance técnico

Un navegador accede a la aplicación Spring Boot mediante HTTP en una red de laboratorio. La
aplicación aplica autenticación y autorización, ejecuta reglas de negocio y persiste datos
sintéticos en H2. El archivo de base de datos permanece dentro de la VM.

```text
[Equipo de pruebas] -- red host-only --> [VM Windows Server 2008]
                                           |-- Java 8 / aplicación :8080
                                           |-- H2 ./data/payphone-lab.mv.db
                                           `-- logs / evidencias
```

La configuración predeterminada escucha en `127.0.0.1`. Para pruebas desde otra VM, cambiar de
forma consciente `server.address` por la IP host-only y limitar el firewall a la IP del equipo
evaluador.

## Procesos simulados

1. **Acceso:** un analista o auditor inicia sesión.
2. **Pago:** el analista registra comercio y monto ficticios; se valida un rango de USD 0,01–5.000.
3. **Consulta:** el usuario ve únicamente sus movimientos en modo seguro.
4. **Auditoría:** cada alta genera un evento; solo el rol auditor consulta la bitácora.
5. **Incidente:** el responsable preserva evidencias, contiene la VM, recupera un snapshot y registra lecciones.

## Activos y fronteras de confianza

| Activo | Propietario | Clasificación | Protección principal |
|---|---|---|---|
| Código fuente | Líder del laboratorio | Interno | Git y revisión |
| Datos sintéticos | Responsable de pruebas | Interno | ACL, respaldo y borrado |
| Credenciales de laboratorio | Administrador | Confidencial | Cambio, mínimo privilegio |
| Bitácora y evidencias | Auditor | Confidencial | Integridad y acceso restringido |
| VM y snapshots | Administrador | Interno | Cifrado del host y acceso físico |

Internet, la red corporativa y cualquier API real quedan fuera del alcance y no deben conectarse.
