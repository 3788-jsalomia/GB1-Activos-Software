# Despliegue controlado en Windows Server 2008

> Windows Server 2008/2008 R2 dejó de recibir soporte general. Se acepta exclusivamente como
> activo vulnerable del laboratorio. Nunca debe exponerse directamente a Internet.

## Preparación

1. Cree la VM con red **host-only/interna**, 2 CPU, 4 GB RAM y 30 GB de disco.
2. Instale desde medios autorizados, aplique las actualizaciones disponibles y cree un snapshot limpio.
3. Instale un JRE/JDK 8 compatible con la edición concreta del sistema (x64 o x86).
4. Cree `C:\PayPhoneLab` y copie `payphone-lab.jar` y la carpeta `scripts`.
5. Cree una cuenta local sin privilegios, por ejemplo `svc_payphonelab`, con permiso solo sobre esa carpeta.
6. Configure el firewall para aceptar TCP/8080 únicamente desde la IP host-only del evaluador.

## Ejecución

En PowerShell/cmd dentro de `C:\PayPhoneLab`:

```bat
set DB_PASSWORD=una-clave-local-larga
set LAB_MODE=false
java -Xms256m -Xmx768m -jar payphone-lab.jar
```

Para el ejercicio vulnerable, tome un snapshot, desconecte cualquier interfaz externa, establezca
`LAB_MODE=true` y reinicie. Restaure el snapshot al terminar.

## Verificaciones

- `netstat -ano` muestra únicamente el listener esperado.
- El firewall bloquea un origen distinto del equipo evaluador.
- No existen carpetas compartidas ni portapapeles bidireccional durante el ejercicio.
- La VM no tiene rutas hacia Internet o la LAN corporativa.
- `data`, logs y capturas se borran o archivan según el acta de cierre.

En un escenario real se debe migrar a un sistema soportado, usar TLS con un proxy actualizado,
un gestor de secretos, base de datos administrada, monitoreo centralizado y MFA.
