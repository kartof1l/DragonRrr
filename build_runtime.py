import os, sys, io, shutil, subprocess, urllib.request, zipfile
BASE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.basename(BASE)
VER  = sys.argv[1] if len(sys.argv) > 1 else "1.0"
PYV  = "3.12.8"
URL  = "https://www.python.org/ftp/python/%s/python-%s-embed-amd64.zip" % (PYV, PYV)

rel = os.path.join(BASE, "release")
if not os.path.isdir(rel): os.makedirs(rel)
out = os.path.join(rel, GAME + "-" + VER + "-noinstall")
cache = os.path.join(BASE, "runtime_cache")
if not os.path.isdir(cache): os.makedirs(cache)
zp = os.path.join(cache, "py-embed-%s.zip" % PYV)

if not os.path.isfile(zp):
    print("[..] downloading signed Python embeddable " + PYV)
    urllib.request.urlretrieve(URL, zp)
print("[OK] runtime archive: %.1f MB" % (os.path.getsize(zp)/1048576.0))

if os.path.isdir(out): shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
rt = os.path.join(out, "runtime")
os.makedirs(rt)
with zipfile.ZipFile(zp) as z: z.extractall(rt)
print("[OK] runtime extracted")

pth = os.path.join(rt, "python312._pth")
io.open(pth, "w", encoding="utf-8", newline="\n").write(
    "python312.zip\n.\nLib\\site-packages\nimport site\n")
sp = os.path.join(rt, "Lib", "site-packages")
os.makedirs(sp, exist_ok=True)

r = subprocess.call([sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                     "--only-binary=:all:", "--upgrade", "--target", sp, "vosk", "websockets"])
if r != 0:
    print("[FATAL] pip install into runtime failed"); sys.exit(2)
print("[OK] vosk + websockets installed into runtime")

def cp(src, dst):
    if not os.path.exists(src): return 0
    if os.path.isdir(src):
        n = 0
        for root, _, files in os.walk(src):
            r2 = os.path.relpath(root, src)
            o = os.path.join(dst, r2) if r2 != "." else dst
            if not os.path.isdir(o): os.makedirs(o)
            for f in files:
                shutil.copyfile(os.path.join(root, f), os.path.join(o, f)); n += 1
        return n
    d = os.path.dirname(dst)
    if not os.path.isdir(d): os.makedirs(d)
    shutil.copyfile(src, dst); return 1

for f in ("launcher.py", "icon.ico", "Fix.bat", "BackupData.bat", "Antivirus.bat", "therapy_data.json"):
    cp(os.path.join(BASE, f), os.path.join(out, f))
nw = cp(os.path.join(BASE, "web"), os.path.join(out, "web"))
nm = cp(os.path.join(BASE, "models"), os.path.join(out, "models"))
print("[OK] game copied: web=%d models=%d" % (nw, nm))

bat = (
 "@echo off\r\n"
 "title " + GAME + "\r\n"
 "cd /d \"%~dp0\"\r\n"
 "echo ============================================\r\n"
 "echo   " + GAME + "\r\n"
 "echo   Do not close this window while playing.\r\n"
 "echo ============================================\r\n"
 "echo.\r\n"
 "\"runtime\\python.exe\" launcher.py\r\n"
 "echo.\r\n"
 "echo Server stopped.\r\n"
 "pause\r\n"
)
io.open(os.path.join(out, "Play.bat"), "w", encoding="ascii", newline="").write(bat)

txt = (
 "\u041a\u0410\u041a \u0417\u0410\u041f\u0423\u0421\u041a\u0410\u0422\u042c\r\n\r\n"
 "1. \u0420\u0430\u0441\u043f\u0430\u043a\u0443\u0439 \u043f\u0430\u043f\u043a\u0443 \u0446\u0435\u043b\u0438\u043a\u043e\u043c \u0432 C:\\Games\r\n"
 "   (\u043f\u0443\u0442\u044c \u0431\u0435\u0437 \u0440\u0443\u0441\u0441\u043a\u0438\u0445 \u0431\u0443\u043a\u0432 \u2014 \u044d\u0442\u043e \u0432\u0430\u0436\u043d\u043e \u0434\u043b\u044f \u0440\u0430\u0441\u043f\u043e\u0437\u043d\u0430\u0432\u0430\u043d\u0438\u044f \u0440\u0435\u0447\u0438).\r\n"
 "2. \u0417\u0430\u043f\u0443\u0441\u0442\u0438 Play.bat \u0434\u0432\u043e\u0439\u043d\u044b\u043c \u043a\u043b\u0438\u043a\u043e\u043c.\r\n"
 "3. \u0418\u0433\u0440\u0430 \u043e\u0442\u043a\u0440\u043e\u0435\u0442\u0441\u044f \u0432 \u0431\u0440\u0430\u0443\u0437\u0435\u0440\u0435 \u0441\u0430\u043c\u0430.\r\n"
 "4. \u0427\u0451\u0440\u043d\u043e\u0435 \u043e\u043a\u043d\u043e \u043d\u0435 \u0437\u0430\u043a\u0440\u044b\u0432\u0430\u0439, \u043f\u043e\u043a\u0430 \u0438\u0433\u0440\u0430\u0435\u0442\u0435.\r\n\r\n"
 "\u041f\u043e\u0447\u0435\u043c\u0443 \u0442\u0443\u0442 \u043d\u0435\u0442 .exe:\r\n"
 "\u0430\u043d\u0442\u0438\u0432\u0438\u0440\u0443\u0441\u044b \u0443\u0434\u0430\u043b\u044f\u044e\u0442 \u0441\u0430\u043c\u043e\u0434\u0435\u043b\u044c\u043d\u044b\u0435 exe. "
 "\u0417\u0434\u0435\u0441\u044c \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u0443\u0435\u0442\u0441\u044f \u043e\u0444\u0438\u0446\u0438\u0430\u043b\u044c\u043d\u044b\u0439 \u043f\u043e\u0434\u043f\u0438\u0441\u0430\u043d\u043d\u044b\u0439 Python "
 "\u0438\u0437 \u043f\u0430\u043f\u043a\u0438 runtime, \u0435\u0433\u043e \u0430\u043d\u0442\u0438\u0432\u0438\u0440\u0443\u0441 \u043d\u0435 \u0442\u0440\u043e\u0433\u0430\u0435\u0442.\r\n\r\n"
 "\u0423\u0441\u0442\u0430\u043d\u0430\u0432\u043b\u0438\u0432\u0430\u0442\u044c Python \u043d\u0435 \u043d\u0443\u0436\u043d\u043e, \u0438\u043d\u0442\u0435\u0440\u043d\u0435\u0442 \u043d\u0435 \u043d\u0443\u0436\u0435\u043d, "
 "\u043f\u0440\u0430\u0432\u0430 \u0430\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u043e\u0440\u0430 \u043d\u0435 \u043d\u0443\u0436\u043d\u044b.\r\n\r\n"
 "\u0415\u0441\u043b\u0438 \u0447\u0442\u043e-\u0442\u043e \u043d\u0435 \u0442\u0430\u043a:\r\n"
 "  Fix.bat        \u2014 \u043f\u043e\u0447\u0438\u043d\u0438\u0442\u044c \u043f\u0443\u0442\u044c \u0438 \u043c\u043e\u0434\u0435\u043b\u044c\r\n"
 "  BackupData.bat \u2014 \u0441\u043f\u0430\u0441\u0442\u0438 \u0441\u043b\u043e\u0432\u0430 \u0438 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438\r\n"
 "  Antivirus.bat  \u2014 \u0438\u0441\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u044f \u0438 \u0432\u043e\u0437\u0432\u0440\u0430\u0442 \u0438\u0437 \u043a\u0430\u0440\u0430\u043d\u0442\u0438\u043d\u0430\r\n"
 "  launcher.log   \u2014 \u043f\u043e\u0434\u0440\u043e\u0431\u043d\u043e\u0441\u0442\u0438 \u0437\u0430\u043f\u0443\u0441\u043a\u0430\r\n"
)
io.open(os.path.join(out, "README_RU.txt"), "w", encoding="utf-8", newline="").write(txt)

zpath = os.path.join(rel, GAME + "-" + VER + "-noinstall.zip")
if os.path.isfile(zpath): os.remove(zpath)
shutil.make_archive(os.path.join(rel, GAME + "-" + VER + "-noinstall"), "zip", rel, os.path.basename(out))
print("[OK] package: %s  %.1f MB" % (zpath, os.path.getsize(zpath)/1048576.0))