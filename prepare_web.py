import os, io, re, shutil, sys
BASE = os.path.dirname(os.path.abspath(__file__))
WEB  = os.path.join(BASE, "web")
GOOD = "\u0422\u043e\u043f\u043b\u0438\u0432\u043e"          # "Toplivo" in Cyrillic

def read(p):
    try:
        with io.open(p, "r", encoding="utf-8", errors="replace") as f: return f.read()
    except Exception: return ""

cands = ["index.html", "index.old.html", "index.prev.html", "index.html.bak", "index.backup.html"]
best, name = "", ""
for c in cands:
    t = read(os.path.join(BASE, c))
    if t and GOOD in t and "makeCore" in t and "Vosk" in t:
        if len(t) > len(best): best, name = t, c
if not best:
    print("[FATAL] no healthy index.html found. Run:  py -3 build_game.py  first.")
    sys.exit(2)
print("[OK] game source: " + name + " (%d bytes)" % len(best))

html = best
def sub_once(src, old, new, tag):
    if old in src:
        print("[OK] patch " + tag)
        return src.replace(old, new, 1)
    print("[--] skip " + tag + " (pattern not found)")
    return src

# dynamic WS endpoint + config discovery
inject = (
'"use strict";\n'
'var WS_URL=(location.protocol==="file:")?"ws://127.0.0.1:8766/":("ws://"+location.hostname+":8766/");\n'
'try{fetch("config.json",{cache:"no-store"}).then(function(r){return r.ok?r.json():null;})\n'
' .then(function(c){if(c&&c.wsPort)WS_URL="ws://"+location.hostname+":"+c.wsPort+"/";}).catch(function(){});}catch(e){}\n'
)
html = sub_once(html, '"use strict";\n', inject, "ws-config")
html = sub_once(html, '"ws://localhost:8766/"', "WS_URL", "ws-url")
html = sub_once(html, 'var L={\n', 'var L={\nnoModel:"\\u041c\\u043e\\u0434\\u0435\\u043b\\u044c \\u0440\\u0430\\u0441\\u043f\\u043e\\u0437\\u043d\\u0430\\u0432\\u0430\\u043d\\u0438\\u044f \\u043d\\u0435 \\u043d\\u0430\\u0439\\u0434\\u0435\\u043d\\u0430 \\u2014 \\u0436\\u043c\\u0438 \\u00ab\\u0412\\u0440\\u0443\\u0447\\u043d\\u0443\\u044e\\u00bb",\n', "L.noModel")
html = sub_once(html,
  'if(d.status==="ready"){self.ready=true;fin(true);return;}',
  'if(d.status==="no_model"){self.noModel=true;self.ready=false;fin(false);return;}'
  'if(d.status==="ready"){self.ready=true;fin(true);return;}', "no_model status")
html = sub_once(html,
  'if(!ok){toast(L.noServer,"bad");showManual();return false;}',
  'if(!ok){toast(self.noModel?(L.noModel||L.noServer):L.noServer,"bad");showManual();return false;}', "no_model toast")

if not os.path.isdir(WEB): os.makedirs(WEB)
with io.open(os.path.join(WEB, "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

src_assets = os.path.join(BASE, "assets")
dst_assets = os.path.join(WEB, "assets")
if os.path.isdir(src_assets):
    if not os.path.isdir(dst_assets): os.makedirs(dst_assets)
    n = 0
    for fn in os.listdir(src_assets):
        if fn.lower().endswith((".mp3", ".wav", ".ogg", ".m4a")):
            shutil.copyfile(os.path.join(src_assets, fn), os.path.join(dst_assets, fn)); n += 1
    print("[OK] assets copied: %d" % n)
print("[OK] web/index.html ready (%d bytes)" % os.path.getsize(os.path.join(WEB, "index.html")))