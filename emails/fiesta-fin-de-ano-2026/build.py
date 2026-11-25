"""Genera los 5 correos de la Fiesta de Fin de Año Bonum 2026 con el sistema de diseño de Bonum.

Uso: python3 build.py  -> escribe los .html y manifest.json en esta carpeta.
"""
import json
import os
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))

# --- Tokens del sistema de diseño Bonum Coaching -----------------------------
BLUE_500 = "#299eff"    # protagonista: filetes, barra inferior
BLUE_100 = "#e4eff8"    # fondo de piezas / tarjetas
NAVY_700 = "#22305d"    # titulares de marca
ORANGE_600 = "#f94015"  # acento: botón de acción
INK_700 = "#3a3a3b"     # texto
SURFACE = "#fdfbfb"     # fondo de la pieza
FONT = "'Work Sans', 'Helvetica Neue', Arial, sans-serif"  # respaldo de Canva Sans

LOGO = "https://mcusercontent.com/ad5f5afa7046a9d156f583075/images/54891c33-8d7b-8865-ee0c-443833f8b8bb.png"
SAVE_THE_DATE = "https://mcusercontent.com/ad5f5afa7046a9d156f583075/images/ed2c6774-988c-2708-5892-4ee1460c8a52.png"
ARTE = "https://mcusercontent.com/ad5f5afa7046a9d156f583075/images/ebffc552-a29f-a376-3713-b65bb84c6661.png"
ARTE_ALT = "Fiesta Fin de Año Bonum, miércoles 9 de diciembre de 2026, 4:00 p.m. hora Miami"
BARAJA = "https://mcusercontent.com/ad5f5afa7046a9d156f583075/images/3147d381-ad27-9c2a-ef91-c76867e58953.png"

# --- Evento ------------------------------------------------------------------
MEET = "https://meet.google.com/yoj-qynu-bix"
MEET_SHORT = "meet.google.com/yoj-qynu-bix"
TEL = "+34 935 24 96 39"
TEL_HREF = "tel:+34935249639,,799742080%23"
PIN = "799 742 080#"
TEL_MORE = "https://tel.meet/yoj-qynu-bix?pin=3742895204900"
GCAL = (
    "https://calendar.google.com/calendar/render?action=TEMPLATE"
    "&text=" + quote("Fiesta de Fin de Año Bonum")
    + "&dates=20261209T210000Z/20261209T220000Z"
    + "&details=" + quote("Google Meet: " + MEET + "\nTeléfono: " + TEL + " · PIN " + PIN)
    + "&location=" + quote(MEET)
)
HORARIOS = [
    ("Miami · Colombia", "4:00 p.m."),
    ("México", "3:00 p.m."),
    ("Venezuela", "5:00 p.m."),
    ("Buenos Aires", "6:00 p.m."),
    ("España", "10:00 p.m."),
]


# --- Bloques -----------------------------------------------------------------
def p(text, extra=""):
    return (f'<tr><td class="px" style="padding:10px 48px"><p style="margin:0;font-family:{FONT};'
            f'font-size:16px;font-weight:400;line-height:1.55;color:{INK_700};{extra}">{text}</p></td></tr>')


def kicker(text):
    return (f'<tr><td class="px" style="padding:8px 48px 4px"><p style="margin:0;font-family:{FONT};font-size:13px;'
            f'font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:{INK_700}">{text}</p>'
            f'<table role="presentation" border="0" cellpadding="0" cellspacing="0" style="margin-top:10px"><tr>'
            f'<td style="width:56px;height:2px;background:{BLUE_500};font-size:0;line-height:0">&nbsp;</td></tr></table></td></tr>')


def h1(text):
    return (f'<tr><td class="px" style="padding:12px 48px 8px"><h1 style="margin:0;font-family:{FONT};font-size:28px;'
            f'line-height:1.2;font-weight:700;color:{NAVY_700}">{text}</h1></td></tr>')


def h2(text):
    return (f'<tr><td class="px" style="padding:22px 48px 2px"><h2 style="margin:0;font-family:{FONT};font-size:14px;'
            f'line-height:1.4;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:{INK_700}">{text}</h2></td></tr>')


def image(src, alt):
    return (f'<tr><td class="px" style="padding:16px 48px 8px"><img src="{src}" alt="{alt}" width="544" '
            f'style="width:100%;max-width:544px;height:auto;border-radius:24px"></td></tr>')


def button(label, href, big=False):
    size, pad = ("21px", "18px 44px") if big else ("19px", "15px 34px")
    return (f'<tr><td class="px" style="padding:22px 24px"><table align="center" border="0" cellpadding="0" cellspacing="0" '
            f'role="presentation"><tr><td align="center" style="background:{ORANGE_600};border-radius:9999px">'
            f'<a href="{href}" style="display:block;padding:{pad};font-family:{FONT};font-size:{size};font-weight:700;'
            f'color:#ffffff;text-decoration:none;border-radius:9999px">{label}</a></td></tr></table></td></tr>')


def checklist(items):
    """Lista de cosas que traer: icono en círculo blue-100, título en navy y una línea de explicación."""
    filas = "".join(
        f'<tr><td valign="top" style="padding:0 16px 18px 0;width:48px"><table role="presentation" border="0" cellpadding="0" '
        f'cellspacing="0"><tr><td align="center" valign="middle" style="width:48px;height:48px;background:{BLUE_100};'
        f'border-radius:9999px;font-size:24px;line-height:48px">{icono}</td></tr></table></td>'
        f'<td valign="top" style="padding:2px 0 18px"><p style="margin:0;font-family:{FONT};font-size:17px;font-weight:700;'
        f'line-height:1.35;color:{NAVY_700}">{titulo}</p><p style="margin:4px 0 0;font-family:{FONT};font-size:15px;'
        f'line-height:1.5;color:{INK_700}">{texto}</p></td></tr>'
        for icono, titulo, texto in items)
    return (f'<tr><td class="px" style="padding:14px 48px 0"><table role="presentation" width="100%" border="0" '
            f'cellpadding="0" cellspacing="0">{filas}</table></td></tr>')


def lista(items):
    lis = "".join(f'<li style="margin:0 0 8px">{i}</li>' for i in items)
    return (f'<tr><td class="px" style="padding:10px 48px"><ul style="margin:0;padding-left:22px;font-family:{FONT};'
            f'font-size:16px;line-height:1.55;color:{INK_700}">{lis}</ul></td></tr>')


def ficha(fecha, con_enlace=True):
    """Tarjeta del evento: fecha, horarios por país y, si aplica, cómo conectarse."""
    filas = "".join(
        f'<tr><td style="padding:3px 0;font-family:{FONT};font-size:15px;color:{INK_700}">{pais}</td>'
        f'<td align="right" style="padding:3px 0;font-family:{FONT};font-size:15px;font-weight:700;color:{INK_700}">{hora}</td></tr>'
        for pais, hora in HORARIOS)
    enlace = ""
    if con_enlace:
        enlace = (
            f'<tr><td colspan="2" style="padding:14px 0 0"><table role="presentation" width="100%" border="0" cellpadding="0" '
            f'cellspacing="0"><tr><td style="height:1px;background:{BLUE_500};font-size:0;line-height:0">&nbsp;</td></tr></table></td></tr>'
            f'<tr><td colspan="2" style="padding:12px 0 0;font-family:{FONT};font-size:15px;line-height:1.55;color:{INK_700}">'
            f'<b>Google Meet:</b> <a href="{MEET}" style="color:{NAVY_700};font-weight:700">{MEET_SHORT}</a><br>'
            f'<b>Por teléfono:</b> <a href="{TEL_HREF}" style="color:{INK_700}">{TEL}</a> · PIN {PIN}</td></tr>')
    return (
        f'<tr><td class="px" style="padding:14px 48px"><table role="presentation" width="100%" border="0" cellpadding="0" '
        f'cellspacing="0" style="background:{BLUE_100};border-radius:24px"><tr><td style="padding:22px 26px">'
        f'<p style="margin:0;font-family:{FONT};font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;'
        f'color:{INK_700}">Fiesta de Fin de Año Bonum · Virtual</p>'
        f'<p style="margin:6px 0 12px;font-family:{FONT};font-size:22px;line-height:1.25;font-weight:700;color:{NAVY_700}">{fecha}</p>'
        f'<table role="presentation" width="100%" border="0" cellpadding="0" cellspacing="0">{filas}{enlace}</table>'
        f'</td></tr></table></td></tr>')


def firma(text="Con todo nuestro cariño,"):
    return p(f'{text}<br><b>El equipo de Bonum Coaching</b>', "padding-top:6px")


def page(preheader, rows):
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>*|MC:SUBJECT|*</title>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@400;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;padding:0;background:{BLUE_100}}} table{{border-collapse:collapse}} img{{border:0;display:block}}
@media only screen and (max-width:480px){{.px{{padding-left:20px!important;padding-right:20px!important}}}}
</style></head>
<body style="margin:0;padding:0;background:{BLUE_100}">
<span style="display:none;font-size:0;line-height:0;max-height:0;opacity:0;overflow:hidden;mso-hide:all">{preheader}</span>
<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation" style="background:{BLUE_100}"><tr><td align="center" style="padding:24px 10px">
<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation" style="max-width:640px;background:{SURFACE};border-radius:24px;overflow:hidden">
<tr><td align="right" style="padding:28px 40px 8px"><img src="{LOGO}" alt="Bonum Coaching" width="118" style="width:118px;height:auto"></td></tr>
{chr(10).join(rows)}
<tr><td style="padding:20px 0 0"></td></tr>
<tr><td style="height:12px;background:{BLUE_500};font-size:0;line-height:0">&nbsp;</td></tr>
</table>
<table width="100%" border="0" cellpadding="0" cellspacing="0" role="presentation" style="max-width:640px"><tr>
<td align="center" style="padding:20px 32px 8px;font-family:{FONT};font-size:12px;line-height:1.6;color:{INK_700}">
Copyright (C) 2026 Bonum Coaching. Todos los derechos reservados.<br>
*|IFNOT:ARCHIVE_PAGE|**|LIST:ADDRESSLINE|*<br>*|END:IF|*
¿Quieres cambiar la forma en que recibes estos correos? Puedes <a href="*|UPDATE_PROFILE|*" style="color:{INK_700}">actualizar tus preferencias</a> o <a href="*|UNSUB|*" style="color:{INK_700}">cancelar la suscripción</a>.<br>
<a href="*|ARCHIVE|*" style="color:{INK_700}">Ver en el navegador</a>
</td></tr></table>
</td></tr></table></body></html>
"""


FECHA = "Miércoles 9 de diciembre"
PREPARA = [
    "Conéctate desde un lugar tranquilo y con la cámara encendida.",
    "Ten cerca tu detalle festivo: un accesorio, algo de color.",
    "Prepara una bebida a tu gusto para el brindis. 🥂",
]

EMAILS = [
    {
        "slug": "1-save-the-date",
        "titulo": "Fiesta de Fin de Año 2026 · 1 Save the date",
        "cuando": "Miércoles 11 de noviembre · 10:00 a.m. Miami",
        "envio_utc": "2026-11-11T15:00:00Z",
        "asunto": "📅 Save the date: Fiesta de Fin de Año Bonum",
        "preheader": "Miércoles 9 de diciembre · 4:00 p.m. Miami. Reserva el espacio.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("Guarda la fecha: cerramos el año juntos"),
            image(SAVE_THE_DATE, "Save the date: Fiesta de Fin de Año Bonum, miércoles 9 de diciembre de 2026, 4:00 p.m. hora Miami"),
            p("Hola, *|FNAME|*:"),
            p("El 2026 nos deja crecimiento, aprendizajes y muchas conversaciones que valieron la pena. "
              "Queremos despedirlo como sabemos hacerlo: con gratitud, alegría y conexión."),
            p("Por eso te invitamos a la <b>Fiesta de Fin de Año Bonum</b>, un encuentro virtual para celebrar "
              "lo que construimos este año como comunidad."),
            ficha(FECHA, con_enlace=False),
            button("Agregar a mi calendario", GCAL),
            p("Estamos preparando la celebración y en las próximas semanas te contaremos más. "
              "Por ahora solo te pedimos una cosa: reserva este espacio en tu agenda."),
            firma(),
        ],
    },
    {
        "slug": "1b-save-the-date-correccion",
        "titulo": "Fiesta de Fin de Año 2026 · 1b Save the date (versión correcta)",
        "cuando": "Por definir · reenvío del save the date",
        "envio_utc": "",
        "asunto": "Disculpa el correo anterior: Save the date de nuestra Fiesta de Fin de Año 📅",
        "preheader": "Este es el correo correcto: miércoles 9 de diciembre · 4:00 p.m. Miami.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("Guarda la fecha: cerramos el año juntos"),
            p("<b>Te pedimos disculpas.</b> Hace un rato te llegó un correo nuestro con un texto de prueba "
              "por un error técnico. Este es el correo que queríamos enviarte.",
              f"background:{BLUE_100};border-radius:16px;padding:14px 18px"),
            image(SAVE_THE_DATE, "Save the date: Fiesta de Fin de Año Bonum, miércoles 9 de diciembre de 2026, 4:00 p.m. hora Miami"),
            p("Hola, *|FNAME|*:"),
            p("El 2026 nos deja crecimiento, aprendizajes y muchas conversaciones que valieron la pena. "
              "Queremos despedirlo como sabemos hacerlo: con gratitud, alegría y conexión."),
            p("Por eso te invitamos a la <b>Fiesta de Fin de Año Bonum</b>, un encuentro virtual para celebrar "
              "lo que construimos este año como comunidad."),
            ficha(FECHA, con_enlace=False),
            button("Agregar a mi calendario", GCAL),
            p("Estamos preparando la celebración y en las próximas semanas te contaremos más. "
              "Por ahora solo te pedimos una cosa: reserva este espacio en tu agenda."),
            firma(),
        ],
    },
    {
        "slug": "1c-faltan-2-semanas",
        "titulo": "Fiesta de Fin de Año 2026 · 1c Faltan 2 semanas",
        "cuando": "Miércoles 25 de noviembre · 10:30 a.m. Miami",
        "envio_utc": "",
        "asunto": "⏳ Faltan 2 semanas: lo que necesitas para la Fiesta de Fin de Año",
        "preheader": "Una baraja de póker, tu outfit festivo y, si te apetece, una copita de vino.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("¡Faltan 2 semanas!"),
            image(ARTE, ARTE_ALT),
            p("Hola, *|FNAME|*:"),
            p("En dos semanas nos encontramos para cerrar el año juntos y ya estamos afinando los últimos detalles. "
              "Para que la fiesta salga redonda, te pedimos que tengas listo lo siguiente:"),
            checklist([
                ("🃏", "Una baraja de cartas de póker", "La vamos a necesitar durante la fiesta. Tenla a mano junto a tu computadora."),
                ("✨", "Tu outfit festivo", "Brillos, colores, un accesorio divertido: lo que te haga sentir de fiesta."),
                ("🍷", "Tu copita de vino y algo para picar", "Para quien le apetezca, así brindamos juntos por el año que cerramos."),
            ]),
            image(BARAJA, "Ilustración de cuatro cartas de póker: prepara tu baraja para la Fiesta Fin de Año"),
            ficha(FECHA),
            button("Agregar a mi calendario", GCAL),
            p("Muy pronto te contaremos más sobre lo que estamos preparando. ¡Va a estar muy bueno!"),
            firma(),
        ],
    },
    {
        "slug": "2-dia-antes",
        "titulo": "Fiesta de Fin de Año 2026 · 2 Un día antes",
        "cuando": "Martes 8 de diciembre · 10:00 a.m. Miami",
        "envio_utc": "2026-12-08T15:00:00Z",
        "asunto": "Mañana es nuestra Fiesta de Fin de Año Bonum ✨",
        "preheader": "Miércoles 9 de diciembre · 4:00 p.m. Miami. Aquí tienes el enlace.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("¡Mañana celebramos juntos!"),
            image(ARTE, ARTE_ALT),
            p("Hola, *|FNAME|*:"),
            p("Ya está todo listo para cerrar el año en equipo. Mañana nos encontramos en Google Meet "
              "para compartir, reconocernos y brindar por todo lo que vivimos en 2026."),
            ficha(FECHA),
            button("Agregar a mi calendario", GCAL),
            h2("Para disfrutarla al máximo"),
            lista(PREPARA),
            p("Mañana te escribimos de nuevo con el enlace a mano."),
            firma("¡Nos vemos mañana!"),
        ],
    },
    {
        "slug": "3-mismo-dia",
        "titulo": "Fiesta de Fin de Año 2026 · 3 Mismo día",
        "cuando": "Miércoles 9 de diciembre · 9:00 a.m. Miami",
        "envio_utc": "2026-12-09T14:00:00Z",
        "asunto": "Hoy es la Fiesta de Fin de Año Bonum 🎉",
        "preheader": "Nos vemos hoy a las 4:00 p.m. Miami en Google Meet.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("¡Hoy es el día!"),
            image(ARTE, ARTE_ALT),
            p("Hola, *|FNAME|*:"),
            p("Esta tarde nos reunimos para celebrar el año que compartimos como comunidad Bonum. "
              "Guarda el enlace y deja un espacio libre en tu agenda para estar con nosotros."),
            ficha("Hoy, " + FECHA.lower()),
            button("Guardar el enlace", MEET),
            p("Te mandaremos un recordatorio una hora antes de empezar."),
            firma("¡Nos vemos en unas horas!"),
        ],
    },
    {
        "slug": "4-una-hora-antes",
        "titulo": "Fiesta de Fin de Año 2026 · 4 Una hora antes",
        "cuando": "Miércoles 9 de diciembre · 3:00 p.m. Miami",
        "envio_utc": "2026-12-09T20:00:00Z",
        "asunto": "⏰ En 1 hora comienza nuestra Fiesta de Fin de Año",
        "preheader": "Ten a mano el enlace, tu detalle festivo y tu bebida para el brindis.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("Falta una hora para celebrar"),
            image(ARTE, ARTE_ALT),
            p("Hola, *|FNAME|*:"),
            p("Solo pasamos por aquí para recordarte que en una hora damos inicio a nuestra "
              "<b>Fiesta de Fin de Año Bonum</b>."),
            ficha("Hoy, " + FECHA.lower()),
            button("Entrar a la fiesta", MEET),
            h2("Antes de unirte"),
            lista(PREPARA),
            p(f'¿Problemas con internet? Puedes unirte por teléfono al {TEL} (PIN {PIN}) o '
              f'buscar <a href="{TEL_MORE}" style="color:{NAVY_700};font-weight:700">más números aquí</a>.'),
            firma("Te esperamos 💙"),
        ],
    },
    {
        "slug": "5-en-vivo",
        "titulo": "Fiesta de Fin de Año 2026 · 5 En vivo",
        "cuando": "Miércoles 9 de diciembre · 4:00 p.m. Miami",
        "envio_utc": "2026-12-09T21:00:00Z",
        "asunto": "🎥 Ya estamos en vivo: Fiesta de Fin de Año Bonum",
        "preheader": "Haz clic y únete al brindis del equipo.",
        "rows": [
            kicker("Fiesta de Fin de Año 2026"),
            h1("¡Ya comenzamos!"),
            p("Hola, *|FNAME|*:"),
            p("Estamos en vivo en nuestra <b>Fiesta de Fin de Año Bonum</b> y queremos que estés aquí con nosotros."),
            button("Unirme ahora", MEET, big=True),
            p(f'Google Meet: <a href="{MEET}" style="color:{NAVY_700};font-weight:700">{MEET_SHORT}</a><br>'
              f'Por teléfono: {TEL} · PIN {PIN}', "text-align:center"),
            image(ARTE, ARTE_ALT),
            p("Ten a tu lado tu bebida para el brindis y acompáñanos a cerrar el año. 🥂"),
            firma("Te esperamos dentro 💙"),
        ],
    },
]


def main():
    manifest = []
    for e in EMAILS:
        path = os.path.join(HERE, e["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page(e["preheader"], e["rows"]))
        manifest.append({k: e[k] for k in ("slug", "titulo", "cuando", "envio_utc", "asunto", "preheader")}
                        | {"archivo": e["slug"] + ".html"})
    with open(os.path.join(HERE, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("ok", len(manifest))


if __name__ == "__main__":
    main()
