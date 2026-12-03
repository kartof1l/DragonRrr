import os, io, re, sys, shutil, subprocess
BASE = os.path.dirname(os.path.abspath(__file__))
WEB  = os.path.join(BASE, "web")
GOOD = "\u0422\u043e\u043f\u043b\u0438\u0432\u043e"

def read(p):
    try:
        with io.open(p, "r", encoding="utf-8", errors="replace") as f: return f.read()
    except Exception: return ""

def healthy(t):
    return bool(t) and GOOD in t and "makeCore" in t and "Vosk" in t and len(t) > 40000

src = os.path.join(BASE, "index.html")
html = read(src)
if not healthy(html):
    b = os.path.join(BASE, "build_game.py")
    if os.path.isfile(b):
        print("[..] index.html unhealthy -> rebuilding from build_game.py")
        subprocess.call([sys.executable, b])
        html = read(src)
if not healthy(html):
    print("[FATAL] index.html is not the working build. Run: py -3 build_game.py")
    sys.exit(2)
print("[OK] game source: index.html (%d bytes)" % len(html))

html = re.sub(r"<!--DRX_SHIM-->.*?<!--/DRX_SHIM-->", "", html, flags=re.S)

SHIM = """<!--DRX_SHIM-->
<script>
(function(){
  var P=8766, H=location.hostname||"127.0.0.1";
  try{
    var x=new XMLHttpRequest();
    x.open("GET","config.json",false); x.send(null);
    if(x.status>=200&&x.status<300){var c=JSON.parse(x.responseText); if(c&&c.wsPort)P=c.wsPort;}
  }catch(e){}
  var N=window.WebSocket;
  function W(u,p){
    var s=String(u);
    if(s.indexOf("ws://")===0||s.indexOf("wss://")===0){s="ws://"+H+":"+P+"/";}
    return (p===undefined)?new N(s):new N(s,p);
  }
  W.prototype=N.prototype; W.CONNECTING=0; W.OPEN=1; W.CLOSING=2; W.CLOSED=3;
  window.WebSocket=W;
})();
window.addEventListener("error",function(ev){
  try{
    var d=document.getElementById("__drxerr");
    if(!d){
      d=document.createElement("div"); d.id="__drxerr";
      d.style.cssText="position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;"+
        "background:#2a0d02;color:#ffd7c2;border:1px solid #ff5a5a;border-radius:12px;"+
        "padding:12px 14px;font:12px/1.5 Consolas,monospace;white-space:pre-wrap;"+
        "max-height:42vh;overflow:auto";
      (document.body||document.documentElement).appendChild(d);
    }
    d.textContent="JS ERROR: "+(ev.message||"")+"\\n"+(ev.filename||"")+":"+(ev.lineno||0)+
      "\\n"+((ev.error&&ev.error.stack)||"");
  }catch(e){}
});
</script>
<!--/DRX_SHIM-->
"""

if "</head>" in html:
    html = html.replace("</head>", SHIM + "</head>", 1)
else:
    html = SHIM + html
print("[OK] shim injected (ports + error overlay), game code untouched")

if not os.path.isdir(WEB): os.makedirs(WEB)
with io.open(os.path.join(WEB, "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

sa, da = os.path.join(BASE, "assets"), os.path.join(WEB, "assets")
if os.path.isdir(sa):
    if not os.path.isdir(da): os.makedirs(da)
    n = 0
    for fn in os.listdir(sa):
        if fn.lower().endswith((".mp3", ".wav", ".ogg", ".m4a")):
            shutil.copyfile(os.path.join(sa, fn), os.path.join(da, fn)); n += 1
    print("[OK] assets copied: %d" % n)
print("[OK] web/index.html ready (%d bytes)" % os.path.getsize(os.path.join(WEB, "index.html")))