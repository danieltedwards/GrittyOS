#!/usr/bin/env python3
"""Build the installable web app in web/ from the single game source, index.html.

index.html is written as page content (no <html>/<head>/<body>) so it can also be
published as a claude.ai artifact. This script wraps it in a full document, adds
the app manifest, home-screen icons and the offline service worker, and writes
web/index.html. Run it after every change to index.html:

    python3 build_web.py
"""
from pathlib import Path

HERE = Path(__file__).parent
src = (HERE / "index.html").read_text(encoding="utf-8")

split = src.index('<div class="app"')
head_part, body_part = src[:split], src[split:]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="A pirate idle game. Claim islands, row goods to port, trade with merchants or plunder them, and stay ahead of the navy.">
<meta name="theme-color" content="#0a1214">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Rum &amp; Ruin">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<style>
html,body{margin:0}
body{overscroll-behavior:none;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none;-webkit-text-size-adjust:100%}
.app{padding-top:env(safe-area-inset-top,0px)}
</style>
"""

TAIL = """
<script>
if ('serviceWorker' in navigator && location.protocol !== 'file:') {
  addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
}
</script>
</body>
</html>
"""

out = HEAD + head_part.strip() + "\n</head>\n<body>\n" + body_part.strip() + "\n" + TAIL
(HERE / "web" / "index.html").write_text(out, encoding="utf-8")
print("wrote web/index.html", len(out), "bytes")
