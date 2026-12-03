# build.py - создаёт index.html с правильной UTF-8 кодировкой
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "index.html")

HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Дракончик Ррр</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#050a18;color:#fff3e2;font-family:"Nunito",system-ui,sans-serif;overflow:hidden}
canvas{position:fixed;inset:0;display:block}
.hud{position:fixed;top:10px;left:14px;right:14px;z-index:20;display:flex;gap:12px;flex-wrap:wrap}
.gauge{flex:1;min-width:160px;padding:8px 12px;border-radius:16px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);box-shadow:0 18px 50px rgba(2,6,18,.66)}
.gauge .lab{font-size:10px;color:#93a9cc;text-transform:uppercase;margin-bottom:6px;display:flex;justify-content:space-between}
.gauge .lab b{font-size:13px;color:#fff3e2;font-variant-numeric:tabular-nums}
.bar{height:12px;border-radius:8px;background:#071026;border:1px solid rgba(126,168,225,.22);overflow:hidden;position:relative}
.bar i{display:block;height:100%;width:0;border-radius:8px;transition:width .1s}
#fuelFill{background:linear-gradient(90deg,#ff3b2f,#ff8a1f,#ffd23f);box-shadow:0 0 14px rgba(255,138,31,.7)}
#micFill{background:linear-gradient(90deg,#59c2ff,#3fe0ff,#7cffd4)}
#trillFill{background:linear-gradient(90deg,#ff4fd8,#ffd23f,#7cffd4)}
.bar .gate{position:absolute;top:-2px;bottom:-2px;width:2px;background:#fff3e2;opacity:.85}
.queue{position:fixed;left:14px;top:112px;z-index:18;padding:10px;border-radius:18px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);box-shadow:0 18px 50px rgba(2,6,18,.66);max-height:40vh;overflow:auto}
.queue h4{font-size:9px;text-transform:uppercase;color:#93a9cc;text-align:center;margin-bottom:8px}
.chip{width:50px;height:50px;border-radius:14px;background:#0a1734;border:1px solid rgba(126,168,225,.22);margin-bottom:8px;display:grid;place-items:center;transition:.2s}
.chip img{width:44px;height:44px}
.chip.frozen img{filter:grayscale(.5) brightness(.85)}
.chip.active{border-color:#3fe0ff;box-shadow:0 0 18px rgba(63,224,255,.55);transform:scale(1.08)}
.chip.free{border-color:#57f2a8;background:rgba(87,242,168,.1)}
.dock{position:fixed;bottom:14px;left:50%;transform:translateX(-50%);width:min(900px,calc(100% - 28px));z-index:22;display:flex;gap:14px;padding:12px 14px;border-radius:22px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);box-shadow:0 18px 50px rgba(2,6,18,.66)}
.dock.hungry{border-color:#ff8a1f;animation:hungry 1.1s infinite}
@keyframes hungry{50%{box-shadow:0 0 46px rgba(255,138,31,.7)}}
.wordcard{flex:1;padding:10px 16px;border-radius:16px;background:linear-gradient(150deg,#fff3e2,#ffe6c4);color:#2a1405}
.wordcard .pos{font-size:9px;text-transform:uppercase;color:#9a5a1e;margin-bottom:4px}
.wordcard .w{font-size:32px;font-weight:900}
.wordcard .w em{color:#ff3b2f;font-style:normal}
.dockside{display:flex;flex-direction:column;gap:7px;width:290px}
.listen{padding:7px 9px;border-radius:12px;background:#08122a;border:1px solid rgba(126,168,225,.22);font-size:12px;color:#93a9cc;min-height:40px;display:flex;align-items:center;gap:8px}
.listen canvas{width:60px;height:32px;border-radius:6px;background:#050d1e}
.listen b{color:#7cffd4;font-size:14px}
.listen.rec{border-color:#ff4fd8}
.listen.rec b{color:#ff4fd8}
button{font-family:inherit;font-weight:800;cursor:pointer;border:0;padding:11px 10px;border-radius:14px;background:linear-gradient(135deg,#ff8a1f,#ff3b2f);color:#2a0d02;box-shadow:0 8px 22px rgba(255,90,30,.35);transition:.16s}
button:hover{filter:brightness(1.12);transform:translateY(-2px)}
#roarBtn{background:linear-gradient(135deg,#ffd23f,#ff8a1f,#ff3b2f);font-size:15px}
#roarBtn.held{filter:brightness(1.4);transform:scale(.97)}
#sayBtn{background:linear-gradient(135deg,#ff4fd8,#9a37e0);color:#fff}
#sayBtn.rec{filter:brightness(1.3);animation:pulseRec .6s infinite}
@keyframes pulseRec{50%{transform:scale(1.04)}}
.veil{position:fixed;inset:0;z-index:40;display:grid;place-items:center;background:rgba(3,6,16,.92);backdrop-filter:blur(7px);padding:18px}
.panel{max-width:700px;width:100%;padding:24px;border-radius:26px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);box-shadow:0 30px 90px rgba(0,0,0,.7)}
.panel h1{font-size:32px;margin-bottom:14px;background:linear-gradient(92deg,#ffd23f,#ff8a1f,#ff4fd8);-webkit-background-clip:text;background-clip:text;color:transparent}
.panel h2{font-size:24px;margin-bottom:14px;color:#fff3e2}
.panel p{color:#93a9cc;margin-bottom:14px;line-height:1.6}
.panel p b{color:#fff3e2}
.row{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}
.row button{flex:1;min-width:150px}
.ghost{background:#0f1f42;color:#fff3e2;border:1px solid rgba(126,168,225,.22)}
.toast{position:fixed;top:100px;left:50%;transform:translate(-50%,-24px);z-index:35;padding:14px 26px;border-radius:18px;background:linear-gradient(135deg,#7cffd4,#3fe0ff);color:#04121f;font-size:18px;font-weight:900;opacity:0;pointer-events:none;transition:.35s;text-align:center;max-width:min(92vw,560px)}
.toast.show{opacity:1;transform:translate(-50%,0)}
.toast.bad{background:linear-gradient(135deg,#ffb020,#ff3b2f);color:#2a0d02}
.toast.full{background:linear-gradient(135deg,#ffd23f,#7cffd4);font-size:22px}
.hidden{display:none !important}
.cabBtn{position:fixed;top:10px;right:14px;z-index:21;padding:8px 14px;border-radius:14px;background:#0d1a38;border:1px solid rgba(126,168,225,.22);color:#fff3e2;font-size:12px;cursor:pointer}
.cabBtn:hover{background:#16294f}
.tabs{display:flex;gap:5px;margin-bottom:14px;background:#08122a;padding:5px;border-radius:14px;border:1px solid rgba(126,168,225,.22)}
.tabs button{flex:1;padding:9px;border-radius:10px;background:transparent;color:#93a9cc;font-size:12px;cursor:pointer}
.tabs button.on{background:linear-gradient(135deg,#3fe0ff,#59c2ff);color:#04121f}
.tab{display:none}.tab.on{display:block}
.wlist{max-height:30vh;overflow:auto;display:grid;gap:6px;padding-right:6px}
.wrow{display:flex;align-items:center;gap:9px;padding:9px 12px;border-radius:13px;background:#0b1734;border:1px solid rgba(126,168,225,.22)}
.wrow .ww{flex:1;font-size:16px;font-weight:900}
.wrow .ww em{font-style:normal;color:#ff3b2f}
.tag{font-size:9px;text-transform:uppercase;color:#93a9cc;padding:3px 8px;border-radius:999px;border:1px solid rgba(126,168,225,.22)}
.iconbtn{width:32px;height:30px;border-radius:9px;background:#101f3c;border:1px solid rgba(126,168,225,.22);color:#3fe0ff;font-size:13px;cursor:pointer}
.iconbtn:hover{background:#16294f}
.iconbtn.del{color:#ff5a5a;background:#1a1030}
</style>
</head>
<body>
<canvas id="stage"></canvas>

<div class="hud">
  <div class="gauge"><div class="lab"><span>Топливо</span><b id="fuelNum">100%</b></div><div class="bar"><i id="fuelFill" style="width:100%"></i></div></div>
  <div class="gauge"><div class="lab"><span>Громкость</span><b id="micNum">0</b></div><div class="bar"><i id="micFill"></i></div></div>
  <div class="gauge"><div class="lab"><span>Детектор Р</span><b id="trillNum">тишина</b></div><div class="bar"><i id="trillFill"></i><span class="gate" id="trillGate" style="left:30%"></span></div></div>
</div>

<button class="cabBtn" id="cabBtn">📋 Логопед</button>

<div class="queue" id="queue"><h4>Спасти</h4></div>

<div class="dock" id="dock">
  <div class="wordcard">
    <div class="pos" id="wPos">звук Р в начале</div>
    <div class="w" id="wWord">рак</div>
  </div>
  <div class="dockside">
    <div class="listen" id="listen">
      <canvas id="wave" width="60" height="32"></canvas>
      <div><span id="listenState">микрофон выкл</span><b id="heardTxt">—</b></div>
    </div>
    <button id="sayBtn" class="hidden">🎤 Сказать слово</button>
    <button id="roarBtn">🔥 РЫЧАТЬ</button>
    <button id="okBtn" class="ghost hidden">✔ Вручную</button>
  </div>
</div>

<div class="toast" id="toast"></div>

<div class="veil" id="startVeil">
  <div class="panel">
    <h1>Растопи лёд рычанием!</h1>
    <p>Дракончик <b>Ррр</b> дышит огнём только от настоящего рычания <b>«Ррррр»</b>. Лёд плавится и превращается в лужу.</p>
    <p>Когда кончится топливо — скажи слово с карточки, чтобы заправиться.</p>
    <div class="row">
      <button onclick="startGame(true)">🎤 С микрофоном</button>
      <button class="ghost" onclick="startGame(false)">Без микрофона</button>
    </div>
  </div>
</div>

<div class="veil hidden" id="winVeil">
  <div class="panel" style="text-align:center">
    <h1>Все спасены!</h1>
    <div class="row"><button onclick="location.reload()">Играть снова</button></div>
  </div>
</div>

<div class="veil hidden" id="cabVeil">
  <div class="panel">
    <h2>📋 Кабинет логопеда</h2>
    <div class="tabs">
      <button class="on" data-tab="words">Слова</button>
      <button data-tab="settings">Настройки</button>
    </div>
    <div class="tab on" id="tab-words">
      <div class="wlist" id="wlist"></div>
    </div>
    <div class="tab" id="tab-settings">
      <p>Настройки игры (в разработке)</p>
    </div>
    <div class="row" style="margin-top:12px">
      <button class="ghost" onclick="closeCab()">Закрыть</button>
    </div>
  </div>
</div>

<script>
var W=window.innerWidth,H=window.innerHeight,DPR=Math.min(2,window.devicePixelRatio||1);
var cvs=document.getElementById('stage'),ctx=cvs.getContext('2d');
cvs.width=W*DPR;cvs.height=H*DPR;cvs.style.width=W+'px';cvs.style.height=H+'px';
ctx.setTransform(DPR,0,0,DPR,0,0);

var G={phase:'start',level:0,fuel:100,ice:110,firing:false,hold:false,melt:0,
word:null,lastWord:'',cooldown:0,blink:0,blinkT:2,
fire:[],snow:[],drips:[],ripples:[],hearts:[],steam:[],sparkles:[],winT:0,dripAcc:0,
mic:null,an:null,timeData:null,gate:false,score:0,level:0,
sayBtn:null,okBtn:null,listen:null,heardTxt:null,
vosk:{ws:null,connected:false,ready:false,stream:null,audioCtx:null,processor:null,listening:false,lastHeard:'',fails:0}};

var words=['рак','рыба','роза','рука','река','радуга','ракета','работа','рысь','гора','нора','кора','топор','сыр','мир','шар','тигр','дракон'];
var wordIdx=0;
var friends=['hatch','bunny','kitten','fox','penguin','girl'];
var sounds={};

function norm(s){return String(s||'').toLowerCase().replace(/ё/g,'е').replace(/[^а-яa-z0-9 ]/g,' ').replace(/\\s+/g,' ').trim();}
function lev(a,b){var m=a.length,n=b.length;if(!m)return n;if(!n)return m;var p=new Array(n+1),c=new Array(n+1),i,j;for(j=0;j<=n;j++)p[j]=j;for(i=1;i<=m;i++){c[0]=i;for(j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));var t=p;p=c;c=t;}return p[n];}
function judge(heard,target){var t=norm(target),best={ok:false,score:0,text:norm(heard),reason:''};if(!t)return best;var raw=norm(heard),pool=[raw].concat(raw.split(' ').filter(Boolean));for(var i=0;i<pool.length;i++){var c=pool[i];if(!c)continue;if(c.length<t.length){best.reason='не целиком';continue;}var d=lev(c,t),sc=1-d/Math.max(c.length,t.length);if(c===t)sc=1;if(sc>best.score){best.score=sc;best.text=c;}if(sc>=.7){best.ok=true;best.text=c;best.reason='';break;}}return best;}

function toast(text,bad){var t=document.getElementById('toast');t.textContent=text;t.className='toast show'+(bad?' bad':'');setTimeout(function(){t.className='toast';},1600);}

function loadSounds(){
  var files=['success.mp3','help_hatch.mp3','help_bunny.mp3','help_kitten.mp3','help_fox.mp3','help_penguin.mp3','help_girl.mp3','boy.mp3','girl.mp3'];
  files.forEach(function(f){
    var audio=new Audio('assets/'+f);
    audio.preload='auto';
    sounds[f.replace('.mp3','')]=audio;
  });
}

function playSound(name){
  if(sounds[name]){
    sounds[name].currentTime=0;
    sounds[name].play().catch(function(e){console.log('Sound error:',e);});
  }
}

var Vosk={
connect:function(){return new Promise(function(resolve){
if(G.vosk.ws&&G.vosk.connected){resolve(true);return;}
try{G.vosk.ws=new WebSocket('ws://localhost:8766/');G.vosk.ws.binaryType='arraybuffer';
G.vosk.ws.onopen=function(){G.vosk.connected=true;console.log('[Vosk] connected');};
G.vosk.ws.onmessage=function(e){try{var data=JSON.parse(e.data);
if(data.status==='ready'){G.vosk.ready=true;resolve(true);}
else if(data.final){var text=(data.final.text||'').trim();if(text){G.vosk.lastHeard=text;processWord(text);}}
else if(data.partial){var p=(data.partial.partial||'').trim();if(p)setHeard(p,'try','слушаю');}
}catch(err){console.error('[Vosk]',err);};};
G.vosk.ws.onerror=function(){G.vosk.connected=false;resolve(false);};
G.vosk.ws.onclose=function(){G.vosk.connected=false;G.vosk.ready=false;};
setTimeout(function(){if(!G.vosk.ready)resolve(false);},3000);
}catch(e){resolve(false);}});},
startRecording:function(){return new Promise(function(resolve){
if(!G.vosk.connected||!G.vosk.ready){Vosk.connect().then(function(ok){if(!ok){toast('Vosk недоступен',true);resolve(false);return;}Vosk.startRecording();});return;}
navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}}).then(function(stream){
G.vosk.stream=stream;G.vosk.audioCtx=new(window.AudioContext||window.webkitAudioContext)({sampleRate:16000});
var source=G.vosk.audioCtx.createMediaStreamSource(stream);
G.vosk.processor=G.vosk.audioCtx.createScriptProcessor(4096,1,1);
G.vosk.processor.onaudioprocess=function(e){if(!G.vosk.listening||!G.vosk.ws||G.vosk.ws.readyState!==WebSocket.OPEN)return;
var input=e.inputBuffer.getChannelData(0);var pcm=new Int16Array(input.length);
for(var i=0;i<input.length;i++){var s=Math.max(-1,Math.min(1,input[i]));pcm[i]=s<0?s*0x8000:s*0x7FFF;}
G.vosk.ws.send(pcm.buffer);};
source.connect(G.vosk.processor);G.vosk.processor.connect(G.vosk.audioCtx.destination);
G.vosk.listening=true;resolve(true);
}).catch(function(e){toast('Микрофон недоступен',true);resolve(false);});});},
stopRecording:function(){if(!G.vosk.listening)return;G.vosk.listening=false;
if(G.vosk.processor){try{G.vosk.processor.disconnect();}catch(e){}G.vosk.processor=null;}
if(G.vosk.audioCtx){try{G.vosk.audioCtx.close();}catch(e){}G.vosk.audioCtx=null;}
if(G.vosk.stream){G.vosk.stream.getTracks().forEach(function(t){t.stop();});G.vosk.stream=null;}
if(G.vosk.ws&&G.vosk.ws.readyState===WebSocket.OPEN){G.vosk.ws.send(JSON.stringify({action:'final'}));}}
};

function processWord(text){var target=G.word?G.word.w:'';if(!target)return;
var best=judge(text,target);
if(best.ok){G.vosk.fails=0;setHeard(best.text,'ok','зачёт');acceptWord();}
else{G.vosk.fails++;setHeard(best.text||text,'bad',best.reason||'мимо');
if(G.vosk.fails>=2)toast('Скажи целиком: '+target,true);}}

function setHeard(text,kind,verdict){G.heardTxt.textContent=text||'—';
G.listen.className='listen'+(kind==='ok'?' ok':kind==='bad'?' err':kind==='rec'?' rec':'');}

function acceptWord(){if(G.phase!=='play'||G.cooldown>0||!G.word)return;
G.cooldown=.9;G.word.n=(G.word.n|0)+1;
var before=G.fuel;G.fuel=Math.min(100,G.fuel+45);
var delta=Math.round(G.fuel-before);
toast('Засчитано: '+G.word.w+' +'+delta+'%',false);
playSound('boy');
setHeard(G.word.w+' ✔','ok','зачёт');
setTimeout(function(){if(G.phase==='play'){nextWord();setHeard('—','','слушаю');}},850);}

function nextWord(){if(!words.length)return;
G.word={w:words[wordIdx%words.length],n:0};wordIdx++;
document.getElementById('wWord').innerHTML=G.word.w.replace(/р/g,'<em>р</em>');}

function initMic(){
  if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){
    toast('Микрофон недоступен',true);return;
  }
  navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}})
    .then(function(stream){
      G.mic=stream;
      var AC=window.AudioContext||window.webkitAudioContext;
      var actx=new AC();
      var src=actx.createMediaStreamSource(stream);
      G.an=actx.createAnalyser();G.an.fftSize=1024;
      src.connect(G.an);
      G.timeData=new Uint8Array(G.an.fftSize);
      toast('Микрофон включён',false);
    })
    .catch(function(e){toast('Микрофон запрещён',true);});
}

function startGame(useMic){document.getElementById('startVeil').style.display='none';
G.phase='play';G.t0=performance.now();
loadSounds();
if(useMic){initMic();Vosk.connect().then(function(ok){if(ok){G.vosk.available=true;G.sayBtn.classList.remove('hidden');}});}
nextWord();buildQueue();loop();}

function buildQueue(){var q=document.getElementById('queue');q.innerHTML='<h4>Спасти</h4>';
friends.forEach(function(f,i){var d=document.createElement('div');d.className='chip frozen';d.id='chip'+i;
var img=document.createElement('img');img.src='data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 50"><circle cx="25" cy="25" r="20" fill="%233fe0ff"/></svg>';
d.appendChild(img);q.appendChild(d);});}

function renderWordList(){var b=document.getElementById('wlist');if(!b)return;b.innerHTML='';
words.forEach(function(w,i){
var r=document.createElement('div');r.className='wrow';
var ww=document.createElement('div');ww.className='ww';ww.innerHTML=w.replace(/р/g,'<em>р</em>');
var tg=document.createElement('span');tg.className='tag';tg.textContent='×'+(w.n||0);
r.appendChild(ww);r.appendChild(tg);b.appendChild(r);});}

function closeCab(){document.getElementById('cabVeil').classList.add('hidden');}

var roarBtn=document.getElementById('roarBtn');
roarBtn.addEventListener('pointerdown',function(e){e.preventDefault();G.hold=true;roarBtn.classList.add('held');});
roarBtn.addEventListener('pointerup',function(){G.hold=false;roarBtn.classList.remove('held');});
roarBtn.addEventListener('pointerleave',function(){G.hold=false;roarBtn.classList.remove('held');});

var sayBtn=document.getElementById('sayBtn');
sayBtn.addEventListener('pointerdown',function(e){e.preventDefault();Vosk.startRecording();sayBtn.classList.add('rec');sayBtn.textContent='🎙 Говори...';});
sayBtn.addEventListener('pointerup',function(){Vosk.stopRecording();sayBtn.classList.remove('rec');sayBtn.textContent='🎤 Сказать слово';});
sayBtn.addEventListener('pointerleave',function(){Vosk.stopRecording();sayBtn.classList.remove('rec');sayBtn.textContent='🎤 Сказать слово';});

var okBtn=document.getElementById('okBtn');
okBtn.onclick=function(){acceptWord();};

var cabBtn=document.getElementById('cabBtn');
cabBtn.onclick=function(){document.getElementById('cabVeil').classList.remove('hidden');renderWordList();};

document.addEventListener('keydown',function(e){
if(e.code==='Space'&&!e.repeat){e.preventDefault();G.hold=true;roarBtn.classList.add('held');}
if(e.code==='KeyR'&&!e.repeat){e.preventDefault();Vosk.startRecording();sayBtn.classList.add('rec');}});
document.addEventListener('keyup',function(e){
if(e.code==='Space'){G.hold=false;roarBtn.classList.remove('held');}
if(e.code==='KeyR'){Vosk.stopRecording();sayBtn.classList.remove('rec');}});

G.sayBtn=sayBtn;G.okBtn=okBtn;G.listen=document.getElementById('listen');G.heardTxt=document.getElementById('heardTxt');

function updateMic(dt){if(!G.an)return;
G.an.getByteTimeDomainData(G.timeData);
var s=0;for(var i=0;i<G.timeData.length;i++){var v=(G.timeData[i]-128)/128;s+=v*v;}
var rms=Math.sqrt(s/G.timeData.length);
G.level=Math.max(0,Math.min(1,rms*5.5));
document.getElementById('micNum').textContent=Math.round(G.level*100);
document.getElementById('micFill').style.width=(G.level*100)+'%';

var score=0;
if(G.level>0.08){
  var sampleRate=G.an.context?G.an.context.sampleRate:44100;
  var minLag=Math.floor(sampleRate/40);
  var maxLag=Math.floor(sampleRate/20);
  var bestCorr=0;
  for(var lag=minLag;lag<=maxLag;lag++){
    var sum=0;
    for(var i=0;i<G.timeData.length-lag;i++){
      sum+=(G.timeData[i]-128)*(G.timeData[i+lag]-128);
    }
    var corr=sum/(G.timeData.length*10000);
    if(corr>bestCorr)bestCorr=corr;
  }
  score=Math.max(0,Math.min(1,(bestCorr-0.1)/0.4));
}
G.gate=score>0.35&&G.level>0.1;
document.getElementById('trillNum').textContent=G.gate?'РРР!':'тишина';
document.getElementById('trillFill').style.width=(score*100)+'%';}

var last=performance.now();
function loop(){var now=performance.now();var dt=Math.min(.05,(now-last)/1000);last=now;
if(G.phase==='play'){updateMic(dt);
var want=G.gate&&G.hold;
if(want&&G.fuel>0){G.firing=true;G.fuel=Math.max(0,G.fuel-20*dt);G.ice=Math.max(0,G.ice-15*dt);G.melt=1-G.ice/110;}
else{G.firing=false;}
document.getElementById('fuelNum').textContent=Math.round(G.fuel)+'%';
document.getElementById('fuelFill').style.width=G.fuel+'%';
if(G.fuel<=0){document.getElementById('dock').classList.add('hungry');G.okBtn.classList.remove('hidden');}
else{document.getElementById('dock').classList.remove('hungry');}
if(G.ice<=0){G.phase='rescue';toast('Лёд растаял!',false);playSound('success');
setTimeout(function(){G.level++;if(G.level>=6){G.phase='win';document.getElementById('winVeil').classList.remove('hidden');}
else{G.ice=110;G.melt=0;G.phase='play';}},2000);}}
render();requestAnimationFrame(loop);}

function render(){ctx.fillStyle='#050a18';ctx.fillRect(0,0,W,H);
var grad=ctx.createLinearGradient(0,0,0,H);grad.addColorStop(0,'#050a18');grad.addColorStop(1,'#16305e');
ctx.fillStyle=grad;ctx.fillRect(0,0,W,H);
ctx.fillStyle='#e8f7ff';ctx.beginPath();ctx.arc(W*.85,H*.15,25,0,Math.PI*2);ctx.fill();
ctx.fillStyle='#1b3f77';ctx.fillRect(0,H*.75,W,H*.25);
var dx=W*.25,dy=H*.65;
ctx.fillStyle='#ff7a1f';ctx.beginPath();ctx.ellipse(dx,dy,50,55,0,0,Math.PI*2);ctx.fill();
ctx.fillStyle='#ffe0a8';ctx.beginPath();ctx.ellipse(dx+5,dy+10,30,35,0,0,Math.PI*2);ctx.fill();
ctx.fillStyle='#ff7a1f';ctx.beginPath();ctx.ellipse(dx+40,dy-40,28,22,0,0,Math.PI*2);ctx.fill();
ctx.fillStyle='#fff8ec';ctx.beginPath();ctx.arc(dx+35,dy-45,8,0,Math.PI*2);ctx.fill();
ctx.fillStyle='#160d1f';ctx.beginPath();ctx.arc(dx+37,dy-44,4,0,Math.PI*2);ctx.fill();
if(G.firing){ctx.fillStyle='rgba(255,138,31,0.8)';ctx.beginPath();ctx.arc(dx+65,dy-35,20+Math.random()*10,0,Math.PI*2);ctx.fill();
for(var i=0;i<5;i++){var fx=dx+65+Math.random()*(W*.5-dx-100);var fy=dy-35+Math.random()*40-20;
ctx.fillStyle='rgba(255,'+(150+Math.random()*100)+',31,'+(0.3+Math.random()*0.5)+')';
ctx.beginPath();ctx.arc(fx,fy,3+Math.random()*8,0,Math.PI*2);ctx.fill();}}
var ix=W*.65,iy=H*.55;var iw=140*(1+G.melt*.3);var ih=180*(1-G.melt*.5);
if(G.melt<1){var glow=ctx.createRadialGradient(ix,iy,10,ix,iy,iw*1.2);
glow.addColorStop(0,'rgba(63,224,255,'+(0.2+G.melt*.2)+')');glow.addColorStop(1,'rgba(63,224,255,0)');
ctx.fillStyle=glow;ctx.beginPath();ctx.arc(ix,iy,iw*1.2,0,Math.PI*2);ctx.fill();
ctx.save();ctx.translate(ix,iy);var r=18;ctx.beginPath();
ctx.moveTo(-iw/2+r,-ih/2);ctx.lineTo(iw/2-r,-ih/2);ctx.quadraticCurveTo(iw/2,-ih/2,iw/2,-ih/2+r);
ctx.lineTo(iw/2,ih/2-r);ctx.quadraticCurveTo(iw/2,ih/2,iw/2-r,ih/2);
ctx.lineTo(-iw/2+r,ih/2);ctx.quadraticCurveTo(-iw/2,ih/2,-iw/2,ih/2-r);
ctx.lineTo(-iw/2,-ih/2+r);ctx.quadraticCurveTo(-iw/2,-ih/2,-iw/2+r,-ih/2);ctx.closePath();
var tint=ctx.createLinearGradient(-iw/2,-ih/2,iw/2,ih/2);
tint.addColorStop(0,'rgba(63,224,255,'+(0.4*(1-G.melt)+.06)+')');tint.addColorStop(1,'rgba(41,98,180,'+(0.4*(1-G.melt)+.08)+')');
ctx.fillStyle=tint;ctx.fill();ctx.strokeStyle='rgba(210,246,255,'+(0.5+G.melt*.4)+')';ctx.lineWidth=3;ctx.stroke();ctx.restore();}
if(G.melt>0){ctx.fillStyle='rgba(63,224,255,'+(0.1+G.melt*.3)+')';
ctx.beginPath();ctx.ellipse(ix,iy+ih*.5+20,iw*.8,10+G.melt*15,0,0,Math.PI*2);ctx.fill();}
ctx.fillStyle='rgba(5,10,24,.7)';ctx.fillRect(ix-70,iy-120,140,8);
ctx.fillStyle='#3fe0ff';ctx.fillRect(ix-70,iy-120,140*(1-G.melt),8);
ctx.fillStyle='#bfefff';ctx.font='bold 11px sans-serif';ctx.textAlign='center';
ctx.fillText('РАСТАЯЛО '+Math.round(G.melt*100)+'%',ix,iy-126);}

window.startGame=startGame;
window.closeCab=closeCab;
</script>
</body>
</html>
"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML)

print(f"✓ Создан: {OUT}")
print(f"  Размер: {os.path.getsize(OUT)} байт")
print(f"  Кодировка: UTF-8")
print()
print("Теперь запусти: Play.bat")
print("Открой: http://localhost:8765/")