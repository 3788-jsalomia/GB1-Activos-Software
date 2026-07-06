# Plan de trabajo de Alomia Johan - SGSI P.LAB

Guía basada en las actividades 1A, 2A y 3A del grupo B1. Johan desempeña el rol **Custodio de
Activos de Software/Datos**. Este documento convierte la RACI y el inventario en acciones y
evidencias concretas.

## 1. Qué le corresponde a Johan

### Responsabilidad directa (R)

1. Seguridad del código y las APIs.
2. Base de datos y respaldos.
3. Cifrado y gestión de llaves.
4. Custodia de ACT-01, ACT-02, ACT-05 y ACT-06.

### Participación como consultado (C)

- Definición de política y objetivos del SGSI.
- Gestión y reporte de riesgos.
- Hardening de VMs y endpoints.
- Comunicación y capacitación del equipo.

### Participación como informado (I)

- Auditoría y cumplimiento normativo: Camila ejecuta y Johan entrega evidencias cuando se soliciten.

## 2. Preparación del espacio de evidencias

En la laptop de Johan, no dentro del repositorio compartido, crear:

```text
EVIDENCIAS-JOHAN/
|-- 01-inventario/
|-- 02-codigo-api/
|-- 03-base-datos-respaldo/
|-- 04-cifrado-llaves/
|-- 05-emulador-web/
|-- 06-pruebas/
`-- 07-actas/
```

Para cada evidencia registrar: código, fecha/hora, responsable, activo, descripción, ubicación,
SHA-256 y resultado. No incluir contraseñas, llaves privadas, cookies, bases con datos reales ni el
archivo `.p12`.

Formato sugerido:

| Campo | Ejemplo |
|---|---|
| ID | EVI-JOHAN-001 |
| Activo | ACT-02 |
| Actividad | Revisión de dependencias y pruebas |
| Fecha | AAAA-MM-DD HH:mm COT |
| Archivo | resultado-pruebas.txt |
| SHA-256 | Salida de `certutil -hashfile archivo SHA256` |
| Resultado | Conforme / No conforme |

## 3. Actividad 1A: validar el alcance desde Software/Datos

Johan no aprueba el alcance, pero debe ser consultado y confirmar lo siguiente:

1. Verificar que dentro del alcance aparezcan aplicación, base ficticia, cliente web, certificados,
   hashing, sesiones y registros.
2. Confirmar que no se consumen APIs reales de PayPhone, bancos o redes de tarjetas.
3. Confirmar que la base contiene exclusivamente usuarios, comercios y pagos sintéticos.
4. Confirmar que el repositorio y los respaldos quedan dentro del entorno autorizado.
5. Registrar una observación: las láminas 1A y 3A describen un servidor Linux, pero el requisito de
   implementación actual es Windows Server 2008. Proponer esta redacción corregida:

> VM Servidor de aplicaciones: backend simulado P.LAB ejecutado con Java 8 en Windows Server 2008,
> dentro de una red virtual host-only y sin conexión con servicios reales.

6. Enviar la observación a Camila para aprobación y a Oscar para que la arquitectura de VM sea
   coherente.
7. Guardar `EVI-JOHAN-001_revision-alcance.pdf` o captura del visto bueno.

Criterio de finalización: ninguna dependencia real o dato real está dentro del flujo y la plataforma
Windows queda reflejada en el alcance aprobado.

## 4. Actividad 2A: aceptar el rol y ejecutar la RACI

1. Leer el acta y comprobar que el rol diga `Custodio de Activos de Software / Datos`.
2. Firmar el acta únicamente después de aceptar la custodia de ACT-01, ACT-02, ACT-05 y ACT-06.
3. Entregar a Camila un canal de contacto y un suplente para incidencias.
4. Acordar con Oscar la frontera: Johan configura aplicación, datos y criptografía; Oscar configura
   SO, hipervisor, firewall y acceso a la VM.
5. Acordar con Camila que cambios de riesgo alto requieren aprobación antes del despliegue.
6. Guardar el acta firmada como `EVI-JOHAN-002_acta-rol.pdf`.

No firmar por Camila u Oscar. Cada integrante conserva la responsabilidad de su propia aceptación.

## 5. ACT-02: seguridad del código y APIs

### 5.1 Control del repositorio

1. Trabajar exclusivamente en `C:\Users\ASUS\Documents\PAYPHONE`.
2. Comprobar que `.gitignore` excluye `data/`, `backups/`, `certs/`, evidencias, logs y almacenes de
   llaves.
3. Antes de cada entrega ejecutar `git status --short` y revisar manualmente que no haya secretos.
4. No publicar el repositorio como proyecto público mientras contenga instrucciones del modo
   vulnerable.

### 5.2 Revisión técnica

Comprobar en el código:

- consultas SQL parametrizadas;
- autorización por propietario de transacción;
- rol AUDITOR en `/audit`;
- protección CSRF en modo seguro;
- validación del monto y comercio;
- contraseñas con BCrypt;
- mensajes de error restringidos;
- CSP, frame denial y cookies HttpOnly/SameSite;
- modo vulnerable desactivado por defecto.

El modo `lab` contiene debilidades deliberadas. Johan debe asegurar que `LAB_MODE=false` sea el
valor predeterminado y que la VM esté aislada antes de activarlo.

### 5.3 Compilación y pruebas

Desde la raíz del proyecto:

```powershell
mvn clean test
mvn package -DskipTests
certutil -hashfile target\payphone-lab.jar SHA256
```

Guardar el reporte de Maven, la lista de tres pruebas superadas y el hash del JAR como
`EVI-JOHAN-003`. El JAR que se instale en la VM debe tener el mismo hash que el compilado.

### 5.4 Control de cambios

Para cada cambio registrar: solicitante, justificación, activos afectados, riesgo, pruebas, aprobador,
fecha de despliegue y plan de reversión. Camila aprueba; Johan implementa; Oscar despliega en la VM.

## 6. ACT-01: base de datos ficticia y respaldos

### 6.1 Protección de datos

1. Revisar `src/main/resources/data.sql` y confirmar que todos los nombres y pagos son ficticios.
2. Prohibir números de tarjeta, cédulas, teléfonos, correos y credenciales reales.
3. Definir `DB_PASSWORD` con una clave exclusiva antes de iniciar el servicio.
4. Restringir permisos NTFS de `C:\PayPhoneLab\data` a la cuenta del servicio y administradores.
   Oscar ejecuta el cambio de ACL; Johan verifica que otro usuario no pueda leer el archivo.
5. Mantener la base H2 sin consola web y sin puerto independiente.

### 6.2 Respaldo

1. Detener la aplicación para obtener una copia consistente.
2. Ejecutar desde `C:\PayPhoneLab`:

```bat
scripts\backup-data.bat
```

3. Confirmar que se creó `backups\payphone-data-FECHA-HORA` con la base y `SHA256.txt`.
4. Copiar el respaldo a un medio del laboratorio autorizado y cifrado; no usar correo o nube personal.
5. Registrar custodio, ubicación, hora, hash y periodo de retención.

### 6.3 Restauración obligatoria

1. Detener el servicio y tomar snapshot de la VM.
2. Renombrar temporalmente la carpeta `data` existente.
3. Crear una nueva `data` y copiar dentro el archivo respaldado.
4. Calcular SHA-256 y compararlo con `SHA256.txt`.
5. Iniciar el servicio y verificar login, lista de movimientos y auditoría.
6. Documentar tiempo de recuperación, resultado y capturas.
7. Detener el servicio y restaurar el snapshot si fue solo una prueba.

Un respaldo no se considera control eficaz hasta que la restauración haya sido demostrada.

## 7. ACT-05: cifrado, certificados y llaves

### 7.1 Generar certificado del laboratorio

En la VM, con la aplicación detenida:

```bat
set TLS_KEYSTORE_PASSWORD=una-frase-larga-exclusiva
scripts\generate-lab-certificate.bat
```

El script crea un PKCS#12 RSA-2048/SHA-256 por 90 días. Es autofirmado, por lo que el navegador
mostrará una advertencia hasta que el certificado público se agregue al almacén de confianza del
equipo evaluador. Esto es aceptable solo en el laboratorio.

### 7.2 Custodia

1. No subir `certs\payphone-lab.p12` a Git ni compartirlo como evidencia.
2. Comunicar la contraseña por un canal distinto al usado para transferir el archivo.
3. Limitar lectura del `.p12` a la cuenta del servicio y administradores.
4. Conservar como evidencia únicamente `certificate-inventory.txt`, el hash, fecha de expiración y
   captura HTTPS; ocultar datos sensibles si aparecen.
5. Rotar el certificado si se divulga la clave, cambia el custodio o llega a 15 días de vencer.
6. Destruir el almacén al terminar el laboratorio y dejar registro de la eliminación.

### 7.3 Iniciar con TLS

Copiar junto al JAR `application-tls.properties`, definir ambas contraseñas y ejecutar:

```bat
set DB_PASSWORD=clave-exclusiva-de-base
set TLS_KEYSTORE_PASSWORD=frase-del-almacen
scripts\start-secure-tls.bat
```

Verificar `https://127.0.0.1:8443/login`, cookie `Secure`, versión del certificado y que el puerto
HTTP 8080 no esté escuchando. Guardar la captura y el inventario como `EVI-JOHAN-005`.

## 8. ACT-06: emulador de aplicación web

1. Confirmar que cada pantalla muestre que es una simulación académica.
2. Probar a 1366x768 y en una ventana móvil del navegador.
3. Validar login, logout, alta de pago, búsqueda, detalle y acceso de auditor.
4. Confirmar que el navegador no contacte dominios externos desde la pestaña Network.
5. Confirmar que no se almacenen contraseñas, tarjetas o tokens en Local Storage.
6. Capturar pantalla de login, panel, detalle y banner de modo vulnerable.
7. Guardar resultados como `EVI-JOHAN-006_pruebas-emulador.pdf`.

## 9. Casos de seguridad que Johan debe ejecutar

| ID | Prueba | Resultado en seguro | Resultado en lab |
|---|---|---|---|
| J-T01 | Usuario anónimo abre `/` | Redirección a login | Igual |
| J-T02 | Analista abre `/audit` | 403 | 403 |
| J-T03 | Analista abre transacción 2001 | No revela datos | IDOR demostrado |
| J-T04 | POST sin token CSRF | Rechazado | Aceptado deliberadamente |
| J-T05 | Monto 0, negativo o >5000 | Rechazado | Rechazado |
| J-T06 | Texto especial en búsqueda | Sin error SQL | Sin error SQL |
| J-T07 | Revisión de cabeceras | CSP y frame denial | CSP ausente deliberadamente |
| J-T08 | Inicio con TLS | HTTPS 8443 | No usar TLS lab fuera de red aislada |
| J-T09 | Restauración de respaldo | Datos recuperados | No aplica |

Cada resultado incluye fecha, modo, usuario, pasos, esperado, obtenido, captura y conclusión. No
ejecutar fuerza bruta, persistencia, escaneo externo ni pruebas contra sistemas reales.

## 10. Riesgos que Johan reporta a Camila

| Riesgo | Activo | Tratamiento propuesto |
|---|---|---|
| Acceso a movimiento ajeno por IDOR | ACT-02 | Validar propietario en modo seguro y prueba negativa |
| Solicitud forjada por CSRF | ACT-02/06 | Token CSRF y SameSite |
| Exposición de base o respaldo | ACT-01 | Datos sintéticos, ACL, cifrado del medio, hash y retención |
| Fuga de llave privada | ACT-05 | Exclusión Git, ACL, canal separado, rotación y destrucción |
| Dependencias obsoletas por Java 8/WS2008 | ACT-02/04 | Aislamiento, revisión y plan de migración |
| Activación accidental del modo lab | ACT-02 | Seguro por defecto, banner y checklist de red |
| Pérdida de datos | ACT-01 | Respaldo verificado y restauración ensayada |

Johan describe probabilidad, impacto y controles; Camila mantiene y aprueba la matriz corporativa.

## 11. Apoyo a hardening y capacitación

Como consultado, Johan entrega a Oscar los requisitos de aplicación: puertos 8080 o 8443, cuenta
sin privilegios, rutas que requieren escritura, memoria JVM y necesidad de impedir salida a Internet.
No modifica firewall, SO o hipervisor sin coordinación porque esos activos pertenecen a Oscar.

Para capacitación, Johan explica al equipo:

- diferencia entre modos seguro y vulnerable;
- prohibición de datos reales;
- manejo del JAR, base, respaldos y llaves;
- forma correcta de reportar una vulnerabilidad;
- procedimiento de detención y restauración.

Guardar lista de asistentes, fecha, temas y firmas como `EVI-JOHAN-007_capacitacion.pdf`.

## 12. Entrega final de Johan

Johan entrega a Camila:

- inventario actualizado de ACT-01, ACT-02, ACT-05 y ACT-06;
- acta de aceptación del rol;
- hash y versión del JAR desplegado;
- reporte de pruebas y revisión de código;
- evidencia de respaldo y restauración;
- inventario del certificado, vigencia y prueba HTTPS, nunca la llave privada;
- resultados de los nueve casos de seguridad;
- riesgos y no conformidades encontrados;
- constancia de capacitación;
- declaración de que no se utilizaron datos ni servicios reales.

### Checklist de cierre

- [ ] Camila aprobó el cambio Linux -> Windows Server 2008.
- [ ] Los cuatro activos tienen propietario, ubicación, clasificación y controles.
- [ ] `mvn clean test` terminó sin fallos.
- [ ] El hash del JAR coincide entre origen y VM.
- [ ] El modo seguro es el predeterminado.
- [ ] El respaldo fue restaurado correctamente.
- [ ] La llave privada no aparece en Git ni en evidencias.
- [ ] TLS funciona en 8443 y la cookie es Secure.
- [ ] Todos los casos tienen evidencia y conclusión.
- [ ] Camila recibió el paquete de evidencias.
- [ ] Al terminar se revocaron credenciales y eliminaron llaves/datos según el acta.
