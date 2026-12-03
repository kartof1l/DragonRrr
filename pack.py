import os, sys, zipfile, shutil
BASE = os.path.dirname(os.path.abspath(__file__))
APP  = os.path.join(BASE, "dist", "DragonRrr")
EXE  = os.path.join(APP, "DragonRrr.exe")
GAME = os.path.join(APP, "web", "index.html")

if not os.path.isfile(EXE):
    print("[FATAL] no exe - run Build.bat first"); sys.exit(2)

g = ""
try:
    with open(GAME, "r", encoding="utf-8", errors="replace") as f: g = f.read()
except Exception: pass
if not ("makeCore" in g and "applyLocale" in g and "startVeil" in g and len(g) > 50000):
    print("[FATAL] dist/DragonRrr/web/index.html is NOT the working game")
    print("        run:  py -3 game_source.py   then rebuild")
    sys.exit(3)
print("[OK] game inside app: %d bytes" % len(g))

mdl = None
mp = os.path.join(APP, "models")
if os.path.isdir(mp):
    for root, dirs, files in os.walk(mp):
        if "final.mdl" in files: mdl = os.path.join(root, "final.mdl"); break
print("[OK] Vosk model inside app" if mdl else "[WARN] model missing - speech will fall back to manual button")

ap = os.path.join(APP, "web", "assets")
n = len([f for f in os.listdir(ap) if f.lower().endswith((".mp3",".wav",".ogg"))]) if os.path.isdir(ap) else 0
print("[OK] sounds inside app: %d" % n)

zp = os.path.join(BASE, "DragonRrr-portable.zip")
if os.path.isfile(zp): os.remove(zp)
shutil.make_archive(os.path.join(BASE, "DragonRrr-portable"), "zip", os.path.dirname(APP), "DragonRrr")
print("[OK] %s   %.1f MB" % (zp, os.path.getsize(zp)/1048576.0))

with zipfile.ZipFile(zp) as z:
    names = z.namelist()
    for need in ("DragonRrr/DragonRrr.exe", "DragonRrr/web/index.html"):
        print(("[OK] " if need in names else "[!!] MISSING ") + need)
    print("[OK] model in zip: %s" % any("final.mdl" in x for x in names))
    print("[OK] total files: %d" % len(names))