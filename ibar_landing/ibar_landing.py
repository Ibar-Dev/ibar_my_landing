# ibar_landing.py
# Landing page personal — Ibar Vivas | Nano Banana Consultoría
# Construida íntegramente con Reflex (Python full-stack)

import reflex as rx


# ─── Configuración global ─────────────────────────────────────────────

COLORS = dict(
    bg="#0a0a0a",
    bg_card="#141414",
    text="#f5f5f5",
    text_muted="#a0a0a0",
    accent="#f59e0b",
    accent_hover="#d97706",
    border="#1f1f1f",
)

EMAIL = "ibarvivas@es.python.org"
GITHUB = "https://github.com/Ibar-Dev"
LINKEDIN = "https://www.linkedin.com/in/ibarvivas/"  

SERVICES = [
    dict(
        icon="workflow",
        title="Automatización de procesos",
        desc=(
            "Transformo tareas repetitivas en flujos autónomos. "
            "Menos errores, menos costes, más tiempo para lo que importa."
        ),
    ),
    dict(
        icon="brain",
        title="Agentes de IA a medida",
        desc=(
            "Diseño sistemas inteligentes que extraen valor de tus datos, "
            "predicen escenarios y optimizan decisiones."
        ),
    ),
    dict(
        icon="code",
        title="Desarrollo de software",
        desc=(
            "Aplicaciones robustas del concepto al despliegue. "
            "Backend sólido, APIs limpias, rendimiento predecible."
        ),
    ),
    dict(
        icon="server",
        title="Arquitectura e infraestructura",
        desc=(
            "Infraestructura que escala contigo: contenedores, "
            "orquestación, CI/CD y alta disponibilidad."
        ),
    ),
]

SKILLS = [
    "Python", "Reflex", "FastAPI", "Docker", "Kestra",
    "Polars", "Machine Learning", "Power BI",
]


# ─── Componentes reutilizables ────────────────────────────────────────

def social_icon(icon_name: str, url: str) -> rx.Component:
    """Icono social con enlace externo y efecto hover."""
    return rx.link(
        rx.icon(
            icon_name,
            size=20,
            color=COLORS["text_muted"],
            _hover={"color": COLORS["accent"]},
            transition="color 0.2s ease",
        ),
        href=url,
        is_external=True,
    )


def skill_badge(name: str) -> rx.Component:
    """Badge de tecnología con borde sutil."""
    return rx.box(
        rx.text(
            name,
            color=COLORS["text"],
            font_size="0.85em",
            font_weight="500",
        ),
        background=COLORS["bg_card"],
        border=f"1px solid {COLORS['border']}",
        border_radius="999px",
        padding_x="1em",
        padding_y="0.4em",
    )


def service_card(icon: str, title: str, desc: str) -> rx.Component:
    """Card de servicio con icono, título y descripción."""
    return rx.box(
        rx.vstack(
            rx.icon(icon, size=28, color=COLORS["accent"]),
            rx.heading(
                title,
                size="4",
                color=COLORS["text"],
                font_weight="600",
            ),
            rx.text(
                desc,
                color=COLORS["text_muted"],
                font_size="0.95em",
                line_height="1.6",
            ),
            spacing="3",
            align="start",
        ),
        background=COLORS["bg_card"],
        border=f"1px solid {COLORS['border']}",
        border_radius="12px",
        padding="1.5em",
        _hover={
            "border_color": COLORS["accent"],
            "transform": "translateY(-2px)",
        },
        transition="all 0.2s ease",
    )


# ─── Secciones ────────────────────────────────────────────────────────

def navbar() -> rx.Component:
    """Barra de navegación fija con blur de fondo."""
    return rx.box(
        rx.hstack(
            rx.heading(
                "Ibar Vivas",
                size="4",
                color=COLORS["text"],
                font_weight="700",
            ),
            rx.spacer(),
            rx.hstack(
                social_icon("github", GITHUB),
                social_icon("linkedin", LINKEDIN),
                rx.link(
                    rx.button(
                        "Contacto",
                        size="2",
                        variant="outline",
                        color=COLORS["accent"],
                        border_color=COLORS["accent"],
                        _hover={
                            "background": COLORS["accent"],
                            "color": COLORS["bg"],
                        },
                        cursor="pointer",
                    ),
                    href=f"mailto:{EMAIL}",
                ),
                spacing="4",
                align="center",
            ),
            width="100%",
            max_width="1200px",
            margin_x="auto",
            padding_x="2em",
            align="center",
        ),
        position="fixed",
        top="0",
        left="0",
        right="0",
        z_index="50",
        padding_y="1em",
        background="rgba(10, 10, 10, 0.85)",
        backdrop_filter="blur(10px)",
        border_bottom=f"1px solid {COLORS['border']}",
    )


def hero() -> rx.Component:
    """Sección principal: tagline + presentación + CTA."""
    return rx.box(
        rx.vstack(
            # Etiqueta superior
            rx.text(
                "Software Engineer · Automatización · IA Aplicada · Backend",
                color=COLORS["accent"],
                font_size="0.9em",
                font_weight="500",
                letter_spacing="0.05em",
                text_transform="uppercase",
            ),
            # Titular principal
            rx.heading(
                "Transformo problemas operativos en sistemas que funcionan solos.",
                size="8",
                color=COLORS["text"],
                font_weight="800",
                line_height="1.1",
                max_width="700px",
            ),
            # Párrafo de presentación
            rx.text(
                "Mi enfoque no está en las herramientas sino en el impacto: "
                "escucho, analizo la raíz del problema y diseño soluciones "
                "que encajan con los objetivos de tu negocio.",
                color=COLORS["text_muted"],
                font_size="1.15em",
                line_height="1.7",
                max_width="600px",
            ),
            # Botón CTA
            rx.link(
                rx.button(
                    rx.icon("mail", size=18),
                    "Hablemos",
                    size="3",
                    background=COLORS["accent"],
                    color=COLORS["bg"],
                    font_weight="600",
                    _hover={"background": COLORS["accent_hover"]},
                    cursor="pointer",
                ),
                href=f"mailto:{EMAIL}",
            ),
            spacing="6",
            align="start",
            max_width="1200px",
            margin_x="auto",
            padding_x="2em",
        ),
        padding_top="10em",
        padding_bottom="6em",
        background=COLORS["bg"],
    )


def services_section() -> rx.Component:
    """Grid de servicios con 4 cards responsivas."""
    return rx.box(
        rx.vstack(
            rx.text(
                "Servicios",
                color=COLORS["accent"],
                font_size="0.85em",
                font_weight="600",
                letter_spacing="0.1em",
                text_transform="uppercase",
            ),
            rx.heading(
                "Lo que puedo hacer por tu equipo",
                size="6",
                color=COLORS["text"],
                font_weight="700",
            ),
            rx.grid(
                *[
                    service_card(s["icon"], s["title"], s["desc"])
                    for s in SERVICES
                ],
                columns=rx.breakpoints(
                    initial="1",
                    sm="2",
                    lg="4",
                ),
                spacing="4",
                width="100%",
            ),
            spacing="6",
            align="start",
            max_width="1200px",
            margin_x="auto",
            padding_x="2em",
        ),
        padding_y="5em",
        background=COLORS["bg"],
    )


def philosophy_section() -> rx.Component:
    """Filosofía de trabajo + badges de tecnologías."""
    return rx.box(
        rx.vstack(
            rx.text(
                "Filosofía",
                color=COLORS["accent"],
                font_size="0.85em",
                font_weight="600",
                letter_spacing="0.1em",
                text_transform="uppercase",
            ),
            rx.heading(
                "Cómo trabajo",
                size="6",
                color=COLORS["text"],
                font_weight="700",
            ),
            rx.text(
                "Creo en la comunicación transparente y la colaboración "
                "interdisciplinaria. Soy un traductor entre la complejidad "
                "del código y las necesidades reales del negocio. "
                "Mi compromiso: entregar trabajo arquitectónicamente "
                "elegante que marque una diferencia real y medible.",
                color=COLORS["text_muted"],
                font_size="1.1em",
                line_height="1.7",
                max_width="700px",
            ),
            # Stack de tecnologías
            rx.box(
                rx.flex(
                    *[skill_badge(s) for s in SKILLS],
                    wrap="wrap",
                    spacing="2",
                ),
                padding_top="1em",
            ),
            spacing="5",
            align="start",
            max_width="1200px",
            margin_x="auto",
            padding_x="2em",
        ),
        padding_y="5em",
        background=COLORS["bg_card"],
    )


def cta_final() -> rx.Component:
    """Sección de cierre con CTA repetido."""
    return rx.box(
        rx.vstack(
            rx.heading(
                "¿Tienes un problema que necesita solución?",
                size="7",
                color=COLORS["text"],
                font_weight="700",
                text_align="center",
            ),
            rx.text(
                "Cuéntame tu caso y buscaremos la mejor estrategia juntos.",
                color=COLORS["text_muted"],
                font_size="1.1em",
                text_align="center",
            ),
            rx.link(
                rx.button(
                    rx.icon("mail", size=18),
                    EMAIL,
                    size="3",
                    background=COLORS["accent"],
                    color=COLORS["bg"],
                    font_weight="600",
                    _hover={"background": COLORS["accent_hover"]},
                    cursor="pointer",
                ),
                href=f"mailto:{EMAIL}",
            ),
            spacing="5",
            align="center",
            max_width="1200px",
            margin_x="auto",
            padding_x="2em",
        ),
        padding_y="5em",
        background=COLORS["bg"],
    )


def footer() -> rx.Component:
    """Footer: copyright + nota de Reflex como dato atractivo."""
    return rx.box(
        rx.flex(
            rx.text(
                "© 2026 Ibar Vivas — Automatiza tu vida, simplifícala, mejórala.",
                color=COLORS["text_muted"],
                font_size="0.85em",
            ),
            rx.spacer(),
            rx.hstack(
                rx.icon("banana", size=14, color=COLORS["accent"]),
                rx.text(
                    "Hecha con Python y Reflex — cero JavaScript, 100% backend.",
                    color=COLORS["text_muted"],
                    font_size="0.8em",
                    font_style="italic",
                ),
                spacing="2",
                align="center",
            ),
            width="100%",
            max_width="1200px",
            margin_x="auto",
            padding_x="2em",
            align="center",
            direction=rx.breakpoints(initial="column", md="row"),
            gap="2",
        ),
        padding_y="2em",
        border_top=f"1px solid {COLORS['border']}",
        background=COLORS["bg"],
    )


# ─── Página principal ─────────────────────────────────────────────────

@rx.page(route="/", title="Ibar Vivas | Software Engineer")
def index() -> rx.Component:
    """Punto de entrada — ensambla todas las secciones."""
    return rx.box(
        navbar(),
        hero(),
        services_section(),
        philosophy_section(),
        cta_final(),
        footer(),
        background=COLORS["bg"],
        min_height="100vh",
    )


# ─── Aplicación ───────────────────────────────────────────────────────

app = rx.App(
    style={
        "body": {
            "background": COLORS["bg"],
            "color": COLORS["text"],
            "font_family": "'Inter', -apple-system, BlinkMacSystemFont, sans-serif",
        },
        "::selection": {
            "background": COLORS["accent"],
            "color": COLORS["bg"],
        },
    },
)