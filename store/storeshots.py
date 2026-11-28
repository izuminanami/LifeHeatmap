"""App Store 用スクリーンショットを作る (見出し + 端末枠つきの画面)。

使い方: python3 storeshots.py config.json
config: {
  "size": [1206, 2622],
  "bg": ["#3DA06B", "#23744D"],          # 上→下のグラデーション
  "out_dir": "...", "raw_dir": "...",
  "shots": [{"raw": "x.png", "out": "1-x.png", "title": "1行目\\n2行目", "sub": "補足"}]
}
必要: Pillow, macOS のヒラギノ角ゴシック
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_DIR = "/System/Library/Fonts"
TITLE_FONT = os.path.join(FONT_DIR, "ヒラギノ角ゴシック W8.ttc")
SUB_FONT = os.path.join(FONT_DIR, "ヒラギノ角ゴシック W5.ttc")


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def gradient(size, top, bottom):
    w, h = size
    top, bottom = hex_rgb(top), hex_rgb(bottom)
    col = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / (h - 1)
        col.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return col.resize((w, h))


def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    return m


def draw_centered(draw, text, font, cx, y, fill, spacing):
    """複数行を中央ぞろえで描き、描いた下端の y を返す。"""
    for line in text.split("\n"):
        box = draw.textbbox((0, 0), line, font=font)
        w, h = box[2] - box[0], box[3] - box[1]
        draw.text((cx - w / 2 - box[0], y - box[1]), line, font=font, fill=fill)
        y += h + spacing
    return y - spacing


def make(cfg, shot):
    W, H = cfg["size"]
    s = W / 1206  # 6.3インチ (1206px) 基準の倍率
    canvas = gradient((W, H), *cfg["bg"]).convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    text_color = tuple(cfg.get("text", [255, 255, 255]))
    sub_color = tuple(cfg.get("sub_text", [255, 255, 255, 215]))

    # 見出し
    y = round(150 * s)
    y = draw_centered(draw, shot["title"], ImageFont.truetype(TITLE_FONT, round(92 * s)),
                      W / 2, y, text_color, round(28 * s))
    if shot.get("sub"):
        y = draw_centered(draw, shot["sub"], ImageFont.truetype(SUB_FONT, round(46 * s)),
                          W / 2, y + round(40 * s), sub_color, round(18 * s))

    # 端末 (黒い縁 + 画面)。下は少しはみ出させる
    raw = Image.open(os.path.join(cfg["raw_dir"], shot["raw"])).convert("RGBA")
    screen_w = round(W * 0.80)
    screen_h = round(raw.height * screen_w / raw.width)
    screen = raw.resize((screen_w, screen_h), Image.LANCZOS)
    bezel = round(22 * s)
    radius = round(150 * s)
    dev_w, dev_h = screen_w + bezel * 2, screen_h + bezel * 2
    dx = (W - dev_w) // 2
    dy = max(y + round(90 * s), round(H * 0.215))

    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (dx, dy + round(24 * s), dx + dev_w, dy + dev_h + round(24 * s)), radius + bezel, fill=(0, 0, 0, 90))
    canvas = Image.alpha_composite(canvas, shadow.filter(ImageFilter.GaussianBlur(round(40 * s))))

    device = Image.new("RGBA", (dev_w, dev_h), (0, 0, 0, 0))
    ImageDraw.Draw(device).rounded_rectangle((0, 0, dev_w - 1, dev_h - 1), radius + bezel, fill=(18, 18, 20, 255))
    device.paste(screen, (bezel, bezel), rounded_mask((screen_w, screen_h), radius))
    canvas.alpha_composite(device, (dx, dy))

    out = os.path.join(cfg["out_dir"], shot["out"])
    canvas.convert("RGB").save(out, optimize=True)
    print(out)


def main():
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    base = os.path.dirname(os.path.abspath(path))
    for k in ("out_dir", "raw_dir"):
        cfg[k] = os.path.normpath(os.path.join(base, cfg[k]))
    for shot in cfg["shots"]:
        make(cfg, shot)


if __name__ == "__main__":
    main()
