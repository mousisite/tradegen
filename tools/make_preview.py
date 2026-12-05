"""Draw the link-preview card at static/preview.png.

This is the picture that appears when the address is pasted into Discord,
iMessage, Reddit or anywhere else that unfurls a link. It carries the product
name, so it has to be redrawn whenever the name changes -- which is why this
exists as a script rather than as an image somebody made once by hand and
cannot reproduce.

The card is a small HTML page in the site's own type and colours, rendered at
1200 x 630 by a headless Chrome or Edge. Geist is a web font, and the browser
fetches it as any page of the site does; drawing it with Pillow would need
the font files on this machine. Run it from the project root:

    python tools/make_preview.py
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_logo  # noqa: E402  the same drawing as every other logo file

NAME = "Orenth"
DOMAIN = "orenth.app"
TAGLINE = "It back-tests its own advice and tells you when it has no edge."

# The three answers, each in the colour the site gives it (static/style.css):
# the only colour on the card, as on the site.
CALLS = (("Buy", "#1cc294", "#061d16"),
         ("Wait", "#ffb259", "#261b0d"),
         ("Avoid", "#a8a8a8", "#161616"))

WIDTH, HEIGHT = 1200, 630

BROWSERS = (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
)


def html() -> str:
    mark = make_logo.svg(ring="#f2f2f2", candle="#f2f2f2", accent="#1cc294")
    chips = "".join(
        '<span class="chip" style="color:%s;border-color:%s;background:%s">%s</span>'
        % (ink, ink, wash, word) for word, ink, wash in CALLS)
    return """<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400..700&family=Geist+Mono:wght@500&display=block">
<style>
  html, body { margin: 0; width: %(w)dpx; height: %(h)dpx; background: #000; }
  body { box-sizing: border-box; padding: 84px; color: #f2f2f2;
         font-family: 'Geist', sans-serif; display: flex; flex-direction: column;
         -webkit-font-smoothing: antialiased; }
  .name { display: flex; align-items: center; gap: 30px; }
  .name svg { width: 104px; height: 104px; flex: none; }
  .name b { font-size: 88px; font-weight: 600; letter-spacing: -.04em; line-height: 1; }
  p { margin: 36px 0 0; max-width: 900px; color: #a8a8a8; font-size: 38px;
      line-height: 1.25; letter-spacing: -.02em; text-wrap: balance; }
  .calls { display: flex; gap: 14px; margin-top: 44px; }
  .chip { font: 500 24px/1 'Geist Mono', monospace; letter-spacing: .06em;
          text-transform: uppercase; padding: 13px 22px; border: 1.5px solid;
          border-radius: 999px; }
  .foot { margin-top: auto; padding-top: 24px; border-top: 1px solid #2e2e2e;
          font: 500 26px/1 'Geist Mono', monospace; color: #8c8c8c; letter-spacing: .02em; }
</style></head>
<body>
  <div class="name">%(mark)s<b>%(name)s</b></div>
  <p>%(tagline)s</p>
  <div class="calls">%(chips)s</div>
  <div class="foot">%(domain)s</div>
</body></html>
""" % {"w": WIDTH, "h": HEIGHT, "mark": mark, "name": NAME, "tagline": TAGLINE,
       "chips": chips, "domain": DOMAIN}


def browser() -> str:
    for path in BROWSERS:
        if os.path.exists(path):
            return path
    raise SystemExit("No Chrome or Edge found to draw the card with.")


def draw(out: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        page = os.path.join(tmp, "card.html")
        shot = os.path.join(tmp, "card.png")
        with open(page, "w", encoding="utf-8") as fh:
            fh.write(html())
        subprocess.run([browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1",
                        "--window-size=%d,%d" % (WIDTH, HEIGHT),
                        "--virtual-time-budget=8000",
                        "--screenshot=%s" % shot, "file:///" + page.replace(os.sep, "/")],
                       check=True, capture_output=True, timeout=120)
        with Image.open(shot) as img:
            card = img.convert("RGB").crop((0, 0, WIDTH, HEIGHT))
        if card.size != (WIDTH, HEIGHT):
            raise SystemExit("The card came out %dx%d, not %dx%d."
                             % (card.size + (WIDTH, HEIGHT)))
        card.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    target = os.path.join(here, "static", "preview.png")
    draw(target)
    print("  static/preview.png %d bytes" % os.path.getsize(target))
