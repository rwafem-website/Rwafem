"""Make the Kinyarwanda copy of every page in rwafem-site/rw/ from the English pages."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from rw_text import RW
OUT = pathlib.Path("/home/claude/rwafem-site")
(OUT / "rw").mkdir(exist_ok=True)
PAGES = [p.name for p in OUT.glob("*.html")]
missing = set()

def tr_text(m):
    raw = m.group(1); t = raw.strip()
    if t in RW: return ">" + raw.replace(t, RW[t]) + "<"
    if re.search(r"[a-z]{3}", t): missing.add(t)
    return m.group(0)

def tr_attr(m):
    k, v = m.group(1), m.group(2)
    return f'{k}="{RW.get(v, v)}"' if v in RW else m.group(0)

for name in PAGES:
    h = (OUT / name).read_text()
    # protect scripts and svgs
    keep = []
    def stash(m): keep.append(m.group(0)); return f"\x00{len(keep)-1}\x00"
    h = re.sub(r"<script.*?</script>|<svg.*?</svg>", stash, h, flags=re.S)
    h = re.sub(r"<title>(.*?)</title>", lambda m: "<title>" + RW.get(m.group(1), m.group(1)) + "</title>", h)
    h = re.sub(r'\b(alt|title|aria-label|placeholder|data-success|content)="([^"]*)"', tr_attr, h)
    h = re.sub(r">([^<>\x00]+)<", tr_text, h)
    h = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], h)
    h = h.replace('<html lang="en">', '<html lang="rw">')
    # all assets resolve from the site root; page links stay inside rw/
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">', 1)
    pages = "|".join(re.escape(p) for p in PAGES)
    h = re.sub(rf'href="((?:{pages})(?:#[^"]*)?)"', r'href="rw/\1"', h)
    h = re.sub(r'href="#([^"]*)"', rf'href="rw/{name}#\1"', h)
    # language switch back to English
    h = h.replace(f'href="rw/rw/{name}" lang="rw" hreflang="rw">Kinyarwanda', f'href="{name}" lang="en" hreflang="en">English')
    h = h.replace(f'href="rw/{name}" lang="rw" hreflang="rw">Kinyarwanda', f'href="{name}" lang="en" hreflang="en">English')
    for f, w in [("Kinyarwanda", "Ikinyarwanda"), ("English", "Icyongereza"), ("French", "Igifaransa")]:
        h = re.sub(rf'(Charter-{f}\.pdf">)[^<]+<', rf'\g<1>{w}<', h)
    (OUT / "rw" / name).write_text(h)
print("rw pages:", sorted(PAGES))
for t in sorted(missing): print("  untranslated:", repr(t))
