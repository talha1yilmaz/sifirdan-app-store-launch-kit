"""App Store icin cerceveli/baslıklı ekran goruntusu ureteci (appscreen tarzi, v2).

Ham ekran goruntulerini alir; ekran-basina canli gradient + bokeh + cihaz mockup
(renkli glow + yumusak golge) + highlight'li Turkce baslik ekleyip 1242x2688 (6.5")
App Store gorseli uretir.

Tekrar kullanim: SRC/OUT yollarini ve SHOTS listesini degistir (yoldas, alocukurhatti...).
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

W, H = 1242, 2688                     # Apple 6.5"
INK = (26, 26, 28)
BODY = (17, 17, 19)
WHITE = (255, 255, 255)

FONT_BOLD = r"C:\Windows\Fonts\seguibl.ttf"

SRC = r"C:\Users\talha\OneDrive\Masaüstü\gemini\emlakcrm\app-store-assets\screenshots\6.5"
OUT = r"C:\Users\talha\OneDrive\Masaüstü\gemini\emlakcrm\app-store-assets\screenshots\6.5-framed"

# Ekran basina tema: (acik_kose, koyu_kose, accent)
THEMES = {
    "mint": ((226, 246, 241), (176, 224, 213), (43, 183, 160)),
    "blue": ((228, 238, 250), (188, 212, 242), (52, 126, 206)),
    "amber": ((251, 244, 228), (244, 224, 184), (214, 150, 44)),
    "pink": ((251, 233, 238), (244, 202, 212), (211, 102, 128)),
    "sage": ((234, 242, 230), (200, 222, 192), (104, 156, 98)),
}

# baslik: satir listesi; her parca (metin, vurgu_mu). vurgu -> accent zemin + beyaz yazi
SHOTS = [
    ("01-anasayfa.png",  "mint",  [[("İşinin tamamı", False)], [("tek ekranda", True)]]),
    ("02-ilanlar.png",   "blue",  [[("AI ile akıllı", False)], [("ilan arama", True)]]),
    ("03-ilan-detay.png","amber", [[("İlanın", False)], [("her detayı", True), (" elinde", False)]]),
    ("04-pipeline.png",  "pink",  [[("Satışı", False)], [("uçtan uca", True), (" yönet", False)]]),
    ("05-ajanda.png",    "sage",  [[("Randevularını", False)], [("asla kaçırma", True)]]),
]


def diagonal_gradient(c1, c2):
    """Dusuk cozunurlukte capraz gradient uret, buyut (hizli + puruzsuz)."""
    sw, sh = 96, 208
    g = Image.new("RGB", (sw, sh))
    px = g.load()
    for y in range(sh):
        for x in range(sw):
            t = (x / (sw - 1) + y / (sh - 1)) / 2
            px[x, y] = tuple(round(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    return g.resize((W, H), Image.BICUBIC)


def soft_circle(canvas, cx, cy, r, color, alpha):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(r // 2))
    return Image.alpha_composite(canvas, layer)


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.size[0], img.size[1]], radius, fill=255)
    out = Image.new("RGBA", img.size)
    out.paste(img, (0, 0), mask)
    return out


def measure(d, parts, font):
    return sum(d.textbbox((0, 0), t, font=font)[2] for t, _ in parts)


def draw_headline(canvas, lines, font, accent):
    d = ImageDraw.Draw(canvas)
    ascent, descent = font.getmetrics()
    line_h = ascent + descent + 18
    total = line_h * len(lines)
    y = 140 + (470 - total) // 2
    pad_x, pad_y = 22, 8
    for parts in lines:
        tw = measure(d, parts, font)
        x = (W - tw) // 2
        for text, hl in parts:
            bb = d.textbbox((0, 0), text, font=font)
            w = bb[2]
            if hl:
                d.rounded_rectangle([x - pad_x, y - pad_y, x + w + pad_x, y + ascent + descent + pad_y],
                                    24, fill=accent)
                d.text((x, y), text, font=font, fill=WHITE)
            else:
                d.text((x, y), text, font=font, fill=INK)
            x += w
        y += line_h


def make(src_path, theme, lines, out_path, font_h):
    c1, c2, accent = THEMES[theme]
    bg = diagonal_gradient(c1, c2).convert("RGBA")

    # bokeh derinlik
    bg = soft_circle(bg, 120, 470, 230, accent, 46)
    bg = soft_circle(bg, W - 90, 360, 150, WHITE, 150)
    bg = soft_circle(bg, W - 120, H - 360, 260, accent, 38)

    # cihaz olculeri
    screen_w = 850
    screen_h = round(screen_w / (W / H))
    bezel = 26
    body_w, body_h = screen_w + 2 * bezel, screen_h + 2 * bezel
    body_x = (W - body_w) // 2
    body_y = 660

    # accent glow (cihaz arkasi)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle(
        [body_x - 30, body_y - 20, body_x + body_w + 30, body_y + body_h + 20], 120, fill=accent + (120,))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    bg = Image.alpha_composite(bg, glow)

    # yumusak golge
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [body_x, body_y + 40, body_x + body_w, body_y + body_h + 40], 92, fill=(15, 15, 18, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(42))
    bg = Image.alpha_composite(bg, shadow)

    # govde + ekran
    body = Image.new("RGBA", (body_w, body_h), (0, 0, 0, 0))
    ImageDraw.Draw(body).rounded_rectangle([0, 0, body_w, body_h], 92, fill=BODY)
    bg.paste(body, (body_x, body_y), body)
    shot = Image.open(src_path).convert("RGB").resize((screen_w, screen_h), Image.LANCZOS)
    shot = rounded(shot, 62)
    bg.paste(shot, (body_x + bezel, body_y + bezel), shot)

    draw_headline(bg, lines, font_h, accent)
    bg.convert("RGB").save(out_path, "PNG")
    print("OK", os.path.basename(out_path))


def main():
    os.makedirs(OUT, exist_ok=True)
    font_h = ImageFont.truetype(FONT_BOLD, 84)
    for fname, theme, lines in SHOTS:
        make(os.path.join(SRC, fname), theme, lines, os.path.join(OUT, fname), font_h)


if __name__ == "__main__":
    main()
