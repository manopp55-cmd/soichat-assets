#!/usr/bin/env python3
"""Build the Ruam Hansa Naruk soichat profile code from theme.src.css."""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
VER = sys.argv[1] if len(sys.argv) > 1 else "v1"
SONG = "https://wg0gefkffzojthha.public.blob.vercel-storage.com/nextkob/b98d4709-917e-4323-af33-c83a40410ddf-cut-IdWH3S7Lg8bJufNggpSOSD3Cztp69F.mp3"
A = "https://manopp55-cmd.github.io/soichat-assets/ruamhansa"
P = ".profile-wrap:not(#a):not(#b):not(#c)"
SC = "mat-sidenav-container:has(.profile-wrap)"
G = "app-root:has(.profile-wrap):not(:has(soi-edit-profile-text))"

src = (HERE / "theme.src.css").read_text(encoding="utf-8")
src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
src = src.replace("@DRAWERS", (HERE / "_drawers.css").read_text(encoding="utf-8").replace("\n", " "))
for tok, val in (("@SC", SC), ("@P", P), ("@G", G), ("@A", A)):
    src = re.sub(re.escape(tok) + r"\b", lambda m: val, src)

HEXCH = set("0123456789abcdefABCDEF ")
out_chars = []
protect = False
for i, c in enumerate(src):
    if ord(c) < 128:
        out_chars.append("\\000020" if (protect and c == " ") else c); protect = False; continue
    nxt = src[i + 1] if i + 1 < len(src) else ""
    out_chars.append("\\%X" % ord(c) + (" " if nxt in HEXCH or nxt == "\t" else ""))
    protect = nxt == " "
css = "".join(out_chars)
css = re.sub(r"\s*\n\s*", " ", css)
css = re.sub(r" {2,}", " ", css).strip()
css = re.sub(r"\s*([{};])\s*", r"\1", css)
css = css.replace(";}", "}")

# ---- checks ----
errs = []
for bad in (">", "[", "]", "<", "&lt;", "&gt;", "onload", "equiv", "@import", "@layer", "](", "@P", "@SC", "@G", "@A/"):
    if bad in css:
        errs.append("forbidden %r" % bad)
for z in re.findall(r"z-index:\s*(-?\d+)", css):
    if int(z) > 500:
        errs.append("z-index %s" % z)
if css.count("{") != css.count("}"):
    errs.append("brace mismatch %d/%d" % (css.count("{"), css.count("}")))

header = "[tab bg=#FFF6E6 textColor=#B8322A dark_bg=#FFF6E6 dark_textColor=#B8322A]\n[fontstyle='Mali', cursive]\n[fontcolor=#5A3A22]\n\n"
out = header + "[css]\n" + css + "\n[/css]\n\n[audio url=%s height=60]\n" % SONG
try:
    out.encode("ascii")
except UnicodeEncodeError:
    errs.append("non-ascii")
n = len(out.encode())
if n > 131072:
    errs.append("too big %d" % n)
dst = HERE.parent / "code" / ("ruamhansa-%s-profilecode.txt" % VER)
dst.parent.mkdir(exist_ok=True)
dst.write_text(out, encoding="ascii")
(HERE / "built.css").write_text(css, encoding="ascii")
print(dst, n, "bytes", "OK" if not errs else "ERRORS: " + "; ".join(errs))
sys.exit(1 if errs else 0)
