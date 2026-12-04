import os, io, re, sys, shutil, subprocess, zipfile
BASE = os.path.dirname(os.path.abspath(__file__))
def run(a):
    print("[..] " + " ".join(str(x) for x in a))
    return subprocess.call([str(x) for x in a])

ver = "1.1"
vf = os.path.join(BASE, "VERSION")
if os.path.isfile(vf):
    s = io.open(vf, encoding="utf-8").read().strip()
    if s: ver = s
if len(sys.argv) > 1 and sys.argv[1].strip(): ver = sys.argv[1].strip()
io.open(vf, "w", encoding="utf-8", newline="\n").write(ver + "\n")
print("[OK] release version " + ver)

if run([sys.executable, os.path.join(BASE, "game_source.py")]) != 0:
    print("[FATAL] game_source.py"); sys.exit(2)

lp = os.path.join(BASE, "launcher.py")
s = io.open(lp, encoding="utf-8").read()
if re.search(r"^VER\s*=", s, re.M):
    s = re.sub(r"^VER\s*=.*$", 'VER = "%s"' % ver, s, count=1, flags=re.M)
else:
    a = 'MODEL_URL = "https://alphacephei.com/vosk/models/vosk-model-small-ru-0.22.zip"'
    s = s.replace(a, a + '\nVER = "%s"' % ver, 1) if a in s else ('VER = "%s"\n' % ver + s)
if 'v"+VER' not in s:
    o = 'text=T["run"], fill=COOL'
    n = 'text=T["run"]+"  \\u00b7  v"+VER, fill=COOL'
    if o in s:
        s = s.replace(o, n, 1); print("[OK] launcher panel shows version")
io.open(lp, "w", encoding="utf-8", newline="\n").write(s)

if run([sys.executable, os.path.join(BASE, "build_exe.py")]) != 0:
    print("[FATAL] build_exe.py"); sys.exit(3)

APP  = os.path.join(BASE, "dist", "DragonRrr")
EXE  = os.path.join(APP, "DragonRrr.exe")
GAME = os.path.join(APP, "web", "index.html")
if not os.path.isfile(EXE):
    print("[FATAL] exe missing"); sys.exit(4)
g = io.open(GAME, encoding="utf-8", errors="replace").read()
if not ("makeCore" in g and "applyLocale" in g and "startVeil" in g and len(g) > 50000):
    print("[FATAL] game inside app is not the working build"); sys.exit(5)
print("[OK] game inside app: %d bytes" % len(g))

model = None
mp = os.path.join(APP, "models")
if os.path.isdir(mp):
    for root, dirs, files in os.walk(mp):
        if "final.mdl" in files: model = os.path.join(root, "final.mdl"); break
if not model:
    print("[FATAL] Vosk model missing inside app"); sys.exit(6)
print("[OK] Vosk model inside app")

ap = os.path.join(APP, "web", "assets")
snd = sorted(os.listdir(ap)) if os.path.isdir(ap) else []
snd = [f for f in snd if f.lower().endswith((".mp3", ".wav", ".ogg", ".m4a"))]
print("[OK] sounds inside app: %d" % len(snd))
low = [f.lower() for f in snd]
print(("[OK] win.mp3 present" if "win.mp3" in low
       else "[OK] win.wav fallback present" if "win.wav" in low
       else "[WARN] no victory sound file"))
print(("[OK] girl rescue voice: girl.mp3" if "girl.mp3" in low
       else "[OK] girl rescue voice: free_girl.mp3" if "free_girl.mp3" in low
       else "[WARN] no girl rescue voice"))

R = [
 "\u0414\u0420\u0410\u041a\u041e\u041d\u0427\u0418\u041a \u0420\u0420\u0420",
 "\u0420\u0430\u0441\u043f\u0430\u043a\u0443\u0439 \u043f\u0430\u043f\u043a\u0443 \u0446\u0435\u043b\u0438\u043a\u043e\u043c \u0438 \u0437\u0430\u043f\u0443\u0441\u0442\u0438 DragonRrr.exe",
 "\u0418\u0433\u0440\u0430 \u043e\u0442\u043a\u0440\u043e\u0435\u0442\u0441\u044f \u0432 \u0431\u0440\u0430\u0443\u0437\u0435\u0440\u0435 \u0441\u0430\u043c\u0430. \u041e\u043a\u043d\u043e \u043b\u0430\u0443\u043d\u0447\u0435\u0440\u0430 \u043d\u0435 \u0437\u0430\u043a\u0440\u044b\u0432\u0430\u0439.",
 "\u0417\u0430\u0436\u043c\u0438 \u041b\u041a\u041c \u0438\u043b\u0438 R \u2014 \u043e\u0433\u043e\u043d\u044c. \u0420\u044b\u0447\u0438 \u00ab\u0420\u0440\u0440\u0440\u0440\u00bb \u2014 \u0442\u043e\u0436\u0435 \u043e\u0433\u043e\u043d\u044c.",
 "\u041f\u0440\u043e\u0431\u0435\u043b \u2014 \u0441\u043b\u0443\u0448\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e. \u00ab\u0412\u0440\u0443\u0447\u043d\u0443\u044e\u00bb \u2014 \u0437\u0430\u0441\u0447\u0438\u0442\u0430\u0442\u044c \u0432\u0437\u0440\u043e\u0441\u043b\u043e\u043c\u0443.",
 "\u0418\u043d\u0442\u0435\u0440\u043d\u0435\u0442 \u0438 \u043f\u0440\u0430\u0432\u0430 \u0430\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u043e\u0440\u0430 \u043d\u0435 \u043d\u0443\u0436\u043d\u044b.",
]
io.open(os.path.join(APP, "version.txt"), "w", encoding="utf-8", newline="\n").write(ver + "\n")
txt = R[0] + "  v" + ver + "\r\n\r\n" + "\r\n".join(R[1:]) + "\r\n\r\n"
txt += ("Sounds: assets/win.mp3 = victory, assets/correct.mp3 = word accepted,\r\n"
        "assets/help_*.mp3 = frozen friend cry, assets/free_*.mp3 (or girl.mp3) = rescued voice.\r\n"
        "Missing files fall back to built-in synthesized sounds.\r\n\r\n"
        "Windows SmartScreen: More info -> Run anyway (unsigned build, source is public).\r\n")
io.open(os.path.join(APP, "README.txt"), "w", encoding="utf-8", newline="\n").write(txt)

REL = os.path.join(BASE, "release")
if not os.path.isdir(REL): os.makedirs(REL)
name = "DragonRrr-%s-portable" % ver
zp = os.path.join(REL, name + ".zip")
if os.path.isfile(zp): os.remove(zp)
shutil.make_archive(os.path.join(REL, name), "zip", os.path.dirname(APP), "DragonRrr")
root = os.path.join(BASE, "DragonRrr-portable.zip")
shutil.copyfile(zp, root)
print("[OK] %s  %.1f MB" % (zp, os.path.getsize(zp) / 1048576.0))

ok = True
with zipfile.ZipFile(zp) as z:
    names = z.namelist()
    for need in ("DragonRrr/DragonRrr.exe", "DragonRrr/web/index.html", "DragonRrr/README.txt"):
        good = need in names
        ok = ok and good
        print(("[OK] " if good else "[!!] MISSING ") + need)
    mdl = any("final.mdl" in x for x in names)
    ok = ok and mdl
    print(("[OK] " if mdl else "[!!] MISSING ") + "Vosk model")
    zs = [x for x in names if x.startswith("DragonRrr/web/assets/") and x.lower().endswith((".mp3", ".wav", ".ogg"))]
    print("[OK] sounds in zip: %d" % len(zs))
    zg = z.read("DragonRrr/web/index.html").decode("utf-8", "replace")
    healthy = "makeCore" in zg and "applyLocale" in zg and "startVeil" in zg and len(zg) > 50000
    ok = ok and healthy
    print(("[OK] " if healthy else "[!!] BROKEN ") + "game inside zip (%d bytes)" % len(zg))
    print("[OK] files in zip: %d" % len(names))
if not ok:
    print("[FATAL] package verification failed"); sys.exit(7)

notes = "# DragonRrr " + ver + "\n\n"
notes += R[0] + " \u2014 " + R[1] + "\n\n"
notes += "## What's new\n\n"
notes += "- Victory plays `assets/win.mp3`; a generated `win.wav` fanfare is used when the file is absent.\n"
notes += "- Every rescued friend now speaks, including the girl (`free_girl.mp3` or `girl.mp3`).\n"
notes += "- Sound cabinet lists every role with a test button and a re-read button.\n"
notes += "- Victory confetti, and a guard that prevents a level from being skipped.\n"
notes += "- Launcher panel shows the build version.\n\n"
notes += "## Install\n\n"
notes += "1. Download `DragonRrr-" + ver + "-portable.zip`.\n"
notes += "2. Unzip the whole folder (do not move the exe out of it).\n"
notes += "3. Run `DragonRrr.exe` - the game opens in your browser by itself.\n"
notes += "4. Keep the small launcher window open while playing.\n\n"
notes += "No Python, no internet, no administrator rights. Microphone required.\n\n"
notes += "## Controls\n\n"
notes += "| Action | Input |\n| --- | --- |\n"
notes += "| Fire breath | hold left mouse on the scene, hold `R`, or roll `Rrrrr` into the mic |\n"
notes += "| Say the word | `Space` (hold = push-to-talk, tap = toggle) or the pink button |\n"
notes += "| Therapist confirm | manual button |\n"
notes += "| Mute everything | speaker button, top right |\n\n"
notes += "Unsigned build: Windows SmartScreen -> More info -> Run anyway. Source is in this repo.\n"
io.open(os.path.join(BASE, "RELEASE_NOTES.md"), "w", encoding="utf-8", newline="\n").write(notes)
print("[OK] RELEASE_NOTES.md")
print("")
print("RELEASE READY  v" + ver)
print("share this file: " + zp)