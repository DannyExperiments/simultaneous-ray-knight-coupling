"""Render the shared worked example as a GIF and a standalone HTML guide."""

import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

STAGES = [{'heading': 'Before the crossing',
  'left': ['a = 0', 'C₊ = 3'],
  'right': ['C₋ = 1', 'negative sign wins'],
  'note': 'The same exponential seeds are used throughout the interval of constant radius.'},
 {'heading': 'At the crossing',
  'left': ['a = 1', 'C₊ = C₋ = 2'],
  'right': ['slope of C₊: −1', 'slope of C₋: +1'],
  'note': 'The positive sign wins the tie because its cost has the smaller slope.'},
 {'heading': 'To the right of the crossing',
  'left': ['a = 3/2', 'C₊ = 3/2'],
  'right': ['C₋ = 5/2', 'positive sign wins'],
  'note': 'Choosing the least slope at the tie agrees with the sign immediately to its right.'},
 {'heading': 'The square is unchanged',
  'left': ['before: h + a = −1', '(h + a)² = 1'],
  'right': ['after: h + a = +1', '(h + a)² = 1'],
  'note': 'Changing sign can jump h while preserving (h+a)²/2 − L. At occupation jumps, the radius '
          'absorbs the change in L.'}]


def font(size, bold=False):
    if bold:
        default = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        path = os.environ.get("TW_GUIDE_BOLD", default)
    else:
        default = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
        path = os.environ.get("TW_GUIDE_REGULAR", default)
    return ImageFont.truetype(path, size)


def draw(stage, index):
    image = Image.new("RGB", (1080, 584), "#101928")
    canvas = ImageDraw.Draw(image)
    canvas.text((55, 40), "SIMULTANEOUS RAY–KNIGHT", fill="#81ddca", font=font(19, True))
    canvas.text((55, 88), stage["heading"], fill="#f7f9ff", font=font(46, True))
    for x, column in ((55, "left"), (555, "right")):
        canvas.rounded_rectangle((x, 178, x + 470, 405), radius=22, fill="#1e2b41")
        for row, line in enumerate(stage[column]):
            canvas.text((x + 25, 211 + 57 * row), line, fill="#f7f9ff", font=font(29))
    note = stage["note"]
    words = note.split()
    lines = [""]
    for word in words:
        candidate = (lines[-1] + " " + word).strip()
        if canvas.textlength(candidate, font=font(25)) > 968:
            lines.append(word)
        else:
            lines[-1] = candidate
    canvas.multiline_text((55, 443), "\n".join(lines), fill="#b8c9dc", font=font(25), spacing=6)
    for step in range(len(STAGES)):
        x = 56 + 37 * step
        canvas.rounded_rectangle((x, 548, x + 24, 556), radius=4,
                                 fill="#81ddca" if step == index else "#3f536d")
    return image


def main():
    frames = [draw(stage, index) for index, stage in enumerate(STAGES)]
    frames[0].save(HERE / "guide.gif", save_all=True, append_images=frames[1:],
                   duration=[2600, 3000, 3200, 3600], loop=0, optimize=False)
    template = (HERE / "viewer-template.html").read_text()
    output = template.replace("__STAGES_JSON__", json.dumps(STAGES, ensure_ascii=False))
    (HERE / "explore.html").write_text(output)


if __name__ == "__main__":
    main()
