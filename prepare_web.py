import os, io, shutil, sys
BASE = os.path.dirname(os.path.abspath(__file__))
WEB  = os.path.join(BASE, "web")
src  = os.path.join(BASE, "index.html")
t = ""
try: t = io.open(src, "r", encoding="utf-8", errors="replace").read()
except Exception: pass
if not ("makeCore" in t and "applyLocale" in t and "startVeil" in t and len(t) > 50000):
    print("[FATAL] index.html is not the working build - run: py -3 game_source.py")
    sys.exit(2)
if not os.path.isdir(WEB): os.makedirs(WEB)
io.open(os.path.join(WEB, "index.html"), "w", encoding="utf-8", newline="\n").write(t)
sa, da = os.path.join(BASE, "assets"), os.path.join(WEB, "assets")
n = 0
if os.path.isdir(sa):
    if not os.path.isdir(da): os.makedirs(da)
    for fn in os.listdir(sa):
        if fn.lower().endswith((".mp3", ".wav", ".ogg", ".m4a")):
            shutil.copyfile(os.path.join(sa, fn), os.path.join(da, fn)); n += 1
print("[OK] web/index.html (%d bytes), assets %d" % (len(t), n))