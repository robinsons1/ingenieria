"""Generador de Open Graph (1200x630) e iconos raster para Ingeniería & Automatización by Ingversia."""

import os
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
FINAL_W, FINAL_H = 1200, 630
W, H = FINAL_W * SCALE, FINAL_H * SCALE


def s(val):
    return int(round(val * SCALE))


def load_font(candidates, size):
    font_dirs = [
        "C:/Windows/Fonts",
        "/usr/share/fonts/truetype/dejavu",
        "/usr/share/fonts/truetype/liberation",
        "/usr/share/fonts/TTF",
        "/System/Library/Fonts",
    ]
    for name in candidates:
        try:
            return ImageFont.truetype(name, s(size))
        except Exception:
            pass
        for d in font_dirs:
            path = os.path.join(d, name)
            if os.path.exists(path):
                try:
                    return ImageFont.truetype(path, s(size))
                except Exception:
                    pass
    return ImageFont.load_default()


font_badge = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 11)
font_wordmark = load_font(["arialbd.ttf", "segoeuib.ttf", "DejaVuSans-Bold.ttf"], 42)
font_sp_title = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 34)
font_endorse = load_font(["consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf"], 13)
font_sub = load_font(["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"], 18)
font_card_t = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 18)
font_card_k = load_font(["consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf"], 11)
font_card_d = load_font(["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"], 13)
font_mono = load_font(["consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf"], 12)
font_footer = load_font(["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"], 15)
font_footer_s = load_font(["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"], 14)


def draw_ingenieria_logo(draw_ctx, x, y, size, dark=False):
    """Dibuja el símbolo oficial 2x2 sin contenedor: diagonal azul marino (o blanco) y diagonal cian #06B6D4."""
    primary_sq = "#FFFFFF" if dark else "#0F2A5C"
    cyan_sq = "#06B6D4"

    sq = int(round(size * (40 / 88)))
    gap = size - 2 * sq
    r_piece = max(s(3), int(round(size * (8 / 88))))

    draw_ctx.rounded_rectangle((x, y, x + sq, y + sq), radius=r_piece, fill=primary_sq)
    draw_ctx.rounded_rectangle((x + sq + gap, y, x + 2 * sq + gap, y + sq), radius=r_piece, fill=cyan_sq)
    draw_ctx.rounded_rectangle((x, y + sq + gap, x + sq, y + 2 * sq + gap), radius=r_piece, fill=cyan_sq)
    draw_ctx.rounded_rectangle((x + sq + gap, y + sq + gap, x + 2 * sq + gap, y + 2 * sq + gap), radius=r_piece, fill=primary_sq)


def draw_favicon_symbol(size_2x, transparent=False):
    """Dibuja icono oficial 2x2 sin contenedor: transparente (favicon) o blanco sólido (Apple Touch Icon)."""
    if transparent:
        icon = Image.new("RGBA", (size_2x, size_2x), (255, 255, 255, 0))
        pad = int(round(size_2x * 0.04))
    else:
        icon = Image.new("RGB", (size_2x, size_2x), "#FFFFFF")
        pad = int(round(size_2x * 0.18))

    idraw = ImageDraw.Draw(icon)
    inner = size_2x - 2 * pad
    sq = int(round(inner * (40 / 88)))
    gap = inner - 2 * sq
    r_piece = max(2, int(round(inner * (8 / 88))))

    idraw.rounded_rectangle((pad, pad, pad + sq, pad + sq), radius=r_piece, fill="#0F2A5C")
    idraw.rounded_rectangle((pad + sq + gap, pad, pad + 2 * sq + gap, pad + sq), radius=r_piece, fill="#06B6D4")
    idraw.rounded_rectangle((pad, pad + sq + gap, pad + sq, pad + 2 * sq + gap), radius=r_piece, fill="#06B6D4")
    idraw.rounded_rectangle((pad + sq + gap, pad + sq + gap, pad + 2 * sq + gap, pad + 2 * sq + gap), radius=r_piece, fill="#0F2A5C")
    return icon


def wrap_text(draw_ctx, text, font, max_w):
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        bbox = draw_ctx.textbbox((0, 0), test, font=font)
        if (bbox[2] - bbox[0]) <= max_w:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def _create_og_canvas(badge_text, badge_accent="#06B6D4", badge_text_color="#0E7490", badge_border="#A5F3FC", badge_fill="#E6FAFD"):
    """Crea el lienzo blueprint claro #F4F7FA con retícula #E8EDF3 40x40px y encabezado del Brand Board."""
    img = Image.new("RGB", (W, H), "#F4F7FA")
    draw = ImageDraw.Draw(img)

    # Retícula blueprint de 40px del Brand Board
    step = s(40)
    for x in range(step, W, step):
        draw.line((x, 0, x, H), fill="#E8EDF3", width=s(1))
    for y in range(step, H, step):
        draw.line((0, y, W, y), fill="#E8EDF3", width=s(1))

    margin_x = s(60)
    badge_x, badge_y = margin_x, s(38)
    tb = draw.textbbox((0, 0), badge_text, font=font_badge)
    badge_w = (tb[2] - tb[0]) + s(48)
    badge_h = s(32)
    draw.rounded_rectangle(
        (badge_x, badge_y, badge_x + badge_w, badge_y + badge_h),
        radius=s(16),
        fill=badge_fill,
        outline=badge_border,
        width=s(1.2),
    )
    dot_x, dot_y = badge_x + s(18), badge_y + badge_h // 2
    draw.ellipse((dot_x - s(4), dot_y - s(4), dot_x + s(4), dot_y + s(4)), fill=badge_accent)
    draw.text(
        (badge_x + s(30), badge_y + badge_h // 2),
        badge_text,
        font=font_badge,
        fill=badge_text_color,
        anchor="lm",
    )

    loc_txt = "BOGOTÁ D.C. · COLOMBIA"
    loc_w, loc_h = s(216), s(32)
    loc_x = W - margin_x - loc_w
    draw.rounded_rectangle(
        (loc_x, badge_y, loc_x + loc_w, badge_y + loc_h),
        radius=s(16),
        fill="#FFFFFF",
        outline="#E2E8F0",
        width=s(1.2),
    )
    draw.text((loc_x + loc_w // 2, badge_y + loc_h // 2), loc_txt, font=font_badge, fill="#5B6578", anchor="mm")
    return img, draw, margin_x


def _draw_og_footer(draw, margin_x):
    """Dibuja franja inferior oscura #06080E del Brand Board."""
    bar_h = s(64)
    bar_y = H - bar_h
    draw.rectangle((0, bar_y, W, H), fill="#06080E")
    draw.line((0, bar_y, W, bar_y), fill="#06B6D4", width=s(2.5))

    center_y = bar_y + bar_h // 2
    url_txt = "ingenieria.ingversia.com"
    draw.text((margin_x, center_y), url_txt, font=font_footer, fill="#FFFFFF", anchor="lm")
    ub = draw.textbbox((0, 0), url_txt, font=font_footer)
    uw = ub[2] - ub[0]
    draw.text(
        (margin_x + uw + s(14), center_y),
        "—  Ingeniería & Automatización by Ingversia",
        font=font_footer_s,
        fill="#8B95A7",
        anchor="lm",
    )
    draw.text(
        (W - margin_x, center_y),
        "Pruebas Reales en Operación",
        font=font_mono,
        fill="#06B6D4",
        anchor="rm",
    )


def generate_og_banner():
    img, draw, margin_x = _create_og_canvas("INGENIERÍA APLICADA · OPERACIÓN REAL")

    logo_y = s(92)
    logo_size = s(88)
    draw_ingenieria_logo(draw, margin_x, logo_y, logo_size, dark=False)

    title_x = margin_x + logo_size + s(26)
    wordmark = "INGENIERÍA"
    draw.text((title_x, logo_y - s(2)), wordmark, font=font_wordmark, fill="#0F2A5C")
    wb = draw.textbbox((0, 0), wordmark, font=font_wordmark)
    bar_w = max(s(265), wb[2] - wb[0])
    draw.rounded_rectangle((title_x, logo_y + s(50), title_x + bar_w, logo_y + s(55)), radius=s(2.5), fill="#06B6D4")
    draw.text((title_x, logo_y + s(66)), "BY INGVERSIA  ·  AUTOMATIZACIÓN & HARDWARE", font=font_endorse, fill="#5B6578")

    draw.text(
        (margin_x, s(206)),
        "Redes MikroTik Dual-WAN  ·  Electrónica & PCB  ·  Automatización PLC & NEXUS  ·  Manuales Técnicos",
        font=font_sub,
        fill="#0B1220",
    )

    div_y = s(248)
    draw.rectangle((margin_x, div_y, W - margin_x, div_y + s(1.5)), fill="#E2E8F0")
    draw.rectangle((margin_x, div_y, margin_x + s(210), div_y + s(2.5)), fill="#06B6D4")

    cards = [
        {
            "kicker": "NET",
            "title": "Redes MikroTik",
            "desc": "Failover Dual-WAN real, WireGuard/Tailscale y servidores locales.",
            "tag": "Prueba en vivo",
            "dot": "#06B6D4",
            "accent": "#0E7490",
            "border": "#A5F3FC",
        },
        {
            "kicker": "HW",
            "title": "Electrónica & PCB",
            "desc": "Diseño PCB 1-2 capas, microcontroladores, armado THT y carcasas 3D.",
            "tag": "Gerbers + THT",
            "dot": "#34D399",
            "accent": "#047857",
            "border": "#A7F3D0",
        },
        {
            "kicker": "PLC",
            "title": "Automatización",
            "desc": "PLCs, tableros, Modbus/4-20 mA, alertas y respaldo con demo NEXUS.",
            "tag": "Demo NEXUS",
            "dot": "#F59E0B",
            "accent": "#B45309",
            "border": "#FDE68A",
        },
        {
            "kicker": "DOC",
            "title": "Manuales Técnicos",
            "desc": "Levantamiento de circuitos, diagramas limpios y guías de falla.",
            "tag": "PDF A4 + planos",
            "dot": "#A78BFA",
            "accent": "#6D28D9",
            "border": "#DDD6FE",
        },
    ]

    card_y = s(276)
    card_h = s(252)
    card_gap = s(18)
    total_w = W - 2 * margin_x
    card_w = (total_w - 3 * card_gap) // 4

    for i, c in enumerate(cards):
        cx = margin_x + i * (card_w + card_gap)
        draw.rounded_rectangle(
            (cx, card_y, cx + card_w, card_y + card_h),
            radius=s(18),
            fill="#FFFFFF",
            outline="#E2E8F0",
            width=s(1.5),
        )
        draw.rounded_rectangle(
            (cx + s(20), card_y, cx + s(95), card_y + s(4)),
            radius=s(2),
            fill=c["dot"],
        )

        # Punto + código de pilar estilo Brand Board
        dot_cx, dot_cy = cx + s(25), card_y + s(32)
        draw.ellipse((dot_cx - s(4.5), dot_cy - s(4.5), dot_cx + s(4.5), dot_cy + s(4.5)), fill=c["dot"])
        draw.text((cx + s(36), card_y + s(26)), c["kicker"], font=font_card_k, fill=c["accent"])
        draw.text((cx + s(20), card_y + s(54)), c["title"], font=font_card_t, fill="#0F2A5C")

        lines = wrap_text(draw, c["desc"], font_card_d, card_w - s(40))
        for li, line in enumerate(lines[:4]):
            draw.text((cx + s(20), card_y + s(94) + li * s(22)), line, font=font_card_d, fill="#5B6578")

        route_y = card_y + card_h - s(32)
        draw.line((cx + s(20), route_y - s(10), cx + card_w - s(20), route_y - s(10)), fill="#E2E8F0", width=s(1))
        draw.text((cx + s(20), route_y), c["tag"], font=font_mono, fill=c["accent"])
        draw.text((cx + card_w - s(32), route_y - s(2)), "→", font=font_card_d, fill=c["accent"])

    _draw_og_footer(draw, margin_x)

    final_img = img.resize((FINAL_W, FINAL_H), Image.Resampling.LANCZOS)
    assets_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "html", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    out_path = os.path.join(assets_dir, "og-banner.jpg")
    final_img.save(out_path, "JPEG", quality=95, optimize=True, subsampling=0)
    print(f"OK — OG Banner generado en {out_path} ({FINAL_W}x{FINAL_H})")


def generate_specialty_og_banners():
    """Genera banners Open Graph 1200x630 dedicados por especialidad."""
    assets_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "html", "assets")
    os.makedirs(assets_dir, exist_ok=True)

    specs = [
        {
            "filename": "og-mikrotik.jpg",
            "badge": "NET · REDES MIKROTIK & FAILOVER",
            "title": "Redes MikroTik & Failover Dual-WAN Real",
            "subtitle": "Conmutación automática probada en vivo, VPN segura y servidores locales.",
            "dot": "#06B6D4",
            "accent": "#0E7490",
            "border": "#A5F3FC",
            "badge_fill": "#ECFEFF",
            "pillars": [
                ("01 · FAILOVER REAL", "Failover Recursivo Real", "Rutas recursivas externas con prueba física y transición limpia para POS y VPN."),
                ("02 · CONECTIVIDAD", "VPN WireGuard / Tailscale", "Túneles cifrados entre sedes y teletrabajo sin exponer puertos WAN críticos."),
                ("03 · CONTINUIDAD", "Servidores + Backups 3-2-1", "Nodos Debian/Docker, bloqueo DNS Pi-hole, copias externas y respaldo .rsc."),
            ],
        },
        {
            "filename": "og-pcb.jpg",
            "badge": "HW · ELECTRÓNICA, PCB & FIRMWARE",
            "title": "Diseño de PCBs 1–2 Capas & Armado THT",
            "subtitle": "Del esquemático a tarjetas ordenadas listas para fabricar y gabinete 3D.",
            "dot": "#34D399",
            "accent": "#047857",
            "border": "#A7F3D0",
            "badge_fill": "#ECFDF5",
            "pillars": [
                ("01 · DISEÑO PCB", "Esquemático, Gerbers y BOM", "Layout 1–2 capas con verificación ERC/DRC, protecciones y archivos listos."),
                ("02 · FIRMWARE", "ESP32, Sensores y Firmware", "Adquisición estable, comunicación RS-485/I2C y recuperación automática."),
                ("03 · ENSAMBLE Y 3D", "Banco THT + BerdeX 3D", "Soldadura pasante THT, pruebas eléctricas y carcasas riel DIN 4 colores."),
            ],
        },
        {
            "filename": "og-plc.jpg",
            "badge": "PLC · AUTOMATIZACIÓN & TELEMETRÍA",
            "title": "Automatización Industrial, PLCs & Telemetría",
            "subtitle": "Tableros de control, instrumentación industrial y datos locales sin licencias cerradas.",
            "dot": "#F59E0B",
            "accent": "#B45309",
            "border": "#FDE68A",
            "badge_fill": "#FFFBEB",
            "pillars": [
                ("01 · TABLEROS", "PLCs y Tableros de Control", "Lógica secuencial, variadores VFD, protecciones y pruebas reales de marcha."),
                ("02 · CAMPO", "Modbus RTU/TCP · 4–20 mA", "Lectura de transmisores industriales, redes RS-485 y señales analógicas."),
                ("03 · DEMO NEXUS", "Edge Local-First · Demo NEXUS", "Históricos locales, alertas bidireccionales Telegram y reportes PDF A4."),
            ],
        },
        {
            "filename": "og-manuales.jpg",
            "badge": "DOC · MANUALES & LEVANTAMIENTO",
            "title": "Manuales Técnicos & Levantamiento de Circuitos",
            "subtitle": "Elimina la dependencia operativa con diagramas claros y guías paso a paso.",
            "dot": "#A78BFA",
            "accent": "#6D28D9",
            "border": "#DDD6FE",
            "badge_fill": "#F5F3FF",
            "pillars": [
                ("01 · CAMPO", "Ingeniería Inversa Documentada", "Trazado cable a cable de tableros, máquinas y redes sin planos previos."),
                ("02 · PLANOS", "Planos Eléctricos y de Red", "Diagramas unifilares, borneras rotuladas, topologías WAN/VPN y tabla de IPs."),
                ("03 · ENTREGABLE", "Matriz de Fallas en PDF A4", "Procedimientos Síntoma → Causa → Verificación listos para auditoría."),
            ],
        },
    ]

    for sp in specs:
        img, draw, margin_x = _create_og_canvas(
            sp["badge"],
            badge_accent=sp["dot"],
            badge_text_color=sp["accent"],
            badge_border=sp["border"],
            badge_fill=sp["badge_fill"],
        )

        logo_y = s(96)
        logo_size = s(78)
        draw_ingenieria_logo(draw, margin_x, logo_y, logo_size, dark=False)

        title_x = margin_x + logo_size + s(24)
        draw.text((title_x, logo_y + s(2)), sp["title"], font=font_sp_title, fill="#0F2A5C")
        draw.rounded_rectangle((title_x, logo_y + s(48), title_x + s(240), logo_y + s(52.5)), radius=s(2), fill="#06B6D4")
        draw.text((title_x, logo_y + s(62)), "INGENIERÍA & AUTOMATIZACIÓN  ·  BY INGVERSIA", font=font_endorse, fill="#5B6578")

        draw.text((margin_x, s(204)), sp["subtitle"], font=font_sub, fill="#0B1220")

        div_y = s(246)
        draw.rectangle((margin_x, div_y, W - margin_x, div_y + s(1.5)), fill="#E2E8F0")
        draw.rectangle((margin_x, div_y, margin_x + s(220), div_y + s(2.5)), fill=sp["dot"])

        card_y = s(276)
        card_h = s(250)
        card_gap = s(22)
        total_w = W - 2 * margin_x
        card_w = (total_w - 2 * card_gap) // 3

        for idx, (pk, pt, pd) in enumerate(sp["pillars"]):
            cx = margin_x + idx * (card_w + card_gap)
            draw.rounded_rectangle(
                (cx, card_y, cx + card_w, card_y + card_h),
                radius=s(18),
                fill="#FFFFFF",
                outline="#E2E8F0",
                width=s(1.5),
            )
            draw.rounded_rectangle(
                (cx + s(22), card_y, cx + s(108), card_y + s(4)),
                radius=s(2),
                fill=sp["dot"],
            )
            draw.text((cx + s(22), card_y + s(28)), pk, font=font_card_k, fill=sp["accent"])
            draw.text((cx + s(22), card_y + s(58)), pt, font=font_card_t, fill="#0F2A5C")
            lines = wrap_text(draw, pd, font_card_d, card_w - s(44))
            for li, line in enumerate(lines[:4]):
                draw.text((cx + s(22), card_y + s(102) + li * s(24)), line, font=font_card_d, fill="#5B6578")

        _draw_og_footer(draw, margin_x)

        final_img = img.resize((FINAL_W, FINAL_H), Image.Resampling.LANCZOS)
        out_path = os.path.join(assets_dir, sp["filename"])
        final_img.save(out_path, "JPEG", quality=95, optimize=True, subsampling=0)
        print(f"OK — OG Especialidad generado en {out_path} ({FINAL_W}x{FINAL_H})")


def generate_icons():
    assets_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "html", "assets")
    os.makedirs(assets_dir, exist_ok=True)

    # Apple Touch Icon (180x180 sólido blanco)
    apple_2x = draw_favicon_symbol(360, transparent=False)
    apple_path = os.path.join(assets_dir, "apple-touch-icon.png")
    apple_2x.resize((180, 180), Image.Resampling.LANCZOS).save(apple_path, "PNG", optimize=True)
    print(f"OK — Apple Touch Icon generado en {apple_path} (180x180)")

    # Favicon PNG (48x48 transparente sin contenedor)
    fav_2x = draw_favicon_symbol(192, transparent=True)
    fav_path = os.path.join(assets_dir, "favicon-48.png")
    fav_2x.resize((48, 48), Image.Resampling.LANCZOS).save(fav_path, "PNG", optimize=True)
    print(f"OK — Favicon PNG generado en {fav_path} (48x48)")


if __name__ == "__main__":
    generate_og_banner()
    generate_specialty_og_banners()
    generate_icons()
