import os, sys, json, asyncio, threading, traceback, subprocess
BASE = os.path.dirname(os.path.abspath(__file__))
WEB  = os.path.join(BASE, "web")
if not os.path.isdir(WEB) or not os.path.isfile(os.path.join(WEB, "index.html")):
    WEB = BASE
LOG = os.path.join(BASE, "server.log")
_lf = open(LOG, "w", encoding="utf-8")
def log(m):
    s = str(m)
    try: print(s)
    except Exception: pass
    _lf.write(s + "\n"); _lf.flush()

log("=" * 58)
log("DragonRrr server")
log("serving : " + WEB)
log("python  : " + sys.executable)

def have_pip():
    try:
        return subprocess.run([sys.executable,"-m","pip","--version"],
                              capture_output=True, timeout=60).returncode == 0
    except Exception: return False

def ensure(pkg):
    try: __import__(pkg); return True
    except Exception: pass
    if not have_pip():
        for a in ([sys.executable,"-m","ensurepip","--upgrade","--user"],
                  [sys.executable,"-m","ensurepip","--upgrade"]):
            try: subprocess.call(a)
            except Exception: pass
            if have_pip(): break
    for a in ([sys.executable,"-m","pip","install",pkg],
              [sys.executable,"-m","pip","install","--user",pkg]):
        try: subprocess.call(a)
        except Exception: pass
        try: __import__(pkg); return True
        except Exception: continue
    return False

if not ensure("vosk"): log("[FATAL] vosk unavailable"); input("Enter to exit..."); sys.exit(3)
if not ensure("websockets"): log("[FATAL] websockets unavailable"); input("Enter to exit..."); sys.exit(4)
import vosk, websockets

def find_model():
    roots = []
    md = os.path.join(BASE, "models")
    if os.path.isdir(md):
        for s in sorted(os.listdir(md)):
            p = os.path.join(md, s)
            if os.path.isdir(p): roots.append(p)
        roots.append(md)
    for r in roots:
        if os.path.isfile(os.path.join(r, "am", "final.mdl")): return r
    return None

mp = find_model()
if not mp: log("[FATAL] Vosk model not found in models/"); input("Enter to exit..."); sys.exit(5)
log("model   : " + mp)
vosk.SetLogLevel(-1)
model = vosk.Model(mp)
log("[OK] model loaded")

try:
    with open(os.path.join(WEB, "config.json"), "w", encoding="utf-8") as f:
        json.dump({"httpPort": 8765, "wsPort": 8766, "engine": "ready"}, f)
except Exception: pass

from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=WEB, **kw)
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Cache-Control", "no-store"); super().end_headers()

def http_main():
    try:
        s = ThreadingHTTPServer(("127.0.0.1", 8765), H)
        log("[OK] http://127.0.0.1:8765/")
        s.serve_forever()
    except OSError as e: log("[FATAL] port 8765 busy: %r" % (e,))
threading.Thread(target=http_main, daemon=True).start()

async def ws_handler(ws, path=None):
    rec = vosk.KaldiRecognizer(model, 16000); rec.SetWords(True)
    log("[WS+] client")
    try:
        await ws.send(json.dumps({"status":"ready","sample_rate":16000}))
        async for msg in ws:
            if isinstance(msg, str):
                try: cmd = json.loads(msg)
                except Exception: continue
                if cmd.get("action") == "reset":
                    rec = vosk.KaldiRecognizer(model, 16000); rec.SetWords(True)
                    await ws.send(json.dumps({"status":"reset"}))
                elif cmd.get("action") == "final":
                    await ws.send(json.dumps({"final": json.loads(rec.FinalResult())}))
                    rec = vosk.KaldiRecognizer(model, 16000); rec.SetWords(True)
            else:
                if rec.AcceptWaveform(msg):
                    r = json.loads(rec.Result())
                    if r.get("text","").strip():
                        log("[WS] " + r["text"])
                        await ws.send(json.dumps({"final": r}))
                else:
                    p = json.loads(rec.PartialResult()).get("partial","")
                    if p.strip(): await ws.send(json.dumps({"partial":{"partial":p}}))
    except Exception as e: log("[WS] %r" % (e,))
    finally: log("[WS-] client")

async def ws_main():
    async with websockets.serve(ws_handler, "127.0.0.1", 8766, max_size=20*1024*1024):
        log("[OK] ws://127.0.0.1:8766/")
        log("READY - keep this window open while playing.")
        await asyncio.Future()

try:
    import webbrowser
    threading.Timer(1.0, lambda: webbrowser.open("http://127.0.0.1:8765/")).start()
    asyncio.run(ws_main())
except KeyboardInterrupt: log("stopped")
except Exception as e:
    log("[FATAL] %r" % (e,)); traceback.print_exc(file=_lf); input("Enter to exit...")