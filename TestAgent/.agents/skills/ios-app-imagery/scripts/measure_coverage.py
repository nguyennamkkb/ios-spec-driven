#!/usr/bin/env python3
"""Measure a generated image: how much of the frame the art covers and whether the ground is the palette colour.

Usage: measure_coverage.py <image> --ground '#FFFFFF' [--target 85] [--tolerance 24] [--fit OUT.png] [--bleed]
                           [--text-zone x,y,w,h --text-color '#FFFFFF' --min-contrast 4.5]
                           [--stage OUT.png --size 1110x444 --box x,y,w,h --align right]
--stage restages art drawn on a solid ground into the final frame: it cuts the art's bounding box and fits it into
--box (fractions of a --size canvas filled with the ground), so a 16:9 generation becomes a 5:2 banner with the art
exactly where the layout wants it. Use it instead of cropping whenever the ground is solid.
Exit 1 when the ground differs from the palette hex, a checkerboard is painted in, coverage is more than 5 points under
target, or text in the text zone (fractions of the frame) would fall below the contrast minimum on its worst pixel.
--fit writes a copy cropped to the art plus an even margin and re-padded to the original aspect, so the art reaches the
target coverage (generators treat percentages as hints). --bleed is for full-bleed art (gradient fields, scenes past every
edge): the ground check is skipped.
Needs Pillow (pip install pillow).
"""
import argparse
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("measure_coverage.py needs Pillow: pip install pillow")


def hex_rgb(value):
    v = value.lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb):
    def channel(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast(a, b):
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--ground", required=True, help="palette Ground hex, e.g. '#FFFFFF'")
    ap.add_argument("--target", type=float, help="coverage target in percent of width and height")
    ap.add_argument("--tolerance", type=int, default=24, help="max per-channel distance still counted as ground")
    ap.add_argument("--fit", metavar="OUT", help="write a copy cropped to the art so it covers the target (default 90 %)")
    ap.add_argument("--bleed", action="store_true", help="full-bleed art: skip the ground check")
    ap.add_argument("--text-zone", help="x,y,w,h as fractions of the frame, e.g. 0,0,0.58,1 for a left text column")
    ap.add_argument("--text-color", default="#FFFFFF", help="hex of the text drawn over the zone")
    ap.add_argument("--min-contrast", type=float, default=4.5, help="WCAG contrast minimum (3 for large titles)")
    ap.add_argument("--stage", metavar="OUT", help="write the art restaged into --box of a --size canvas")
    ap.add_argument("--size", help="final canvas in px, e.g. 1110x444")
    ap.add_argument("--box", help="x,y,w,h fractions of the canvas the art must fit inside")
    ap.add_argument("--align", choices=["left", "center", "right"], default="center")
    args = ap.parse_args()

    im = Image.open(args.image)
    fmt, has_alpha = im.format, im.mode in ("RGBA", "LA", "PA")
    rgb = im.convert("RGB")
    w, h = rgb.size
    ground = hex_rgb(args.ground)
    px = rgb.load()

    def is_ground(p):
        return max(abs(a - b) for a, b in zip(p, ground)) <= args.tolerance

    corners = [px[2, 2], px[w - 3, 2], px[2, h - 3], px[w - 3, h - 3]]
    problems = []
    if not args.bleed and not all(is_ground(c) for c in corners):
        problems.append("ground: corners are " + ", ".join("#%02X%02X%02X" % c for c in corners) + f", expected {args.ground}")

    # A painted checkerboard shows as two alternating near-grey tones in the top-left block.
    block = [px[x, y] for x in range(0, min(w, 64), 4) for y in range(0, min(h, 64), 4)]
    tones = {tuple(v // 8 for v in p) for p in block if not is_ground(p)}
    if not args.bleed and len(block) and sum(1 for p in block if not is_ground(p)) > len(block) * 0.4 and len(tones) <= 6:
        problems.append("ground: a checkerboard or texture is painted into the corner")

    xs, ys = [], []
    step = max(1, min(w, h) // 400)
    for y in range(0, h, step):
        for x in range(0, w, step):
            if not is_ground(px[x, y]):
                xs.append(x)
                ys.append(y)
    if xs:
        cov_w = (max(xs) - min(xs) + step) / w * 100
        cov_h = (max(ys) - min(ys) + step) / h * 100
    else:
        cov_w = cov_h = 0.0
    print(f"{args.image}: {w}×{h} {fmt}{' with alpha' if has_alpha else ''} · art covers {cov_w:.0f} % width × {cov_h:.0f} % height")
    if args.fit and xs and not args.bleed:
        target = (args.target or 90) / 100
        aw, ah = max(xs) - min(xs) + step, max(ys) - min(ys) + step
        cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
        scale = max(aw / (w * target), ah / (h * target))
        cw, ch = w * scale, h * scale
        box = (round(cx - cw / 2), round(cy - ch / 2), round(cx + cw / 2), round(cy + ch / 2))
        canvas = Image.new("RGB", (round(cw), round(ch)), ground)
        canvas.paste(rgb.crop((max(box[0], 0), max(box[1], 0), min(box[2], w), min(box[3], h))),
                     (max(-box[0], 0), max(-box[1], 0)))
        canvas.resize((w, h), Image.LANCZOS).save(args.fit)
        print(f"fit: wrote {args.fit} with the art at about {aw / cw * 100:.0f} % width × {ah / ch * 100:.0f} % height")
    if args.stage and xs:
        if not (args.size and args.box):
            sys.exit("--stage needs --size WxH and --box x,y,w,h")
        cw, ch = (int(v) for v in args.size.lower().split("x"))
        bx, by, bw, bh = (float(v) for v in args.box.split(","))
        art = rgb.crop((min(xs), min(ys), max(xs) + step, max(ys) + step))
        scale = min(bw * cw / art.width, bh * ch / art.height)
        art = art.resize((max(1, round(art.width * scale)), max(1, round(art.height * scale))), Image.LANCZOS)
        left = {"left": bx * cw, "center": bx * cw + (bw * cw - art.width) / 2, "right": (bx + bw) * cw - art.width}[args.align]
        canvas = Image.new("RGB", (cw, ch), ground)
        canvas.paste(art, (round(left), round(by * ch + (bh * ch - art.height) / 2)))
        canvas.save(args.stage)
        print(f"stage: wrote {args.stage} ({cw}×{ch}) with the art in box {args.box}")
    if args.target is not None and not args.fit and max(cov_w, cov_h) < args.target - 5:
        problems.append(f"coverage: {max(cov_w, cov_h):.0f} % is more than 5 points under the {args.target:.0f} % target — regenerate")
    if args.text_zone:
        fx, fy, fw, fh = (float(v) for v in args.text_zone.split(","))
        zone = rgb.crop((round(fx * w), round(fy * h), round((fx + fw) * w), round((fy + fh) * h)))
        zone = zone.resize((max(1, zone.width // 8), max(1, zone.height // 8)))
        text = luminance(hex_rgb(args.text_color))
        worst = min((contrast(text, luminance(zone.getpixel((x, y)))), zone.getpixel((x, y)))
                    for x in range(zone.width) for y in range(zone.height))
        print(f"text zone: worst contrast {worst[0]:.1f}:1 against #%02X%02X%02X" % worst[1])
        if worst[0] < args.min_contrast:
            problems.append(f"contrast: {worst[0]:.1f}:1 under the {args.min_contrast}:1 minimum in the text zone")
    if fmt == "JPEG":
        print("note: JPEG has no alpha — remove the ground and export PNG before use")
    for p in problems:
        print("FAIL " + p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
