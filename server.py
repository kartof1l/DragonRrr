# server.py - DragonRrr: static HTTP + Vosk WebSocket (self-healing deps)
import os, sys, json, asyncio, threading, traceback, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
LOGFILE = os.path.join(BASE, "server.log")
_logf = open(LOGFILE, "w", encoding="utf-8")

def log(msg):
    line = str(msg)
    try: print(line)
    except Exception: pass
    _logf.write(line + "\n"); _logf.flush()

log("=" * 60)
log("DragonRrr server starting")
log("Base dir   : " + BASE)
log("Python     : " + sys.version.split()[0])
log("Interpreter: " + sys.executable)

def have_pip():
    try:
        r = subprocess.run([sys.executable, "-m", "pip", "--version"],
                           capture_output=True, timeout=60)
        return r.returncode == 0
    except Exception:
        return False

def bootstrap_pip():
    log("[..] no pip in this interpreter, trying ensurepip")
    for args in ([sys.executable, "-m", "ensurepip", "--upgrade", "--user"],
                 [sys.executable, "-m", "ensurepip", "--upgrade"]):
        try: subprocess.call(args)
        except Exception as e: log("[!] ensurepip failed: %r" % (e,))
        if have_pip():
            log("[OK] pip bootstrapped"); return True
    return False

def ensure(pkg, mod=None):
    mod = mod or pkg
    try:
        __import__(mod); return True
    except Exception:
        pass
    if not have_pip():
        if not bootstrap_pip():
            log("[FATAL] this interpreter has no pip and ensurepip failed:")
            log("        " + sys.executable)
            log("Use Play.bat - it picks the Windows Python, not msys/git python.")
            return False
    for args in ([sys.executable, "-m", "pip", "install", pkg],
                 [sys.executable, "-m", "pip", "install", "--user", pkg]):
        log("[..] " + " ".join(args[1:]))
        try: subprocess.call(args)
        except Exception as e: log("[!] pip call failed: %r" % (e,))
        try:
            __import__(mod); log("[OK] " + mod + " imported"); return True
        except Exception:
            continue
    return False

if not ensure("vosk"):
    log("[FATAL] cannot import vosk under " + sys.executable)
    log("sys.path = " + repr(sys.path))
    input("Press Enter to exit..."); sys.exit(3)

if not ensure("websockets"):
    log("[FATAL] cannot import websockets under " + sys.executable)
    input("Press Enter to exit..."); sys.exit(4)

import vosk, websockets
log("[OK] vosk " + str(getattr(vosk, "__version__", "?")) +
    ", websockets " + str(getattr(websockets, "__version__", "?")))

# ---- find model ----
def find_model():
    roots = []
    mdir = os.path.join(BASE, "models")
    if os.path.isdir(mdir):
        for sub in sorted(os.listdir(mdir)):
            p = os.path.join(mdir, sub)
            if os.path.isdir(p): roots.append(p)
        roots.append(mdir)
    for name in ("vosk-model-small-ru-0.22","vosk-model-ru-0.42","model","vosk-model"):
        roots.append(os.path.join(BASE, name))
    for r in roots:
        if os.path.isfile(os.path.join(r, "am", "final.mdl")) or os.path.isfile(os.path.join(r, "final.mdl")):
            return r
    for r in roots:
        if not os.path.isdir(r): continue
        try: subs = os.listdir(r)
        except Exception: continue
        for sub in subs:
            p = os.path.join(r, sub)
            if os.path.isdir(p) and os.path.isfile(os.path.join(p, "am", "final.mdl")):
                return p
    return None

model_path = find_model()
if not model_path:
    log("[FATAL] Vosk model not found")
    log("Expected: <game>\\models\\vosk-model-small-ru-0.22\\am\\final.mdl")
    log("Download: https://alphacephei.com/vosk/models")
    input("Press Enter to exit..."); sys.exit(5)

log("[OK] Model dir: " + model_path)
log("[..] Loading model (5-20 sec)...")
try:
    vosk.SetLogLevel(-1)
    model = vosk.Model(model_path)
    log("[OK] Model loaded")
except Exception as e:
    log("[FATAL] Model load failed: %r" % (e,))
    log("If error mentions DLL / VCRUNTIME: install Visual C++ Redistributable 2015-2022 x64")
    traceback.print_exc(file=_logf)
    input("Press Enter to exit..."); sys.exit(6)

# ---- static HTTP ----
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=BASE, **kw)
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Cache-Control", "no-store"); super().end_headers()

def http_main():
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
        log("[OK] HTTP  http://localhost:8765/")
        srv.serve_forever()
    except OSError as e:
        log("[FATAL] HTTP bind failed (port 8765 busy?): %r" % (e,))

threading.Thread(target=http_main, daemon=True).start()

# ---- websocket + vosk ----
async def ws_handler(websocket, path=None):
    log("[WS+] client connected")
    rec = vosk.KaldiRecognizer(model, 16000); rec.SetWords(True)
    try:
        await websocket.send(json.dumps({"status":"ready","sample_rate":16000}))
        async for message in websocket:
            if isinstance(message, str):
                try: cmd = json.loads(message)
                except Exception: continue
                if cmd.get("action") == "reset":
                    rec = vosk.KaldiRecognizer(model, 16000); rec.SetWords(True)
                    await websocket.send(json.dumps({"status":"reset"}))
                elif cmd.get("action") == "final":
                    await websocket.send(json.dumps({"final": json.loads(rec.FinalResult())}))
                    rec = vosk.KaldiRecognizer(model, 16000); rec.SetWords(True)
            else:
                if rec.AcceptWaveform(message):
                    res = json.loads(rec.Result())
                    if res.get("text","").strip():
                        log("[WS] final: " + res["text"])
                        await websocket.send(json.dumps({"final": res}))
                else:
                    par = json.loads(rec.PartialResult()).get("partial","")
                    if par.strip():
                        await websocket.send(json.dumps({"partial":{"partial":par}}))
    except Exception as e:
        log("[WS!] " + repr(e))
    finally:
        log("[WS-] client disconnected")

async def ws_main():
    try:
        async with websockets.serve(ws_handler, "127.0.0.1", 8766, max_size=20*1024*1024):
            log("[OK] WS     ws://localhost:8766/")
            log("")
            log("READY. Open http://localhost:8765/ and keep this window open.")
            log("")
            await asyncio.Future()
    except OSError as e:
        log("[FATAL] WS bind failed (port 8766 busy?): %r" % (e,))
        input("Press Enter to exit...")

try:
    asyncio.run(ws_main())
except KeyboardInterrupt:
    log("[OK] stopped by user")
except Exception as e:
    log("[FATAL] " + repr(e)); traceback.print_exc(file=_logf)
    input("Press Enter to exit...")