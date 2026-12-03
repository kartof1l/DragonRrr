# restore.py - rollback to the rich build + inject working Vosk / sounds / cabinet
# ASCII-only source: all Cyrillic lives as \uXXXX escapes inside JS, so nothing can be mangled.
import os, re, io, sys, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
def p(n): return os.path.join(BASE, n)

GOOD_WORD = "\u0422\u043e\u043f\u043b\u0438\u0432\u043e"      # Top????
MARKERS = ["drawFriend","drawDragon","Aurora","cabVeil","SFX","makeCore","FRIENDS","drips","ripples","sparkles"]

def read(fn):
    try:
        with io.open(p(fn), "r", encoding="utf-8", errors="replace") as f: return f.read()
    except Exception: return ""

cands = ["index.html.bak","index.prev.html","index.backup.html","index.html"]
best, best_key, report = None, None, []
for fn in cands:
    t = read(fn)
    if not t: report.append("  skip  " + fn + " (missing)"); continue
    good = GOOD_WORD in t
    rich = sum(t.count(m) for m in MARKERS)
    key = (1 if good else 0, rich, len(t))
    report.append("  %-22s cyrillic=%s richness=%-4d size=%d" % (fn, "OK" if good else "BROKEN", rich, len(t)))
    if good and (best_key is None or key > best_key):
        best, best_key, best_name = t, key, fn

if best is None:
    print("[FATAL] no readable backup with proper Cyrillic found")
    print("\n".join(report)); sys.exit(2)

print("[OK] source build: " + best_name)
print("\n".join(report))

cur = read("index.html")
if cur:
    with io.open(p("index.broken.html"), "w", encoding="utf-8", newline="\n") as f: f.write(cur)

html = re.sub(r"<!--DRX_BEGIN-->.*?<!--DRX_END-->", "", best, flags=re.S)

ENH = r"""<!--DRX_BEGIN-->
<script>
(function(){
if(window.__DRX__)return; window.__DRX__=1;
var T={
  say:"\u0421\u043a\u0430\u0437\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e",
  rec:"\u0413\u043e\u0432\u043e\u0440\u0438\u2026",
  listen:"\u0441\u043b\u0443\u0448\u0430\u044e",
  ok:"\u0437\u0430\u0447\u0451\u0442",
  miss:"\u043c\u0438\u043c\u043e",
  growl:"\u0440\u044b\u0447\u0430\u043d\u0438\u0435",
  silence:"\u0442\u0438\u0448\u0438\u043d\u0430",
  nofs:"\u041d\u0435\u0442 \u0441\u0432\u044f\u0437\u0438 \u0441 \u0441\u0435\u0440\u0432\u0435\u0440\u043e\u043c. \u0417\u0430\u043f\u0443\u0441\u0442\u0438 Play.bat",
  micoff:"\u041c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u043d\u0435\u0434\u043e\u0441\u0442\u0443\u043f\u0435\u043d",
  vosk:"Vosk \u0433\u043e\u0442\u043e\u0432",
  cab:"\u041a\u0430\u0431\u0438\u043d\u0435\u0442 \u043b\u043e\u0433\u043e\u043f\u0435\u0434\u0430",
  words:"\u0421\u043b\u043e\u0432\u0430",
  close:"\u0417\u0430\u043a\u0440\u044b\u0442\u044c",
  say2:"\u0421\u043a\u0430\u0436\u0438 \u0446\u0435\u043b\u0438\u043a\u043e\u043c: "
};
function G_(){return window.G||null;}
function say(t,k,v){ try{ if(window.setTranscript) setTranscript(t,k,v); else {var e=document.getElementById('heardTxt'); if(e)e.textContent=t;} }catch(e){} }
function toast_(t,k){ try{ if(window.toast) toast(t,k); }catch(e){} }

/* ---------- 1. silence the online recogniser, keep one path ---------- */
try{
  if(window.Speech){ Speech.supported=false; Speech.blocked=true; Speech.offline=true; Speech.want=false;
    if(Speech.stop)Speech.stop(); Speech.setWant=function(){}; Speech.tick=function(){}; Speech.available=function(){return false;}; }
  if(window.Rec){ Rec.tick=function(){}; }
}catch(e){}

/* ---------- 2. real sound files from assets/ ---------- */
var FILES={success:'success.mp3',boy:'boy.mp3',girl:'girl.mp3',
  help_hatch:'help_hatch.mp3',help_bunny:'help_bunny.mp3',help_kitten:'help_kitten.mp3',
  help_fox:'help_fox.mp3',help_penguin:'help_penguin.mp3',help_girl:'help_girl.mp3'};
var POOL={};
Object.keys(FILES).forEach(function(k){
  var a=new Audio('assets/'+FILES[k]); a.preload='auto'; POOL[k]=a;
});
function fire(k){
  var a=POOL[k]; if(!a)return false;
  try{ var c=a.cloneNode(); c.volume=(window.settings&&settings.sound===false)?0:1; c.play(); return true; }catch(e){ return false; }
}
function roleFile(role){
  if(role==='success'||role==='full')return 'success';
  if(role==='word'||role==='word_boy'||role==='word_girl')return Math.random()<.5?'boy':'girl';
  if(role&&role.indexOf('help_')===0)return role;
  return null;
}
try{
  if(window.SFX){
    var origCue=SFX.cue?SFX.cue.bind(SFX):null;
    SFX.cue=function(role){ var f=roleFile(role); if(f&&fire(f))return; if(origCue)origCue(role); };
    SFX.cueWord=function(){ fire(Math.random()<.5?'boy':'girl'); };
    SFX.cueHelp=function(kind){ fire('help_'+kind); };
    SFX.cueRescue=function(kind){ if(origCue)origCue('rescue'); };
    SFX.play=function(role){ var f=roleFile(role); return f?fire(f):(origCue?(origCue(role),true):false); };
  }
  window.playSound=function(name){ var f=roleFile(name)||name; fire(f); };
}catch(e){}

/* ---------- 3. Vosk over WebSocket, resampled to 16k ---------- */
var V={ws:null,ready:false,ctx:null,src:null,proc:null,stream:null,on:false,fails:0};
function connect(){
  return new Promise(function(res){
    if(V.ws&&V.ready){res(true);return;}
    try{
      var ws=new WebSocket('ws://localhost:8766/'); V.ws=ws; ws.binaryType='arraybuffer';
      var done=false; function fin(v){ if(done)return; done=true; res(v); }
      ws.onmessage=function(ev){
        var d; try{d=JSON.parse(ev.data);}catch(e){return;}
        if(d.status==='ready'){ V.ready=true; fin(true); return; }
        if(d.partial&&d.partial.partial){ say(d.partial.partial,'try',T.listen); return; }
        if(d.final){ var txt=(d.final.text||'').trim(); if(txt) verdict(txt); }
      };
      ws.onerror=function(){ V.ready=false; fin(false); };
      ws.onclose=function(){ V.ready=false; };
      setTimeout(function(){ fin(V.ready); },4000);
    }catch(e){ res(false); }
  });
}
function verdict(txt){
  var g=G_(); if(!g||!g.word)return;
  var target=g.word.w;
  var norm=function(s){return String(s||'').toLowerCase().replace(/\u0451/g,'\u0435').replace(/[^\u0430-\u044fa-z0-9 ]/g,' ').replace(/\s+/g,' ').trim();};
  var n=norm(txt);
  if(/^(.)\1+$/.test(n.replace(/ /g,''))||/\u0440\u0440/.test(n)){ say(txt,'bad',T.growl); return; }
  var best=null;
  try{ if(window.judge) best=judge(txt,target); }catch(e){}
  if(!best) best={ok:n===norm(target),text:n};
  if(best.ok){ V.fails=0; say(best.text||txt,'ok',T.ok);
    try{ if(window.acceptWord)acceptWord(); }catch(e){}
    try{ if(V.ws&&V.ws.readyState===1)V.ws.send(JSON.stringify({action:'reset'})); }catch(e){}
  } else {
    V.fails++; say(best.text||txt,'bad',best.reason||T.miss);
    if(V.fails>=2) toast_(T.say2+target,'bad');
    showManual();
  }
}
function start(){
  var g=G_(); if(g&&g.phase!=='play')return Promise.resolve(false);
  return connect().then(function(ok){
    if(!ok){ toast_(T.nofs,'bad'); showManual(); return false; }
    if(V.on)return true;
    return navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}})
      .then(function(st){
        V.stream=st;
        var AC=window.AudioContext||window.webkitAudioContext;
        V.ctx=new AC();
        var inRate=V.ctx.sampleRate, outRate=16000, ratio=inRate/outRate;
        V.src=V.ctx.createMediaStreamSource(st);
        V.proc=V.ctx.createScriptProcessor(4096,1,1);
        var carry=[];
        V.proc.onaudioprocess=function(ev){
          if(!V.on||!V.ws||V.ws.readyState!==1)return;
          var inp=ev.inputBuffer.getChannelData(0), i;
          for(i=0;i<inp.length;i++)carry.push(inp[i]);
          var need=Math.floor(carry.length/ratio);
          if(need<1)return;
          var pcm=new Int16Array(need);
          for(i=0;i<need;i++){
            var pos=i*ratio, i0=Math.floor(pos), i1=Math.min(i0+1,carry.length-1), f=pos-i0;
            var s=carry[i0]*(1-f)+carry[i1]*f;
            s=Math.max(-1,Math.min(1,s));
            pcm[i]=s<0?s*0x8000:s*0x7FFF;
          }
          carry=carry.slice(Math.floor(need*ratio));
          V.ws.send(pcm.buffer);
        };
        V.src.connect(V.proc); V.proc.connect(V.ctx.destination);
        V.on=true; say('\u2026','rec',T.rec);
        return true;
      }).catch(function(){ toast_(T.micoff,'bad'); return false; });
  });
}
function stop(){
  if(!V.on)return; V.on=false;
  try{ if(V.proc)V.proc.disconnect(); }catch(e){}
  try{ if(V.src)V.src.disconnect(); }catch(e){}
  try{ if(V.ctx)V.ctx.close(); }catch(e){}
  try{ if(V.stream)V.stream.getTracks().forEach(function(t){t.stop();}); }catch(e){}
  V.proc=V.src=V.ctx=V.stream=null;
  try{ if(V.ws&&V.ws.readyState===1)V.ws.send(JSON.stringify({action:'final'})); }catch(e){}
}
window.DRX_VOSK={start:start,stop:stop,state:function(){return {ready:V.ready,on:V.on};}};

/* ---------- 4. buttons ---------- */
function showManual(){ var b=document.getElementById('okBtn'); if(b)b.classList.remove('hidden'); }
function ensureSay(){
  var b=document.getElementById('sayBtn');
  if(!b){
    b=document.createElement('button'); b.id='sayBtn';
    b.style.cssText='padding:11px 10px;border-radius:14px;font-weight:800;cursor:pointer;border:0;background:linear-gradient(135deg,#ff4fd8,#9a37e0);color:#fff;font-family:inherit';
    var host=document.querySelector('.dockside')||document.body;
    host.appendChild(b);
  }
  b.classList.remove('hidden'); b.textContent='\ud83c\udfa4 '+T.say;
  if(b.__drx)return b; b.__drx=1;
  var down=function(e){ e.preventDefault(); b.textContent='\ud83c\udf99 '+T.rec; b.style.filter='brightness(1.3)'; start(); };
  var up=function(){ b.textContent='\ud83c\udfa4 '+T.say; b.style.filter=''; stop(); };
  b.addEventListener('pointerdown',down);
  b.addEventListener('pointerup',up);
  b.addEventListener('pointercancel',up);
  b.addEventListener('pointerleave',up);
  return b;
}
document.addEventListener('keydown',function(e){
  var t=document.activeElement?document.activeElement.tagName:'';
  if(t==='INPUT'||t==='TEXTAREA'||t==='SELECT')return;
  if(e.code==='KeyR'&&!e.repeat){ e.preventDefault(); var b=ensureSay(); b.textContent='\ud83c\udf99 '+T.rec; start(); }
});
document.addEventListener('keyup',function(e){
  if(e.code==='KeyR'){ var b=document.getElementById('sayBtn'); if(b)b.textContent='\ud83c\udfa4 '+T.say; stop(); }
});

/* ---------- 5. cabinet fallback ---------- */
function ensureCab(){
  if(document.getElementById('cabVeil'))return;
  var v=document.createElement('div'); v.id='cabVeil';
  v.style.cssText='position:fixed;inset:0;z-index:60;display:none;place-items:center;background:rgba(3,6,16,.92);padding:18px';
  v.innerHTML='<div style="max-width:640px;width:100%;max-height:86vh;overflow:auto;padding:22px;border-radius:22px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);color:#fff3e2;font-family:inherit">'
    +'<h2 style="margin:0 0 12px">'+T.cab+'</h2><div id="drxWords" style="display:grid;gap:6px"></div>'
    +'<div style="margin-top:14px"><button id="drxClose" style="padding:10px 16px;border-radius:12px;border:1px solid rgba(126,168,225,.22);background:#0f1f42;color:#fff3e2;font-weight:800;cursor:pointer">'+T.close+'</button></div></div>';
  document.body.appendChild(v);
  document.getElementById('drxClose').onclick=function(){ v.style.display='none'; };
  var btn=document.createElement('button');
  btn.textContent='\ud83d\udccb'; btn.title=T.cab;
  btn.style.cssText='position:fixed;top:10px;right:14px;z-index:30;width:44px;height:44px;border-radius:14px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);color:#fff3e2;font-size:18px;cursor:pointer';
  btn.onclick=function(){
    var box=document.getElementById('drxWords'); box.innerHTML='';
    var list=(window.words||[]);
    list.forEach(function(w){
      var t=(typeof w==='string')?w:(w.w||'');
      var r=document.createElement('div');
      r.style.cssText='padding:9px 12px;border-radius:12px;background:#0b1734;border:1px solid rgba(126,168,225,.22);font-weight:800';
      r.innerHTML=t.replace(/\u0440/g,'<em style="color:#ff3b2f;font-style:normal">\u0440</em>');
      box.appendChild(r);
    });
    v.style.display='grid';
  };
  document.body.appendChild(btn);
}

/* ---------- 6. boot ---------- */
function boot(){
  ensureSay(); ensureCab(); showManual();
  var g=G_();
  if(g&&g.useMic&&window.Mic&&!Mic.on&&Mic.start){ Mic.start(); }
  connect().then(function(ok){ if(ok) toast_(T.vosk,false); });
  try{ if(window.refreshManual)refreshManual(); }catch(e){}
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(boot,400);});
else setTimeout(boot,400);
setInterval(function(){
  var g=G_(); if(!g)return;
  var b=document.getElementById('sayBtn'); if(!b)return;
  b.style.boxShadow=(g.fuel<=1&&g.phase==='play')?'0 0 26px rgba(255,79,216,.75)':'';
},600);
})();
</script>
<!--DRX_END-->"""

if "</body>" in html:
    html = html.replace("</body>", ENH + "\n</body>")
else:
    html += ENH

with io.open(p("index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

print("[OK] index.html restored + enhanced: %d bytes" % os.path.getsize(p("index.html")))
print("[OK] broken copy kept as index.broken.html")
print("[OK] injected: Vosk WS client (16k resample), real asset sounds, say/manual buttons, cabinet fallback")