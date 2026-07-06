# Respuesta a incidentes

1. **Detectar y registrar:** hora, persona, síntoma, IP, modo y alcance conocido.
2. **Contener:** detener la prueba, desconectar la NIC virtual y preservar el estado; no borrar logs.
3. **Clasificar:** crítico si hubo salida a otra red, datos reales, pérdida de control o acceso no autorizado.
4. **Preservar evidencia:** copiar logs/capturas a almacenamiento autorizado, calcular hash SHA-256 y documentar custodia.
5. **Erradicar:** corregir configuración/código o descartar la VM comprometida.
6. **Recuperar:** restaurar snapshot verificado, rotar credenciales y validar aislamiento antes de reconectar.
7. **Cerrar:** causa raíz, impacto, cronología, controles fallidos, acciones y aceptación del responsable.

Si se detecta conexión con sistemas reales, se suspende el laboratorio y se notifica inmediatamente
al docente/patrocinador y al responsable institucional de seguridad. No se continúa investigando
fuera del alcance autorizado.
