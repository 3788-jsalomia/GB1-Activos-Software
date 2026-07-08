# Evidencia SCA - Gestión de vulnerabilidades técnicas

Fecha de generación: 2026-07-08.

## Herramientas implementadas

- GitHub Dependabot para Maven y GitHub Actions: `.github/dependabot.yml`.
- GitHub Dependency Review en Pull Requests: `.github/workflows/sca.yml`.
- CI Maven para validar compilación y pruebas: `.github/workflows/ci.yml`.

## Comando local ejecutado

```powershell
mvn -B -ntp dependency:tree -DoutputFile=target/dependency-tree.txt
```

Resultado:

```text
BUILD SUCCESS
Wrote dependency tree to: target/dependency-tree.txt
```

## Extracto del árbol de dependencias

```text
edu.lab:payphone-lab:jar:1.0.0
+- org.springframework.boot:spring-boot-starter-web:jar:2.7.18:compile
+- org.springframework.boot:spring-boot-starter-thymeleaf:jar:2.7.18:compile
+- org.springframework.boot:spring-boot-starter-security:jar:2.7.18:compile
+- org.springframework.boot:spring-boot-starter-jdbc:jar:2.7.18:compile
+- com.h2database:h2:jar:2.1.214:runtime
+- org.springframework.boot:spring-boot-starter-test:jar:2.7.18:test
\- org.springframework.security:spring-security-test:jar:5.7.11:test
```

## Criterio de aceptación

El proyecto no debe integrar cambios con vulnerabilidades críticas o altas conocidas en Pull Requests. El workflow `SCA` usa `dependency-review-action` con `fail-on-severity: high`.

Si GitHub Dependabot detecta una vulnerabilidad crítica o alta:

1. Crear o aceptar Pull Request de actualización.
2. Ejecutar CI y SCA.
3. Validar que pruebas pasan.
4. Documentar cambio en commit.
5. Integrar únicamente con revisión aprobada.

## Estado para entrega académica

La gestión SCA queda implementada mediante configuración versionada del repositorio y evidencia local de árbol de dependencias Maven. El evaluador puede verificar:

- Dependabot activo en `.github/dependabot.yml`.
- Revisión de dependencias en `.github/workflows/sca.yml`.
- CI en `.github/workflows/ci.yml`.
- Artefacto de árbol de dependencias generado por el workflow SCA.
