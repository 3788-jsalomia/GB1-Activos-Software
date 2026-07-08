from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    Preformatted,
)


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf" / "Fase3_Implementacion_Controles_SGSI.pdf"


def styles():
    base = getSampleStyleSheet()
    base.add(
        ParagraphStyle(
            name="CoverTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=26,
            textColor=colors.HexColor("#0B2545"),
            alignment=TA_CENTER,
            spaceAfter=16,
        )
    )
    base.add(
        ParagraphStyle(
            name="CoverSub",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            textColor=colors.HexColor("#444444"),
            alignment=TA_CENTER,
            spaceAfter=8,
        )
    )
    base.add(
        ParagraphStyle(
            name="H1x",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            textColor=colors.HexColor("#1F4E79"),
            spaceBefore=12,
            spaceAfter=8,
        )
    )
    base.add(
        ParagraphStyle(
            name="H2x",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=colors.HexColor("#1F4E79"),
            spaceBefore=10,
            spaceAfter=6,
        )
    )
    base.add(
        ParagraphStyle(
            name="Bodyx",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            alignment=TA_LEFT,
            spaceAfter=6,
        )
    )
    base.add(
        ParagraphStyle(
            name="Smallx",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8,
            leading=10,
            textColor=colors.HexColor("#555555"),
            spaceAfter=4,
        )
    )
    base.add(
        ParagraphStyle(
            name="CodexCode",
            parent=base["Code"],
            fontName="Courier",
            fontSize=7.5,
            leading=9.5,
            leftIndent=4,
            rightIndent=4,
            spaceBefore=4,
            spaceAfter=8,
        )
    )
    return base


def P(text, style):
    return Paragraph(text, style)


def bullet(text, style):
    return Paragraph(f"- {text}", style)


def table(data, widths=None, header=True):
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#AAB7C4")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
    ]
    if header:
        commands.extend(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ]
        )
    t.setStyle(TableStyle(commands))
    return t


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(0.72 * inch, 0.42 * inch, "Fase 3 SGSI - Implementación de controles de seguridad")
    canvas.drawRightString(7.78 * inch, 0.42 * inch, f"Página {doc.page}")
    canvas.restoreState()


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    st = styles()
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=letter,
        rightMargin=0.62 * inch,
        leftMargin=0.62 * inch,
        topMargin=0.62 * inch,
        bottomMargin=0.7 * inch,
        title="Fase 3 - Implementación de controles SGSI",
        author="GB1 - Johan Alomia",
    )
    story = []

    story.append(P("Implementación de Controles de Seguridad", st["CoverTitle"]))
    story.append(P("Caso de estudio Fase 3 - FinTech / PayPhone Lab", st["CoverSub"]))
    story.append(P("Asignatura: Gestión de la Seguridad de la Información", st["CoverSub"]))
    story.append(P("Estándares: ISO/IEC 27002:2022, GDPR y lineamientos base PCI-DSS", st["CoverSub"]))
    story.append(Spacer(1, 0.25 * inch))
    story.append(
        table(
            [
                ["Elemento", "Detalle"],
                ["Proyecto", "PayPhone Lab - simulación académica de pagos"],
                ["Repositorio", "https://github.com/3788-jsalomia/GB1-Activos-Software"],
                ["Responsable", "Johan Alomia - Custodio de activos de software/datos"],
                ["Fecha", "2026-07-08"],
            ],
            [1.5 * inch, 5.5 * inch],
        )
    )
    story.append(Spacer(1, 0.35 * inch))
    story.append(
        P(
            "Este documento consolida los controles implementados para los cuatro retos de la Fase 3. "
            "Las evidencias fueron versionadas en el repositorio educativo y se orientan a un entorno de laboratorio autorizado.",
            st["Bodyx"],
        )
    )
    story.append(PageBreak())

    story.append(P("1. Resumen de implementación", st["H1x"]))
    summary = [
        ["Reto", "Control ISO 27002:2022", "Implementación en el repositorio"],
        ["1", "5.15, 5.18, 6.6", "SECURITY_POLICY.md con RBAC, offboarding < 5 minutos y pautas de pantalla limpia."],
        ["2", "5.15, 8.5", "MFA obligatorio documentado, CODEOWNERS, CI/CD y reglas de protección de rama propuestas."],
        ["3", "8.8", "Dependabot, workflow SCA y evidencia Maven de árbol de dependencias."],
        ["4", "8.13", "Arquitectura 3-2-1 y scripts PowerShell/Bash con cifrado AES-256."],
    ]
    story.append(table(summary, [0.55 * inch, 1.45 * inch, 5.0 * inch]))

    story.append(P("2. Reto 1 - Gobierno de accesos, offboarding y privilegios", st["H1x"]))
    story.append(P("2.1 Matriz RBAC", st["H2x"]))
    rbac = [
        ["Recurso / Rol", "Desarrollador Junior", "Ingeniero Cloud / DevOps", "Auditor de Seguridad"],
        ["Repositorio - ramas feature", "R/W", "R/W/X", "R"],
        ["Repositorio - rama main", "N directo, PR obligatorio", "N directo, PR obligatorio", "R"],
        ["Pipeline CI", "R", "R/W/X", "R"],
        ["Pipeline CD", "N", "R/W/X", "R"],
        ["Base de datos producción", "N", "X administrado, sin lectura masiva", "N"],
        ["Logs operativos", "N", "R", "R"],
        ["Logs de auditoría", "N", "R limitado", "R"],
        ["Secretos y llaves", "N", "R/W/X custodiado", "N"],
        ["Backups cifrados", "N", "R/W/X", "R evidencia"],
    ]
    story.append(table(rbac, [1.8 * inch, 1.55 * inch, 2.0 * inch, 1.65 * inch]))
    story.append(P("Leyenda: R = lectura, W = escritura, X = ejecución/operación, N = ningún acceso.", st["Smallx"]))

    story.append(P("2.2 Cláusula de revocación inmediata", st["H2x"]))
    for item in [
        "Suspensión de la cuenta en el Identity Provider en menos de 5 minutos.",
        "Cierre de sesiones activas en GitHub, cloud, VPN, correo y CI/CD.",
        "Remoción de permisos en repositorios, equipos, CODEOWNERS y grupos.",
        "Rotación de tokens, llaves SSH, claves API y secretos expuestos al usuario saliente.",
        "Registro de evidencia con fecha, hora, responsable y validación final.",
    ]:
        story.append(bullet(item, st["Bodyx"]))

    story.append(P("2.3 Escritorio y pantalla limpia", st["H2x"]))
    for item in [
        "Bloqueo automático por inactividad a los 2 minutos.",
        "Prohibición de libretas físicas o notas adhesivas para credenciales.",
        "Uso obligatorio de gestor de contraseñas aprobado.",
        "No compartir pantalla con secretos, tokens, backups o datos sensibles visibles.",
        "Separación estricta entre datos sintéticos de laboratorio y datos reales.",
    ]:
        story.append(bullet(item, st["Bodyx"]))

    story.append(P("3. Reto 2 - Hardening del repositorio y MFA", st["H1x"]))
    story.append(P("MFA obligatorio", st["H2x"]))
    story.append(
        P(
            "La política exige MFA para todo usuario con acceso al repositorio, pipelines, secretos o despliegue. "
            "Se permiten TOTP, passkeys y llaves FIDO2/WebAuthn. SMS queda prohibido como segundo factor.",
            st["Bodyx"],
        )
    )
    story.append(P("Branch protection", st["H2x"]))
    branch = [
        ["Control", "Estado / evidencia"],
        ["Force push bloqueado", "Debe activarse en Settings > Branches para main."],
        ["PR obligatorio", "Debe exigirse antes de merge a main."],
        ["1 revisor alterno", "CODEOWNERS define propietario de revisión."],
        ["Pipeline exitoso", "CI y SCA deben pasar antes de integrar."],
        ["Cambios sensibles", "src/main, scripts, workflows y SECURITY_POLICY.md tienen CODEOWNERS."],
    ]
    story.append(table(branch, [2.25 * inch, 4.75 * inch]))

    story.append(P("4. Reto 3 - DevSecOps y gestión de vulnerabilidades", st["H1x"]))
    story.append(
        P(
            "Se implementó análisis de composición de software mediante Dependabot y Dependency Review. "
            "El workflow SCA falla Pull Requests con vulnerabilidades de severidad alta o crítica.",
            st["Bodyx"],
        )
    )
    sca = [
        ["Artefacto", "Propósito"],
        [".github/dependabot.yml", "Actualizaciones automáticas de dependencias Maven y GitHub Actions."],
        [".github/workflows/sca.yml", "Dependency Review y evidencia Maven dependency:tree."],
        ["docs/SCA_EVIDENCIA_DEPENDENCIAS.md", "Registro académico del árbol de dependencias y criterio de aceptación."],
    ]
    story.append(table(sca, [2.25 * inch, 4.75 * inch]))
    story.append(P("Extracto de evidencia Maven:", st["H2x"]))
    story.append(
        Preformatted(
            "BUILD SUCCESS\n"
            "edu.lab:payphone-lab:jar:1.0.0\n"
            "+- org.springframework.boot:spring-boot-starter-web:jar:2.7.18\n"
            "+- org.springframework.boot:spring-boot-starter-security:jar:2.7.18\n"
            "+- org.springframework.boot:spring-boot-starter-jdbc:jar:2.7.18\n"
            "+- com.h2database:h2:jar:2.1.214\n"
            "\\- org.springframework.security:spring-security-test:jar:5.7.11",
            st["CodexCode"],
        )
    )

    story.append(P("5. Reto 4 - Resiliencia y respaldos cifrados", st["H1x"]))
    backup = [
        ["Elemento 3-2-1", "Diseño propuesto"],
        ["3 copias", "Base activa, backup local cifrado y backup remoto cifrado."],
        ["2 medios", "Disco local controlado y almacenamiento remoto/bucket."],
        ["1 copia aislada", "Región o ubicación offsite separada del entorno principal."],
        ["Cifrado", "AES-256-CBC con PBKDF2, 200000 iteraciones y passphrase externa."],
        ["Integridad", "Hash SHA-256 generado junto al respaldo cifrado."],
    ]
    story.append(table(backup, [1.7 * inch, 5.3 * inch]))
    story.append(P("Mapa lógico 3-2-1", st["H2x"]))
    story.append(
        Preformatted(
            "Base activa H2\n"
            "  |--> Copia local cifrada AES-256: C:\\PayPhoneLab\\backups\n"
            "  |--> Repositorio interno de respaldos\n"
            "  \\--> Bucket remoto cifrado --> Región aislada / offsite",
            st["CodexCode"],
        )
    )
    story.append(P("Scripts implementados", st["H2x"]))
    story.append(bullet("scripts/backup-encrypted.ps1 - respaldo cifrado para Windows Server.", st["Bodyx"]))
    story.append(bullet("scripts/backup-encrypted.sh - respaldo cifrado para entornos Linux.", st["Bodyx"]))
    story.append(
        Preformatted(
            "$env:BACKUP_PASSPHRASE=\"cambiar-en-gestor-de-secretos\"\n"
            "powershell -ExecutionPolicy Bypass -File scripts\\backup-encrypted.ps1\n\n"
            "export BACKUP_PASSPHRASE=\"cambiar-en-gestor-de-secretos\"\n"
            "bash scripts/backup-encrypted.sh",
            st["CodexCode"],
        )
    )

    story.append(PageBreak())
    story.append(P("6. Evidencias versionadas", st["H1x"]))
    evidence = [
        ["Entregable", "Archivo en repositorio"],
        ["Política corporativa, RBAC, offboarding, MFA, clean desk", "SECURITY_POLICY.md"],
        ["Control de revisión de cambios sensibles", ".github/CODEOWNERS"],
        ["Dependabot Maven y GitHub Actions", ".github/dependabot.yml"],
        ["CI", ".github/workflows/ci.yml"],
        ["CD", ".github/workflows/cd.yml"],
        ["SCA", ".github/workflows/sca.yml"],
        ["Backup cifrado Windows", "scripts/backup-encrypted.ps1"],
        ["Backup cifrado Linux", "scripts/backup-encrypted.sh"],
        ["Documento técnico F3", "docs/FASE3_IMPLEMENTACION_CONTROLES.md"],
        ["Evidencia SCA", "docs/SCA_EVIDENCIA_DEPENDENCIAS.md"],
    ]
    story.append(table(evidence, [3.0 * inch, 4.0 * inch]))
    story.append(P("7. Conclusión", st["H1x"]))
    story.append(
        P(
            "La implementación cubre los cuatro retos de la Fase 3 con controles versionados, verificables y alineados "
            "con ISO/IEC 27002:2022. El repositorio evidencia gobierno de accesos, autenticación fuerte, hardening de ramas, "
            "SCA/Dependabot y una estrategia de respaldos 3-2-1 con cifrado AES-256.",
            st["Bodyx"],
        )
    )

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
