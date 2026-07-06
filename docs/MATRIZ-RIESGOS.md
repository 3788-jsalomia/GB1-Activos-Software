# Matriz de riesgos

Escala: probabilidad (P) e impacto (I) de 1 a 5; nivel inherente = P × I. Criterio: 1–4 bajo,
5–9 medio, 10–16 alto y 17–25 crítico.

| ID | Riesgo | P | I | Inherente | Tratamiento/controles | Residual | Responsable |
|---|---|---:|---:|---:|---|---:|---|
| R1 | Explotación externa del SO sin soporte | 5 | 5 | 25 | Red host-only, firewall, sin Internet, snapshot | 8 | Administrador |
| R2 | Fuga de credenciales del laboratorio | 4 | 3 | 12 | Cuentas exclusivas, cambio y destrucción al cierre | 4 | Administrador |
| R3 | Acceso a transacción ajena por IDOR | 4 | 4 | 16 | Modo seguro valida propietario; prueba negativa | 4 | Desarrollador |
| R4 | Solicitud forjada por ausencia de CSRF | 4 | 3 | 12 | Token CSRF en modo seguro, SameSite | 3 | Desarrollador |
| R5 | Alteración o pérdida de evidencias | 3 | 4 | 12 | Solo auditor, exportación, hash y copia protegida | 4 | Auditor |
| R6 | Uso accidental de datos reales | 3 | 5 | 15 | Avisos, datos sintéticos, revisión previa y borrado | 5 | Responsable SGSI |
| R7 | Movimiento lateral hacia la LAN | 4 | 5 | 20 | Sin bridge, sin carpetas compartidas, reglas IP | 5 | Administrador |
| R8 | Denegación de servicio por recursos limitados | 3 | 3 | 9 | Límites JVM, snapshot y ventana controlada | 4 | Administrador |
| R9 | Marca confundida con servicio real | 2 | 4 | 8 | Identidad P·LAB y avisos visibles | 2 | Responsable SGSI |
| R10 | Dependencias obsoletas por compatibilidad | 4 | 4 | 16 | SBOM/revisión, aislamiento y plan de migración | 8 | Desarrollador |

Los riesgos residuales iguales o mayores a 8 requieren aceptación escrita antes de ejecutar. El
uso de Windows Server 2008 no se considera mitigado para producción; solo se tolera temporalmente
por el objetivo pedagógico y el aislamiento compensatorio.
