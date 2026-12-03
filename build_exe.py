import os, sys, subprocess, shutil, glob
BASE = os.path.dirname(os.path.abspath(__file__))
def run(a):
    print("[..] " + " ".join(a)); return subprocess.call(a)

def ensure(pkg, mod=None):
    mod = mod or pkg
    try: __import__(mod); return True
    except Exception: pass
    return run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check", pkg]) == 0

if not ensure("pyinstaller", "PyInstaller"):
    print("[FATAL] PyInstaller unavailable"); sys.exit(2)

for s in ("prepare_web.py", "make_icon.py"):
    p = os.path.join(BASE, s)
    if os.path.isfile(p) and run([sys.executable, p]) != 0:
        print("[FATAL] " + s); sys.exit(3)

web = os.path.join(BASE, "web")
if not os.path.isfile(os.path.join(web, "index.html")):
    print("[FATAL] web/index.html missing"); sys.exit(4)

dist = os.path.join(BASE, "dist")
work = os.path.join(BASE, "build")
spec = os.path.join(BASE, "DragonRrr.spec")
for p in (dist, work):
    if os.path.isdir(p): shutil.rmtree(p, ignore_errors=True)
if os.path.isfile(spec): os.remove(spec)

cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
       "--onedir", "--noconsole", "--name", "DragonRrr",
       "--icon", os.path.join(BASE, "icon.ico"),
       "--collect-all", "vosk",
       "--collect-submodules", "websockets",
       "--hidden-import", "_cffi_backend",
       "--hidden-import", "websockets.legacy",
       "--hidden-import", "websockets.legacy.server",
       "--distpath", dist, "--workpath", work, "--specpath", BASE,
       os.path.join(BASE, "launcher.py")]
if run(cmd) != 0:
    print("[FATAL] PyInstaller failed"); sys.exit(5)

app = os.path.join(dist, "DragonRrr")
if not os.path.isdir(app):
    hits = glob.glob(os.path.join(dist, "*", "DragonRrr.exe"))
    if not hits: print("[FATAL] exe not found"); sys.exit(6)
    app = os.path.dirname(hits[0])

def copytree(src, dst):
    if not os.path.isdir(src): return 0
    n = 0
    for root, _, files in os.walk(src):
        rel = os.path.relpath(root, src)
        out = os.path.join(dst, rel) if rel != "." else dst
        if not os.path.isdir(out): os.makedirs(out)
        for f in files:
            shutil.copyfile(os.path.join(root, f), os.path.join(out, f)); n += 1
    return n

nw = copytree(web, os.path.join(app, "web"))
nm = copytree(os.path.join(BASE, "models"), os.path.join(app, "models"))
for extra in ("icon.ico", "LICENSE"):
    p = os.path.join(BASE, extra)
    if os.path.isfile(p): shutil.copyfile(p, os.path.join(app, extra))

readme = os.path.join(app, "README.txt")
with open(readme, "w", encoding="utf-8") as f:
    f.write("DragonRrr - portable\r\n\r\n"
            "1) Double-click DragonRrr.exe\r\n"
            "2) The game opens in your browser by itself\r\n"
            "3) Keep the small launcher window open while playing\r\n\r\n"
            "No Python, no pip, no administrator rights required.\r\n"
            "Everything runs locally on 127.0.0.1 - no internet needed.\r\n\r\n"
            "Controls: hold LEFT MOUSE (or R) = fire breath, say Rrrrr = fire,\r\n"
            "SPACE = listen to the word, manual button = therapist confirm.\r\n\r\n"
            "If Windows SmartScreen appears: More info -> Run anyway\r\n"
            "(the build is unsigned; source code is included in the repo).\r\n")

total = 0
for root, _, files in os.walk(app):
    for f in files: total += os.path.getsize(os.path.join(root, f))
print("[OK] portable app: " + app)
print("[OK] web files %d, model files %d, size %.1f MB" % (nw, nm, total / 1048576.0))
print("[OK] Run it: " + os.path.join(app, "DragonRrr.exe"))