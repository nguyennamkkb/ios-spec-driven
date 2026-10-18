#!/usr/bin/env python3
"""Measure a generated image: how much of the frame the art covers and whether the ground is the palette colour.

Usage: measure_coverage.py <image> --ground '#FFFFFF' [--target 85] [--tolerance 24] [--fit OUT.png] [--bleed]
Exit 1 when the ground differs from the palette hex, a checkerboard is painted in, or coverage is more than 5 points under target.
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--ground", required=True, help="palette Ground hex, e.g. '#FFFFFF'")
    ap.add_argument("--target", type=float, help="coverage target in percent of width and height")
    ap.add_argument("--tolerance", type=int, default=24, help="max per-channel distance still counted as ground")
    ap.add_argument("--fit", metavar="OUT", help="write a copy cropped to the art so it covers the target (default 90 %)")
    ap.add_argument("--bleed", action="store_true", help="full-bleed art: skip the ground check")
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
    if args.target is not None and not args.fit and max(cov_w, cov_h) < args.target - 5:
        problems.append(f"coverage: {max(cov_w, cov_h):.0f} % is more than 5 points under the {args.target:.0f} % target — regenerate")
    if fmt == "JPEG":
        print("note: JPEG has no alpha — remove the ground and export PNG before use")
    for p in problems:
        print("FAIL " + p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
