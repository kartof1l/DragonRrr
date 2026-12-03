import os, sys, urllib.request, zipfile
BASE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(BASE, "models")
URL = "https://alphacephei.com/vosk/models/vosk-model-small-ru-0.22.zip"
if not os.path.isdir(M): os.makedirs(M)
zp = os.path.join(M, "model.zip")
def hook(a, b, c):
    if c > 0:
        p = min(100, int(a*b*100/c))
        sys.stdout.write("\r[dl] %d%%" % p); sys.stdout.flush()
print("[..] downloading Vosk ru model (~40 MB)")
urllib.request.urlretrieve(URL, zp, hook)
print("\n[..] extracting")
with zipfile.ZipFile(zp) as z: z.extractall(M)
os.remove(zp)
print("[OK] model ready in models/")