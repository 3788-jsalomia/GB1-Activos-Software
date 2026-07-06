# SGSI del laboratorio

## Alcance y política

El SGSI cubre el diseño, operación y eliminación del laboratorio P·LAB: código, VM Windows Server
2008, base H2, credenciales, bitácoras, snapshots, equipo evaluador y participantes autorizados.
Su objetivo es permitir aprendizaje reproducible preservando confidencialidad, integridad y
disponibilidad. Se prohíben datos reales, pruebas contra terceros y conexión del modo vulnerable a
redes no aisladas.

## Roles

| Rol | Responsabilidad |
|---|---|
| Patrocinador/docente | Autoriza alcance, horario y participantes |
| Responsable del SGSI | Mantiene riesgos, controles y evidencias |
| Administrador | Endurece VM, cuentas, firewall, snapshots y respaldos |
| Evaluador | Ejecuta únicamente los casos aprobados |
| Auditor | Revisa trazabilidad y cierre, sin operar pagos |

Una persona puede asumir varios roles en el ejercicio, pero debe documentarse la excepción a la
segregación de funciones.

## Ciclo PDCA

- **Planificar:** alcance, inventario, responsables, matriz de riesgos, reglas de participación.
- **Hacer:** aislamiento, despliegue seguro, snapshot, capacitación y ejecución autorizada.
- **Verificar:** revisión de logs, casos de prueba, accesos, evidencias y eficacia de controles.
- **Actuar:** corregir hallazgos, actualizar riesgos, restaurar o destruir la VM y registrar lecciones.

## Controles de referencia ISO/IEC 27001:2022

| Control | Aplicación en el laboratorio | Evidencia |
|---|---|---|
| A.5.1 Políticas | Política de uso y alcance aprobada | Acta firmada |
| A.5.9 Inventario | VM, código, datos, cuentas y snapshots inventariados | Inventario versionado |
| A.5.15 Control de acceso | Roles USER/AUDITOR y mínimo privilegio | Capturas y pruebas 403 |
| A.5.24 Incidentes | Procedimiento de detección, contención y recuperación | Formato de incidente |
| A.8.8 Vulnerabilidades | Fallos intencionales registrados y con modo seguro | Matriz y resultados |
| A.8.9 Configuración | Línea base de red, firewall y aplicación | Checklist firmado |
| A.8.13 Respaldo | Snapshot previo y copia controlada de evidencias | Registro de restauración |
| A.8.15 Registro | Bitácora de pagos y eventos del sistema | Exportación con hash |
| A.8.20 Seguridad de red | Segmento host-only y lista de IP permitida | Reglas de firewall |
| A.8.25 Desarrollo seguro | Validación, consultas parametrizadas y pruebas | Código y reporte Maven |

## Métricas y revisión

- 100 % de activos y participantes registrados antes de iniciar.
- 100 % de casos ejecutados dentro del alcance autorizado.
- 0 datos reales y 0 conexiones externas durante el modo vulnerable.
- Tiempo de contención objetivo menor a 15 minutos.
- Restauración del snapshot demostrada al menos una vez.

El responsable revisa estas métricas al finalizar cada sesión y actualiza riesgos, controles y
acciones correctivas. La aceptación de riesgos residuales corresponde al patrocinador/docente.
