import re
import sys
import urllib.request

URL = (
    "https://commitpulse.vercel.app/api/streak"
    "?user=taseenw&bg=0a0d12&accent=6f9bff&text=e8ebf0&refresh=true"
)
OUT = "assets/contributions.svg"

req = urllib.request.Request(URL, headers={"User-Agent": "taseenw-readme-bot"})
with urllib.request.urlopen(req, timeout=30) as resp:
    svg = resp.read().decode("utf-8")

# Strip the semi-transparent floor-shadow tiles that render as a visible grid seam.
cleaned = re.sub(r'<path[^>]*fill="#000000" fill-opacity="0\.15"[^/]*/>', "", svg)

if "<svg" not in cleaned:
    sys.exit("fetched content doesn't look like an SVG, aborting")

with open(OUT, "w") as f:
    f.write(cleaned)
