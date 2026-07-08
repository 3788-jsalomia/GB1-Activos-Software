# P-LAB - simulación académica de pagos

Aplicación independiente para un laboratorio autorizado de seguridad. No es un producto oficial, no se conecta con PayPhone y no procesa dinero ni datos personales reales.

## Inicio rápido

Requisitos: JDK 8 o superior y Maven 3.8+.

```powershell
mvn clean package
java -jar target\payphone-lab.jar
```

Abra `http://127.0.0.1:8080`. En modo seguro las credenciales iniciales son:

- `analista` / `Cambiar-Esta-Clave-2026!`
- `auditor` / `Cambiar-Auditor-2026!` (también accede a `/audit`)

Son credenciales de arranque: deben cambiarse antes de una demostración compartida.

## Modos

El modo seguro es el predeterminado. Activa CSRF, autorización por propietario, CSP, cookies protegidas y mensajes de error restringidos.

El modo vulnerable debe usarse **únicamente en una VM aislada**:

```powershell
$env:LAB_MODE="true"
java -jar target\payphone-lab.jar
```

En ese modo se habilitan deliberadamente:

- credenciales débiles de demostración (`analista/laboratorio`, `auditor/auditor`);
- ausencia de protección CSRF;
- IDOR en el detalle de transacciones (la URL no comprueba el propietario);
- ausencia de Content Security Policy.

La búsqueda usa consultas parametrizadas en ambos modos para no convertir el servidor en una plataforma de ataque fuera del alcance definido.

## Documentación

- [Arquitectura y flujos](docs/ARQUITECTURA.md)
- [Plan de despliegue](docs/DESPLIEGUE-WINDOWS-2008.md)
- [SGSI y alcance](docs/SGSI.md)
- [Matriz de riesgos](docs/MATRIZ-RIESGOS.md)
- [Plan de pruebas](docs/PLAN-PRUEBAS.md)
- [Respuesta a incidentes](docs/RESPUESTA-INCIDENTES.md)
- [Fase 3 - Implementación de controles](docs/FASE3_IMPLEMENTACION_CONTROLES.md)
- [Evidencia SCA de dependencias](docs/SCA_EVIDENCIA_DEPENDENCIAS.md)

## CI/CD

El repositorio incluye GitHub Actions:

- **CI** ([ci.yml](.github/workflows/ci.yml)): se ejecuta en `push`, `pull_request` y manualmente. Valida Maven, ejecuta pruebas y genera `target/payphone-lab.jar`.
- **CD** ([cd.yml](.github/workflows/cd.yml)): se ejecuta en `push` a `main`, tags `v*` y manualmente. Compila el proyecto y crea `payphone-lab-deploy.zip` con el JAR, scripts y documentación.

Para publicar una versión como Release:

```powershell
git tag v1.0.0
git push origin v1.0.0
```

El despliegue real en Windows Server 2008 se realiza copiando el `.zip` generado por CD a la VM del laboratorio y siguiendo `docs/DESPLIEGUE-WINDOWS-2008.md`.

## Límites del laboratorio

La VM no debe usar modo puente ni publicar puertos a Internet. Use datos sintéticos, snapshots, una red host-only y autorización escrita. El sistema operativo objetivo está fuera de soporte; esa condición forma parte del riesgo que se documenta, no de una recomendación productiva.
