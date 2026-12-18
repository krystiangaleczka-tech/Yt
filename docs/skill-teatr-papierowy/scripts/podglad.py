"""Arkusz klatek jednego ujęcia (bez rysowania klipu) — do oglądania każdej próby.

  FILM=output/<film> [SZKIC=/scratch/szkic.py] python3 podglad.py <klucz> <t1,t2,...> <out.png> [szer=480] [x0,y0,x1,y1]

- t — sekundy od początku ujęcia (czas ujęcia, nie filmu); chwila po końcu ujęcia jest przycinana do ostatniej klatki;
- szer — szerokość miniatury (3 kolumny); x0,y0,x1,y1 — wycinek kadru 1280 × 720 przed pomniejszeniem (dłoń, twarz);
- out.png — najlepiej w scratchpadzie; ścieżka liczona przed chdir do katalogu filmu.
Na każdej miniaturze: numer ujęcia, klucz, sekunda i długość ujęcia.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _film  # noqa: E402

klucz = sys.argv[1]
ts = [float(x) for x in sys.argv[2].split(",")]
out = Path(sys.argv[3]).resolve()
tw = int(sys.argv[4]) if len(sys.argv) > 4 else 480
box = tuple(int(v) for v in sys.argv[5].split(",")) if len(sys.argv) > 5 else None

render, _ = _film.zaladuj()
from PIL import Image, ImageDraw  # noqa: E402

i, a, b = _film.okno(render, klucz)
cols = 3
ims = []
for lt in ts:
    t = min(a + lt, b - 0.01)
    im = render.frame(t)
    if box:
        im = im.crop(box)
    im = im.resize((tw, int(tw * im.height / im.width)), Image.LANCZOS)
    ImageDraw.Draw(im).text((5, 3), f"{i + 1} {klucz} {t - a:.2f}s / {b - a:.1f}", fill=(255, 255, 0))
    ims.append(im)
th = ims[0].height
sheet = Image.new("RGB", (tw * cols, th * ((len(ims) + cols - 1) // cols)))
for n, im in enumerate(ims):
    sheet.paste(im, ((n % cols) * tw, (n // cols) * th))
sheet.save(out)
print(out)
