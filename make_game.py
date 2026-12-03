import os, io
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "index.html")

HTML = r"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>DragonRrr</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#050a18;color:#fff3e2;font-family:"Nunito","Segoe UI",system-ui,sans-serif;overflow:hidden}
canvas#stage{position:fixed;inset:0;display:block;touch-action:none}
.hud{position:fixed;top:10px;left:14px;right:170px;z-index:20;display:flex;gap:10px;flex-wrap:wrap;pointer-events:none}
.gauge{flex:1;min-width:150px;padding:8px 12px;border-radius:16px;background:rgba(13,26,56,.92);border:1px solid rgba(126,168,225,.22);box-shadow:0 18px 50px rgba(2,6,18,.6)}
.gauge.hot{border-color:#ff8a1f;box-shadow:0 0 20px rgba(255,138,31,.4)}
.gauge .lab{display:flex;justify-content:space-between;font-size:10px;letter-spacing:1px;text-transform:uppercase;color:#93a9cc;margin-bottom:6px}
.gauge .lab b{font-size:13px;color:#fff3e2;font-variant-numeric:tabular-nums}
.bar{height:12px;border-radius:8px;background:#071026;border:1px solid rgba(126,168,225,.22);overflow:hidden;position:relative}
.bar i{display:block;height:100%;width:0;border-radius:8px}
#fuelFill{background:linear-gradient(90deg,#ff3b2f,#ff8a1f 45%,#ffd23f);box-shadow:0 0 14px rgba(255,138,31,.7)}
#fuelFill.low{background:linear-gradient(90deg,#8a2b1a,#ff5a5a)}
#fuelFill.max{background:linear-gradient(90deg,#ffd23f,#7cffd4)}
#meltFill{background:linear-gradient(90deg,#3fe0ff,#7cffd4)}
#micFill{background:linear-gradient(90deg,#59c2ff,#3fe0ff,#7cffd4)}
#trillFill{background:linear-gradient(90deg,#ff4fd8,#ffd23f,#7cffd4)}
.bar .gate{position:absolute;top:-2px;bottom:-2px;width:2px;background:#fff3e2;opacity:.85}
.tools{position:fixed;top:10px;right:14px;z-index:21;display:flex;gap:8px}
.tbtn{width:44px;height:44px;border-radius:14px;background:rgba(13,26,56,.92);border:1px solid rgba(126,168,225,.22);color:#fff3e2;font-size:18px;cursor:pointer;box-shadow:0 18px 50px rgba(2,6,18,.6)}
.tbtn:hover{border-color:#3fe0ff}
.tbtn.on{border-color:#7cffd4}
.tbtn.off{opacity:.55}
.queue{position:fixed;left:14px;top:118px;z-index:18;padding:10px;border-radius:18px;background:rgba(13,26,56,.92);border:1px solid rgba(126,168,225,.22);box-shadow:0 18px 50px rgba(2,6,18,.6);display:flex;flex-direction:column;gap:8px;max-height:42vh;overflow:auto}
.queue h4{font-size:9px;letter-spacing:1.2px;text-transform:uppercase;color:#93a9cc;text-align:center}
.chip{width:50px;height:50px;border-radius:14px;background:#0a1734;border:1px solid rgba(126,168,225,.22);display:grid;place-items:center;position:relative;flex:0 0 auto}
.chip img{width:44px;height:44px}
.chip.frozen img{filter:grayscale(.5) brightness(.88) drop-shadow(0 0 6px rgba(63,224,255,.6))}
.chip.active{border-color:#3fe0ff;box-shadow:0 0 18px rgba(63,224,255,.55);transform:scale(1.08)}
.chip.free{border-color:#57f2a8}
.chip.free::after{content:"\2605";position:absolute;right:-4px;top:-7px;font-size:14px;color:#ffd23f}
.bottom{position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:22;width:min(940px,calc(100% - 28px));display:flex;flex-direction:column;gap:9px;align-items:center}
.hint{font-size:12px;color:#93a9cc;background:rgba(5,10,24,.85);padding:6px 15px;border-radius:999px;border:1px solid rgba(126,168,225,.22);text-align:center;max-width:100%}
.hint b{color:#ffd23f}
.dock{width:100%;border-radius:22px;padding:12px 14px;display:flex;gap:14px;background:rgba(13,26,56,.96);border:1px solid rgba(126,168,225,.22);box-shadow:0 18px 50px rgba(2,6,18,.66)}
.dock.hungry{border-color:#ff8a1f;box-shadow:0 0 40px rgba(255,138,31,.5)}
.wordcard{flex:1;min-width:0;padding:10px 16px;border-radius:16px;background:linear-gradient(150deg,#fff3e2,#ffe6c4);color:#2a1405}
.wordcard .pos{font-size:9px;letter-spacing:1.2px;text-transform:uppercase;color:#9a5a1e}
.wordcard .w{font-size:clamp(24px,5vw,40px);line-height:1.1;font-weight:900;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.wordcard .w em{font-style:normal;color:#ff3b2f}
.dockside{display:flex;flex-direction:column;gap:7px;width:300px;flex:0 0 auto}
.listen{display:flex;align-items:center;gap:8px;padding:7px 9px;border-radius:12px;background:#08122a;border:1px solid rgba(126,168,225,.22)}
.listen canvas{width:58px;height:32px;border-radius:6px;background:#050d1e;flex:0 0 auto}
.listen .txt{flex:1;min-width:0}
.listen .st{font-size:9px;letter-spacing:.6px;text-transform:uppercase;color:#93a9cc}
.listen .heard{font-size:14px;font-weight:900;color:#7cffd4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.listen.err .heard{color:#ffb020}
.listen.ok .heard{color:#57f2a8}
.listen.rec{border-color:#ff4fd8}
.listen.rec .heard{color:#ff4fd8}
.btnrow{display:flex;gap:7px}
button{font-family:inherit;font-weight:800;cursor:pointer;border:0;border-radius:14px;padding:11px 10px;font-size:13px;background:linear-gradient(135deg,#ff8a1f,#ff3b2f);color:#2a0d02;box-shadow:0 8px 22px rgba(255,90,30,.35)}
button:hover{filter:brightness(1.12)}
#roarBtn{background:linear-gradient(135deg,#ffd23f,#ff8a1f 60%,#ff3b2f);font-size:15px}
#roarBtn.held{filter:brightness(1.4);transform:scale(.97)}
#sayBtn{background:linear-gradient(135deg,#ff4fd8,#9a37e0);color:#fff}
#sayBtn.rec{filter:brightness(1.3)}
.ghost{background:#0f1f42;color:#fff3e2;border:1px solid rgba(126,168,225,.22);box-shadow:none}
.mini{flex:1;padding:8px 6px;font-size:11px;background:#101f3c;border:1px solid rgba(126,168,225,.22);color:#fff3e2;box-shadow:none;border-radius:11px}
.hidden{display:none !important}
.veil{position:fixed;inset:0;z-index:40;display:grid;place-items:center;padding:18px;background:rgba(3,6,16,.93);backdrop-filter:blur(7px)}
.panel{width:min(700px,100%);max-height:92vh;overflow:auto;padding:24px;border-radius:26px;background:rgba(13,26,56,.98);border:1px solid rgba(126,168,225,.22)}
.panel h1{font-size:clamp(24px,4.6vw,34px);margin-bottom:8px;background:linear-gradient(92deg,#ffd23f,#ff8a1f 40%,#ff4fd8);-webkit-background-clip:text;background-clip:text;color:transparent}
.panel h2{font-size:20px;margin-bottom:10px;color:#bfefff}
.panel p{color:#93a9cc;line-height:1.55;margin-bottom:12px;font-size:14px}
.panel p b{color:#fff3e2}
.row{display:flex;gap:10px;flex-wrap:wrap}
.row button{flex:1;min-width:150px}
.steps{display:grid;gap:9px;margin-bottom:16px}
.step{display:flex;gap:12px;padding:11px 13px;border-radius:15px;background:#0b1734;border:1px solid rgba(126,168,225,.22)}
.step i{flex:0 0 auto;width:30px;height:30px;border-radius:10px;display:grid;place-items:center;font-style:normal;background:linear-gradient(135deg,#ff8a1f,#ff4fd8);color:#2a0d02;font-size:15px}
.step div{font-size:13px;line-height:1.45;color:#93a9cc}
.step div b{display:block;color:#fff3e2;font-size:14px}
.tabs{display:flex;gap:5px;background:#08122a;padding:5px;border-radius:14px;border:1px solid rgba(126,168,225,.22);margin-bottom:14px}
.tabs button{flex:1;padding:9px;border-radius:10px;background:transparent;color:#93a9cc;font-size:12px;box-shadow:none}
.tabs button.on{background:linear-gradient(135deg,#3fe0ff,#59c2ff);color:#04121f}
.tab{display:none}.tab.on{display:block}
.setrow{display:flex;align-items:center;gap:12px;padding:11px 12px;border-radius:14px;background:#0b1734;border:1px solid rgba(126,168,225,.22);margin-bottom:8px}
.setrow label{flex:1;font-size:13px;color:#fff3e2}
.setrow label span{display:block;font-size:11px;color:#93a9cc}
.setrow output{font-size:12px;color:#ffd23f;min-width:52px;text-align:right}
input[type=range]{width:140px;height:6px;border-radius:6px;background:linear-gradient(90deg,#3fe0ff,#ff4fd8);outline:0;-webkit-appearance:none;appearance:none}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:18px;height:18px;border-radius:50%;background:#fff3e2;border:3px solid #ff8a1f;cursor:pointer}
.sw{width:48px;height:26px;border-radius:999px;background:#1a2647;border:1px solid rgba(126,168,225,.22);position:relative;cursor:pointer;flex:0 0 auto}
.sw::after{content:"";position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:#93a9cc;transition:.2s}
.sw.on{background:linear-gradient(90deg,#7cffd4,#3fe0ff)}
.sw.on::after{left:25px;background:#04121f}
.wlist,.hlog{max-height:26vh;overflow:auto;display:grid;gap:6px;padding-right:6px}
.wrow,.hrow{display:flex;align-items:center;gap:9px;padding:8px 12px;border-radius:13px;background:#0b1734;border:1px solid rgba(126,168,225,.22);font-size:14px;font-weight:900}
.wrow em{font-style:normal;color:#ff3b2f}
.wrow .sp{flex:1}
.hrow .ht{flex:1;font-size:12px;font-weight:700}
.hrow .ht span{display:block;font-size:10px;color:#93a9cc;font-weight:700}
.tag{font-size:9px;letter-spacing:.8px;text-transform:uppercase;color:#93a9cc;padding:3px 8px;border-radius:999px;border:1px solid rgba(126,168,225,.22)}
.iconbtn{width:30px;height:28px;border-radius:9px;background:#1a1030;border:1px solid rgba(255,90,90,.3);color:#ff5a5a;font-size:14px;box-shadow:none;padding:0}
.addrow{display:flex;gap:8px;margin-bottom:10px}
.addrow input{flex:1;padding:11px 13px;border-radius:13px;background:#08122a;border:1px solid rgba(126,168,225,.22);color:#fff3e2;font-family:inherit;font-weight:800;font-size:15px}
.toast{position:fixed;left:50%;top:110px;transform:translate(-50%,-24px);z-index:35;padding:13px 26px;border-radius:18px;background:linear-gradient(135deg,#7cffd4,#3fe0ff);color:#04121f;font-size:18px;font-weight:900;opacity:0;pointer-events:none;transition:.35s cubic-bezier(.2,1.4,.4,1);text-align:center;max-width:min(92vw,560px)}
.toast.show{opacity:1;transform:translate(-50%,0)}
.toast.bad{background:linear-gradient(135deg,#ffb020,#ff3b2f);color:#2a0d02}
.toast.full{background:linear-gradient(135deg,#ffd23f,#7cffd4 60%,#3fe0ff);font-size:21px}
.stars{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0 16px}
.star{width:58px;height:58px;border-radius:16px;border:1px solid rgba(87,242,168,.45);display:grid;place-items:center;background:rgba(87,242,168,.1)}
.star img{width:50px;height:50px}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin-bottom:16px}
.stat{padding:12px;border-radius:15px;background:#0b1734;border:1px solid rgba(126,168,225,.22);text-align:center}
.stat b{display:block;font-size:24px;color:#ffd23f}
.stat span{font-size:10px;letter-spacing:.9px;text-transform:uppercase;color:#93a9cc}
.queue::-webkit-scrollbar,.panel::-webkit-scrollbar,.wlist::-webkit-scrollbar,.hlog::-webkit-scrollbar{width:9px}
.queue::-webkit-scrollbar-thumb,.panel::-webkit-scrollbar-thumb,.wlist::-webkit-scrollbar-thumb,.hlog::-webkit-scrollbar-thumb{border-radius:9px;border:2px solid #071026;background:linear-gradient(180deg,#3fe0ff,#ff4fd8)}
.queue,.panel,.wlist,.hlog{scrollbar-width:thin;scrollbar-color:#3fe0ff #071026}
@media (max-width:900px){.queue{top:auto;bottom:230px;left:14px;flex-direction:row;max-height:none}.queue h4{display:none}.dock{flex-direction:column}.dockside{width:100%}}
</style>
</head>
<body>
<canvas id="stage"></canvas>
<div class="hud">
  <div class="gauge" id="fuelG"><div class="lab"><span data-t="fuel"></span><b id="fuelNum">100%</b></div><div class="bar"><i id="fuelFill"></i></div></div>
  <div class="gauge"><div class="lab"><span data-t="melt"></span><b id="meltNum">0%</b></div><div class="bar"><i id="meltFill"></i></div></div>
  <div class="gauge"><div class="lab"><span data-t="vol"></span><b id="micNum">0</b></div><div class="bar"><i id="micFill"></i></div></div>
  <div class="gauge" id="trillG"><div class="lab"><span data-t="trill"></span><b id="trillNum"></b></div><div class="bar"><i id="trillFill"></i><span class="gate" id="trillGate"></span></div></div>
</div>
<div class="tools">
  <button class="tbtn on" id="soundBtn">&#128266;</button>
  <button class="tbtn off" id="micBtn">&#127908;</button>
  <button class="tbtn" id="restartBtn">&#8635;</button>
  <button class="tbtn" id="cabBtn">&#128203;</button>
</div>
<div class="queue" id="queue"><h4 data-t="save"></h4></div>
<div class="bottom">
  <div class="hint" id="hint"></div>
  <div class="dock" id="dock">
    <div class="wordcard"><div class="pos" id="wPos"></div><div class="w" id="wWord"></div></div>
    <div class="dockside">
      <div class="listen" id="listen"><canvas id="wave" width="116" height="64"></canvas>
        <div class="txt"><div class="st" id="listenState"></div><div class="heard" id="heardTxt"></div></div></div>
      <div class="btnrow"><button class="mini hidden" id="sayBtn"></button><button class="mini ghost hidden" id="okBtn"></button></div>
      <button id="roarBtn"></button>
    </div>
  </div>
</div>
<div class="toast" id="toast"></div>
<div class="veil" id="startVeil"><div class="panel">
  <h1 data-t="title"></h1>
  <div class="steps">
    <div class="step"><i>1</i><div><b data-t="s1t"></b><span data-t="s1d"></span></div></div>
    <div class="step"><i>2</i><div><b data-t="s2t"></b><span data-t="s2d"></span></div></div>
    <div class="step"><i>3</i><div><b data-t="s3t"></b><span data-t="s3d"></span></div></div>
    <div class="step"><i>4</i><div><b data-t="s4t"></b><span data-t="s4d"></span></div></div>
  </div>
  <div class="row"><button id="startMic"></button><button class="ghost" id="startNoMic"></button></div>
</div></div>
<div class="veil hidden" id="winVeil"><div class="panel" style="text-align:center">
  <h1 data-t="win"></h1><div class="stars" id="winStars"></div>
  <div class="stats"><div class="stat"><b id="stWords">0</b><span data-t="stW"></span></div><div class="stat"><b id="stTime">0:00</b><span data-t="stT"></span></div><div class="stat"><b id="stFull">0</b><span data-t="stF"></span></div></div>
  <div class="row"><button id="againBtn"></button></div>
</div></div>
<div class="veil hidden" id="cabVeil"><div class="panel">
  <h2 data-t="cab"></h2>
  <div class="tabs"><button class="on" data-tab="words" data-t="tWords"></button><button data-tab="voice" data-t="tVoice"></button><button data-tab="set" data-t="tSet"></button></div>
  <div class="tab on" id="tab-words">
    <div class="addrow"><input id="newWord" maxlength="24"><button id="addWord" style="flex:0 0 auto;min-width:110px"></button></div>
    <div class="wlist" id="wlist"></div>
  </div>
  <div class="tab" id="tab-voice">
    <div class="setrow"><label data-t="cTrill"></label><input type="range" id="setTrill" min="10" max="95" step="5"><output id="outTrill"></output></div>
    <div class="setrow"><label data-t="cHold"></label><input type="range" id="setHold" min="60" max="500" step="20"><output id="outHold"></output></div>
    <div class="setrow"><label data-t="cMatch"></label><input type="range" id="setMatch" min="40" max="95" step="5"><output id="outMatch"></output></div>
    <div class="setrow"><label data-t="cNeedR"></label><div class="sw on" id="swNeedR"></div></div>
    <div class="setrow"><label data-t="cManual"></label><div class="sw" id="swManual"></div></div>
    <h3 style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#93a9cc;margin:12px 0 8px" data-t="cLog"></h3>
    <div class="hlog" id="hlog"></div>
  </div>
  <div class="tab" id="tab-set">
    <div class="setrow"><label data-t="cIce"></label><input type="range" id="setIce" min="60" max="220" step="10"><output id="outIce"></output></div>
    <div class="setrow"><label data-t="cDrain"></label><input type="range" id="setDrain" min="10" max="40" step="2"><output id="outDrain"></output></div>
    <div class="setrow"><label data-t="cPower"></label><input type="range" id="setPower" min="8" max="34" step="2"><output id="outPower"></output></div>
    <div class="setrow"><label data-t="cRefuel"></label><input type="range" id="setRefuel" min="20" max="100" step="5"><output id="outRefuel"></output></div>
    <div class="setrow"><label data-t="cRun"></label><input type="range" id="setRun" min="140" max="520" step="20"><output id="outRun"></output></div>
    <div class="setrow"><label data-t="cDs"></label><input type="range" id="setDs" min="90" max="170" step="5"><output id="outDs"></output></div>
    <div class="setrow"><label data-t="cIs"></label><input type="range" id="setIs" min="90" max="180" step="5"><output id="outIs"></output></div>
  </div>
  <div class="row" style="margin-top:14px"><button class="ghost" id="closeCab"></button></div>
</div></div>
<script>
"use strict";
/* DRXGAME v14 - ascii-safe source, all UI text via \u escapes */
var T={
fuel:"\u0422\u043e\u043f\u043b\u0438\u0432\u043e",melt:"\u0420\u0430\u0441\u0442\u0430\u044f\u043b\u043e",vol:"\u0413\u0440\u043e\u043c\u043a\u043e\u0441\u0442\u044c",trill:"\u0414\u0435\u0442\u0435\u043a\u0442\u043e\u0440 \u0420",
save:"\u0421\u043f\u0430\u0441\u0442\u0438",say:"\u0421\u043a\u0430\u0437\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e",speak:"\u0413\u043e\u0432\u043e\u0440\u0438\u2026",roar:"\u0420\u042b\u0427\u0410\u0422\u042c",manual:"\u0412\u0440\u0443\u0447\u043d\u0443\u044e",
listen:"\u0441\u043b\u0443\u0448\u0430\u044e",ok:"\u0437\u0430\u0447\u0451\u0442",miss:"\u043c\u0438\u043c\u043e",growl:"\u0440\u044b\u0447\u0430\u043d\u0438\u0435",whole:"\u043d\u0435 \u0446\u0435\u043b\u0438\u043a\u043e\u043c",noR:"\u043d\u0435\u0442 \u0420",
credit:"\u0417\u0430\u0441\u0447\u0438\u0442\u0430\u043d\u043e: ",melted:"\u041b\u0451\u0434 \u0440\u0430\u0441\u0442\u0430\u044f\u043b!",saved:"\u0441\u043f\u0430\u0441\u0451\u043d!",win:"\u0412\u0441\u0435 \u0441\u043f\u0430\u0441\u0435\u043d\u044b!",again:"\u0418\u0433\u0440\u0430\u0442\u044c \u0441\u043d\u043e\u0432\u0430",
title:"\u0420\u0430\u0441\u0442\u043e\u043f\u0438 \u043b\u0451\u0434 \u0440\u044b\u0447\u0430\u043d\u0438\u0435\u043c!",withMic:"\u0421 \u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d\u043e\u043c",noMic:"\u0411\u0435\u0437 \u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d\u0430",
cab:"\u041a\u0430\u0431\u0438\u043d\u0435\u0442 \u043b\u043e\u0433\u043e\u043f\u0435\u0434\u0430",tWords:"\u0421\u043b\u043e\u0432\u0430",tVoice:"\u0413\u043e\u043b\u043e\u0441",tSet:"\u0418\u0433\u0440\u0430",close:"\u0417\u0430\u043a\u0440\u044b\u0442\u044c",add:"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c",
cTrill:"\u0427\u0443\u0432\u0441\u0442\u0432\u0438\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u0420",cHold:"\u0414\u043b\u0438\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u0440\u044b\u0447\u0430\u043d\u0438\u044f",cMatch:"\u041f\u043e\u0440\u043e\u0433 \u0441\u0445\u043e\u0434\u0441\u0442\u0432\u0430 \u0441\u043b\u043e\u0432\u0430",cNeedR:"\u0422\u0440\u0435\u0431\u043e\u0432\u0430\u0442\u044c \u0431\u0443\u043a\u0432\u0443 \u0420",cManual:"\u041a\u043d\u043e\u043f\u043a\u0430 \u00ab\u0412\u0440\u0443\u0447\u043d\u0443\u044e\u00bb \u0432\u0441\u0435\u0433\u0434\u0430",cLog:"\u0427\u0442\u043e \u0443\u0441\u043b\u044b\u0448\u0430\u043b\u0430 \u0438\u0433\u0440\u0430",
cIce:"\u041a\u0440\u0435\u043f\u043e\u0441\u0442\u044c \u043b\u044c\u0434\u0430",cDrain:"\u0420\u0430\u0441\u0445\u043e\u0434 \u0442\u043e\u043f\u043b\u0438\u0432\u0430",cPower:"\u0421\u0438\u043b\u0430 \u043e\u0433\u043d\u044f",cRefuel:"\u0417\u0430\u043f\u0440\u0430\u0432\u043a\u0430 \u0437\u0430 \u0441\u043b\u043e\u0432\u043e",cRun:"\u0421\u043a\u043e\u0440\u043e\u0441\u0442\u044c \u043f\u043e\u0431\u0435\u0433\u0430",cDs:"\u0420\u0430\u0437\u043c\u0435\u0440 \u0434\u0440\u0430\u043a\u043e\u043d\u0430",cIs:"\u0420\u0430\u0437\u043c\u0435\u0440 \u043b\u044c\u0434\u0438\u043d\u044b",
s1t:"\u0420\u044b\u0447\u0438 \u00ab\u0420\u0440\u0440\u0440\u0440\u00bb",s1d:"\u0417\u0430\u0436\u043c\u0438 \u0420\u042b\u0427\u0410\u0422\u042c \u0438\u043b\u0438 \u043f\u0440\u043e\u0431\u0435\u043b. \u041e\u0433\u043e\u043d\u044c \u043b\u0435\u0442\u0438\u0442 \u0432 \u043b\u044c\u0434\u0438\u043d\u0443 \u0438 \u043f\u043b\u0430\u0432\u0438\u0442 \u0435\u0451.",
s2t:"\u041a\u043e\u043d\u0447\u0438\u043b\u043e\u0441\u044c \u0442\u043e\u043f\u043b\u0438\u0432\u043e",s2d:"\u041d\u0430\u0436\u043c\u0438 \u00ab\u0421\u043a\u0430\u0437\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e\u00bb \u0438 \u043f\u0440\u043e\u0438\u0437\u043d\u0435\u0441\u0438 \u0441\u043b\u043e\u0432\u043e \u0446\u0435\u043b\u0438\u043a\u043e\u043c.",
s3t:"\u041b\u0451\u0434 \u0440\u0430\u0441\u0442\u0430\u0435\u0442",s3d:"\u0414\u0440\u0443\u0433 \u0432\u044b\u0431\u0435\u0440\u0435\u0442\u0441\u044f, \u043e\u0441\u0442\u0430\u0432\u0438\u0442 \u043b\u0443\u0436\u0443 \u0438 \u0443\u0431\u0435\u0436\u0438\u0442 \u0434\u043e\u043c\u043e\u0439 \u0432\u043b\u0435\u0432\u043e.",
s4t:"\u0428\u0435\u0441\u0442\u0435\u0440\u043e \u0434\u0440\u0443\u0437\u0435\u0439",s4d:"\u041a\u0430\u0436\u0434\u044b\u0439 \u043a\u0440\u0438\u0447\u0438\u0442 \u00ab\u043f\u043e\u043c\u043e\u0433\u0438\u00bb \u0441\u0432\u043e\u0438\u043c \u0433\u043e\u043b\u043e\u0441\u043e\u043c \u0438\u0437 \u043f\u0430\u043f\u043a\u0438 assets.",
hRoar:"\u0420\u044b\u0447\u0438 <b>\u00ab\u0420\u0440\u0440\u0440\u0440\u00bb</b> \u2014 \u043b\u0451\u0434 \u043f\u043b\u0430\u0432\u0438\u0442\u0441\u044f. \u041e\u0441\u0442\u0430\u043b\u043e\u0441\u044c: <b>%L%</b>",
hFull:"\u0411\u0430\u043a \u043f\u043e\u043b\u043e\u043d! \u0420\u044b\u0447\u0438 <b>\u00ab\u0420\u0440\u0440\u0440\u0440\u00bb</b>. \u041e\u0441\u0442\u0430\u043b\u043e\u0441\u044c: <b>%L%</b>",
hWord:"\u0421\u043a\u0430\u0436\u0438 \u0446\u0435\u043b\u0438\u043a\u043e\u043c: <b>\u00ab%W%\u00bb</b>",hRescue:"\u0414\u0440\u0443\u0433 \u0432\u044b\u0431\u0438\u0440\u0430\u0435\u0442\u0441\u044f \u0438\u0437 \u043b\u0443\u0436\u0438\u2026",hWin:"<b>\u0412\u0441\u0435 \u0434\u0440\u0443\u0437\u044c\u044f \u0434\u043e\u043c\u0430!</b>",
micOff:"\u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u0432\u044b\u043a\u043b",silence:"\u0442\u0438\u0448\u0438\u043d\u0430",rrr:"\u0420\u0420\u0420!",
noServer:"\u0421\u0435\u0440\u0432\u0435\u0440 \u0440\u0430\u0441\u043f\u043e\u0437\u043d\u0430\u0432\u0430\u043d\u0438\u044f \u043d\u0435 \u043e\u0442\u0432\u0435\u0447\u0430\u0435\u0442. \u0417\u0430\u043f\u0443\u0441\u0442\u0438 Play.bat",noMic:"\u041c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u043d\u0435\u0434\u043e\u0441\u0442\u0443\u043f\u0435\u043d",
full:"\u041f\u043e\u043b\u043d\u044b\u0439 \u0431\u0430\u043a! ",sayWhole:"\u0421\u043a\u0430\u0436\u0438 \u0446\u0435\u043b\u0438\u043a\u043e\u043c: ",
stW:"\u0441\u043b\u043e\u0432 \u0437\u0430\u0441\u0447\u0438\u0442\u0430\u043d\u043e",stT:"\u0432\u0440\u0435\u043c\u044f",stF:"\u043f\u043e\u043b\u043d\u044b\u0445 \u0431\u0430\u043a\u043e\u0432",
posS:"\u0437\u0432\u0443\u043a \u0420 \u0432 \u043d\u0430\u0447\u0430\u043b\u0435",posM:"\u0437\u0432\u0443\u043a \u0420 \u0432 \u0441\u0435\u0440\u0435\u0434\u0438\u043d\u0435",posE:"\u0437\u0432\u0443\u043a \u0420 \u0432 \u043a\u043e\u043d\u0446\u0435",posO:"\u0434\u0440\u0443\u0433\u043e\u0439 \u0437\u0432\u0443\u043a",
meltPct:"\u0420\u0410\u0421\u0422\u0410\u042f\u041b\u041e "};
function $(i){return document.getElementById(i);}
function txt(k){return T[k]||"";}
Object.keys(T).forEach(function(k){document.querySelectorAll('[data-t="'+k+'"]').forEach(function(e){e.textContent=T[k];});});
$("sayBtn").textContent="\ud83c\udfa4 "+T.say;$("okBtn").textContent="\u2714 "+T.manual;$("roarBtn").textContent="\ud83d\udd25 "+T.roar;
$("startMic").textContent="\ud83c\udfa4 "+T.withMic;$("startNoMic").textContent=T.noMic;$("againBtn").textContent=T.again;
$("addWord").textContent=T.add;$("closeCab").textContent=T.close;$("newWord").placeholder="\u043d\u043e\u0432\u043e\u0435 \u0441\u043b\u043e\u0432\u043e";

var clamp=function(v,a,b){return v<a?a:v>b?b:v;},lerp=function(a,b,t){return a+(b-a)*t;};
var rnd=function(a,b){return a+Math.random()*(b-a);},ri=function(a,b){return Math.floor(rnd(a,b+1));},TAU=Math.PI*2;
var WKEY="drx-words-v14",SKEY="drx-set-v14";
var DEF_WORDS=["\u0440\u0430\u043a","\u0440\u044b\u0431\u0430","\u0440\u043e\u0437\u0430","\u0440\u0443\u043a\u0430","\u0440\u0435\u043a\u0430","\u0440\u0430\u0434\u0443\u0433\u0430","\u0440\u0430\u043a\u0435\u0442\u0430","\u0440\u0430\u0431\u043e\u0442\u0430","\u0440\u044b\u0441\u044c","\u0433\u043e\u0440\u0430","\u043d\u043e\u0440\u0430","\u043a\u043e\u0440\u0430","\u0442\u043e\u043f\u043e\u0440","\u0441\u044b\u0440","\u043c\u0438\u0440","\u0448\u0430\u0440","\u0442\u0438\u0433\u0440","\u0434\u0440\u0430\u043a\u043e\u043d","\u0432\u043e\u0440\u043e\u043d\u0430","\u0434\u043e\u0440\u043e\u0433\u0430","\u043f\u0438\u0440\u043e\u0433","\u043a\u043e\u043c\u0430\u0440","\u0431\u0430\u0440\u0430\u0431\u0430\u043d","\u0444\u043e\u043d\u0430\u0440\u044c"];
var words=[];try{var rw=JSON.parse(localStorage.getItem(WKEY)||"null");if(rw&&rw.length)words=rw;}catch(e){}
if(!words.length)words=DEF_WORDS.map(function(w){return{w:w,n:0};});
function saveWords(){try{localStorage.setItem(WKEY,JSON.stringify(words));}catch(e){}}
var S={trill:70,hold:120,match:70,needR:true,manual:false,ice:110,drain:22,power:16,refuel:45,run:300,ds:130,is:135,sound:true};
try{var rs=JSON.parse(localStorage.getItem(SKEY)||"null");if(rs)Object.keys(rs).forEach(function(k){S[k]=rs[k];});}catch(e){}
function saveS(){try{localStorage.setItem(SKEY,JSON.stringify(S));}catch(e){}}
function pos(w){var i=w.indexOf("\u0440");return i<0?"O":i===0?"S":i===w.length-1?"E":"M";}

/* ---------- audio synth ---------- */
var AU={ctx:null,master:null,fg:null,rg:null,ff:null,noise:null,ready:false,
init:function(){if(this.ready)return;var A=window.AudioContext||window.webkitAudioContext;if(!A)return;
try{this.ctx=new A();}catch(e){return;}var c=this.ctx;
this.master=c.createGain();this.master.gain.value=S.sound?.85:0;
var comp=c.createDynamicsCompressor();this.master.connect(comp);comp.connect(c.destination);
var n=c.sampleRate*2,b=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0),l=0;
for(var i=0;i<n;i++){var w=Math.random()*2-1;l=(l+.02*w)/1.02;d[i]=l*3.2;}this.noise=b;
var fs=c.createBufferSource();fs.buffer=b;fs.loop=true;
var bp=c.createBiquadFilter();bp.type="bandpass";bp.frequency.value=900;
var hp=c.createBiquadFilter();hp.type="highpass";hp.frequency.value=220;
this.fg=c.createGain();this.fg.gain.value=0;fs.connect(bp);bp.connect(hp);hp.connect(this.fg);this.fg.connect(this.master);fs.start();this.ff=bp;
var o=c.createOscillator();o.type="sawtooth";o.frequency.value=68;
var lp=c.createBiquadFilter();lp.type="lowpass";lp.frequency.value=280;
this.rg=c.createGain();this.rg.gain.value=0;
var lf=c.createOscillator();lf.frequency.value=24;var lg=c.createGain();lg.gain.value=15;lf.connect(lg);lg.connect(o.frequency);lf.start();
o.connect(lp);lp.connect(this.rg);this.rg.connect(this.master);o.start();this.ready=true;},
resume:function(){if(this.ctx&&this.ctx.state==="suspended")this.ctx.resume();},
vol:function(){if(this.ready)this.master.gain.setTargetAtTime(S.sound?.85:0,this.ctx.currentTime,.05);},
fire:function(on,k){if(!this.ready)return;var t=this.ctx.currentTime;
this.fg.gain.setTargetAtTime(on?.2*k:0,t,.06);this.rg.gain.setTargetAtTime(on?.13*k:0,t,.08);
this.ff.frequency.setTargetAtTime(700+900*k,t,.1);},
blip:function(f,d,ty,v,sl){if(!this.ready||!S.sound)return;var c=this.ctx,t=c.currentTime,o=c.createOscillator(),g=c.createGain();
o.type=ty||"triangle";o.frequency.setValueAtTime(f,t);if(sl)o.frequency.exponentialRampToValueAtTime(Math.max(40,sl),t+d);
g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v||.2,t+.012);g.gain.exponentialRampToValueAtTime(.0001,t+d);
o.connect(g);g.connect(this.master);o.start(t);o.stop(t+d+.03);},
nz:function(d,f,v,ty){if(!this.ready||!S.sound)return;var c=this.ctx,t=c.currentTime,s=c.createBufferSource();s.buffer=this.noise;
var fi=c.createBiquadFilter();fi.type=ty||"highpass";fi.frequency.value=f;
var g=c.createGain();g.gain.setValueAtTime(v||.3,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);
s.connect(fi);fi.connect(g);g.connect(this.master);s.start(t);s.stop(t+d+.02);},
drip:function(){this.blip(920,.14,"sine",.09,430);},
settle:function(){this.nz(.34,520,.14,"lowpass");},
word:function(){var s=this;s.blip(660,.13,"triangle",.18);setTimeout(function(){s.blip(990,.24,"triangle",.18);},105);},
full:function(){var s=this;[659,880,1047,1319].forEach(function(f,i){setTimeout(function(){s.blip(f,.36,"triangle",.22);},i*105);});},
no:function(){this.blip(300,.15,"sine",.09,220);},
rescue:function(){var s=this;[523,659,784,1047].forEach(function(f,i){setTimeout(function(){s.blip(f,.34,"triangle",.2);},i*95);});},
win:function(){var s=this;[523,659,784,1047,1319,1568].forEach(function(f,i){setTimeout(function(){s.blip(f,.42,"triangle",.2);},i*130);});}};
/* ---------- asset sounds ---------- */
var SND={pool:{},
files:{success:"success.mp3",boy:"boy.mp3",girl:"girl.mp3",help_hatch:"help_hatch.mp3",help_bunny:"help_bunny.mp3",help_kitten:"help_kitten.mp3",help_fox:"help_fox.mp3",help_penguin:"help_penguin.mp3",help_girl:"help_girl.mp3"},
load:function(){var s=this;Object.keys(s.files).forEach(function(k){var a=new Audio("assets/"+s.files[k]);a.preload="auto";s.pool[k]=a;});},
play:function(k){var a=this.pool[k];if(!a||!S.sound)return false;try{var c=a.cloneNode();c.volume=1;c.play();return true;}catch(e){return false;}},
cue:function(role){var k=null;
if(role==="success")k="success";
else if(role==="word")k=Math.random()<.5?"boy":"girl";
else if(role&&role.indexOf("help_")===0)k=role;
if(k&&this.play(k))return;
if(role==="success")AU.full();else if(role==="word")AU.word();else if(role==="rescue")AU.rescue();else if(role==="win")AU.win();}};

/* ---------- mic + trill ---------- */
var Mic={on:false,stream:null,ctx:null,an:null,td:null,sp:null,src:null,
env:new Float32Array(384),ei:0,ef:0,level:0,score:0,freq:0,depth:0,gate:false,above:0,below:0,err:"",
start:function(){var s=this;if(s.on)return Promise.resolve(true);
if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){s.err=T.noMic;return Promise.resolve(false);}
return navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}}).then(function(st){
s.stream=st;AU.init();AU.resume();var c=AU.ctx;if(!c){s.err=T.noMic;return false;}
s.ctx=c;var src=c.createMediaStreamSource(st);
s.an=c.createAnalyser();s.an.fftSize=1024;s.an.smoothingTimeConstant=.35;src.connect(s.an);s.td=new Uint8Array(s.an.fftSize);
var silent=c.createGain();silent.gain.value=0;silent.connect(c.destination);
var sp=c.createScriptProcessor(512,1,1),k=0,rate=c.sampleRate/128,env=s.env;
sp.onaudioprocess=function(ev){var ch=ev.inputBuffer.getChannelData(0);
for(var a=0;a<ch.length;a+=128){var sum=0,n=0,e=Math.min(a+128,ch.length);
for(var j=a;j<e;j++){var v=ch[j];sum+=v*v;n++;}
env[s.ei]=Math.sqrt(sum/(n||1));s.ei=(s.ei+1)%env.length;if(s.ef<env.length)s.ef++;
if((++k)%8===0)s.analyze(rate);}};
src.connect(sp);sp.connect(silent);s.sp=sp;s.src=src;s.on=true;s.err="";return true;
}).catch(function(e){s.err=T.noMic;return false;});},
stop:function(){if(this.sp){try{this.sp.disconnect();}catch(e){}}if(this.src){try{this.src.disconnect();}catch(e){}}
if(this.stream){this.stream.getTracks().forEach(function(t){t.stop();});}this.on=false;this.gate=false;this.level=0;this.score=0;},
analyze:function(rate){var N=this.env.length,M=Math.min(this.ef,256);if(M<80){this.score=0;return;}
var a=new Float32Array(M),i;for(i=0;i<M;i++)a[i]=N?this.env[(this.ei-M+i+N)%N]:0;
var mean=0;for(i=0;i<M;i++)mean+=a[i];mean/=M;
var pre=new Float32Array(M+1),ac=new Float32Array(M);for(i=0;i<M;i++)pre[i+1]=pre[i]+a[i];
for(i=0;i<M;i++){var l=Math.max(0,i-26),r=Math.min(M-1,i+26);ac[i]=a[i]-(pre[r+1]-pre[l])/(r-l+1);}
var e0=0;for(i=0;i<M;i++)e0+=ac[i]*ac[i];if(e0<1e-10){this.score=0;this.depth=0;return;}
this.depth=Math.sqrt(e0/M)/(mean+1e-6);
var minL=Math.max(2,Math.floor(rate/50)),maxL=Math.min(M-10,Math.ceil(rate/9)),best=0,bl=0;
for(var lag=minL;lag<=maxL;lag++){var s2=0,n=M-lag;for(i=0;i<n;i++)s2+=ac[i]*ac[i+lag];var rr=s2/e0;if(rr>best){best=rr;bl=lag;}}
this.freq=bl?rate/bl:0;
var pS=clamp((best-.12)/.34,0,1),dS=clamp((this.depth-.05)/.26,0,1),lS=clamp((mean-.004)/.03,0,1);
var band=(this.freq>=9&&this.freq<=50)?1:.22;
this.score=pS*dS*lS*band;},
th:function(){return .60-S.trill/100*.42;},
update:function(dt){if(!this.on){this.level=lerp(this.level,0,clamp(dt*8,0,1));this.score=lerp(this.score,0,clamp(dt*6,0,1));this.gate=false;return;}
if(this.an&&this.td){this.an.getByteTimeDomainData(this.td);var s=0;for(var i=0;i<this.td.length;i++){var v=(this.td[i]-128)/128;s+=v*v;}
this.level=lerp(this.level,clamp(Math.sqrt(s/this.td.length)*5.5,0,1),clamp(dt*20,0,1));}
this.score=lerp(this.score,this.score,1);
var th=this.th();
if(!this.gate){if(this.score>th)this.above+=dt;else this.above=Math.max(0,this.above-dt*.8);
if(this.above>S.hold/1000){this.gate=true;this.below=0;}}
else{if(this.score<th*.4)this.below+=dt;else this.below=0;if(this.below>.18){this.gate=false;this.above=0;}}}};

/* ---------- word compare ---------- */
function normW(s){return String(s||"").toLowerCase().replace(/\u0451/g,"\u0435").replace(/[^\u0430-\u044fa-z0-9 ]/g," ").replace(/\s+/g," ").trim();}
function consW(s){var v="\u0430\u0435\u0451\u0438\u043e\u0443\u044b\u044d\u044e\u044f",o="";for(var i=0;i<s.length;i++)if(v.indexOf(s[i])<0)o+=s[i];return o;}
function lev(a,b){var m=a.length,n=b.length;if(!m)return n;if(!n)return m;var p=new Array(n+1),c=new Array(n+1),i,j;
for(j=0;j<=n;j++)p[j]=j;for(i=1;i<=m;i++){c[0]=i;for(j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));var t=p;p=c;c=t;}return p[n];}
function growl(t){var s=normW(t).replace(/ /g,"");if(s.length<2)return true;if(/^(.)\1+$/.test(s))return true;
if(/\u0440\u0440/.test(s))return true;if(/^[\u0430\u0440\u044b\u043e\u044d\u0438\u0439]+$/.test(s)&&s.length<=4)return true;
var u={},i;for(i=0;i<s.length;i++)u[s[i]]=1;if(Object.keys(u).length<=2&&s.length<=5)return true;return consW(s).length===0;}
function judge(heard,target){var t=normW(target),best={ok:false,score:0,text:normW(heard),reason:""};if(!t)return best;
var thr=S.match/100,need=S.needR&&t.indexOf("\u0440")>=0;
var pool=[normW(heard)].concat(normW(heard).split(" ").filter(Boolean));
for(var i=0;i<pool.length;i++){var c=pool[i];if(!c)continue;
if(growl(c)){best.reason=T.growl;continue;}
if(c.length<t.length){best.reason=T.whole;continue;}
var d=lev(c,t),sc=1-d/Math.max(c.length,t.length);if(c===t)sc=1;
var dc=lev(consW(c),consW(t)),hasR=c.indexOf("\u0440")>=0;
var ok=(sc>=thr||d<=1)&&dc<=1&&(!need||hasR);
if(need&&!hasR)best.reason=T.noR;
if(sc>best.score){best.score=sc;best.text=c;}
if(ok){best.ok=true;best.text=c;best.reason="";break;}}
return best;}
var HLOG=[];
function pushH(t,tg,ok,r){HLOG.unshift({t:t,tg:tg,ok:ok,r:r});if(HLOG.length>12)HLOG.pop();renderH();}
function renderH(){var b=$("hlog");if(!b)return;b.innerHTML="";
if(!HLOG.length){b.innerHTML='<div class="wrow" style="font-weight:700;color:#93a9cc">\u2014</div>';return;}
HLOG.forEach(function(h){var r=document.createElement("div");r.className="hrow";
r.innerHTML='<div class="ht">'+esc(h.t)+'<span>\u0446\u0435\u043b\u044c: '+esc(h.tg)+(h.r?" \u00b7 "+esc(h.r):"")+'</span></div><span class="tag">'+(h.ok?T.ok:T.miss)+"</span>";
b.appendChild(r);});}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function setHeard(t,k){$("heardTxt").textContent=t||"\u2014";$("listen").className="listen"+(k==="ok"?" ok":k==="bad"?" err":k==="rec"?" rec":"");}
function toast(t,k){var e=$("toast");e.textContent=t;e.className="toast show"+(k==="bad"?" bad":k==="full"?" full":"");
clearTimeout(toast._t);toast._t=setTimeout(function(){e.className="toast";},k==="full"?2200:1600);}

/* ---------- vosk ---------- */
var VK={ws:null,ready:false,on:false,ctx:null,proc:null,src:null,stream:null,carry:[],fails:0,
connect:function(){var s=this;return new Promise(function(res){
if(s.ws&&s.ready){res(true);return;}
try{var ws=new WebSocket("ws://localhost:8766/");ws.binaryType="arraybuffer";s.ws=ws;var done=false;
function fin(v){if(done)return;done=true;res(v);}
ws.onmessage=function(ev){var d;try{d=JSON.parse(ev.data);}catch(e){return;}
if(d.status==="ready"){s.ready=true;fin(true);return;}
if(d.partial&&d.partial.partial){setHeard(d.partial.partial,"rec");return;}
if(d.final){var t=(d.final.text||"").trim();if(t)verdict(t);}};
ws.onerror=function(){s.ready=false;fin(false);};
ws.onclose=function(){s.ready=false;};
setTimeout(function(){fin(s.ready);},4000);
}catch(e){res(false);}});},
start:function(){var s=this;return s.connect().then(function(ok){
if(!ok){toast(T.noServer,"bad");showManual();return false;}
if(s.on)return true;
return navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}}).then(function(st){
s.stream=st;s.ctx=new (window.AudioContext||window.webkitAudioContext)();
var inR=s.ctx.sampleRate,ratio=inR/16000;
s.src=s.ctx.createMediaStreamSource(st);s.proc=s.ctx.createScriptProcessor(4096,1,1);
s.carry=[];
s.proc.onaudioprocess=function(ev){if(!s.on||!s.ws||s.ws.readyState!==1)return;
var inp=ev.inputBuffer.getChannelData(0),i;for(i=0;i<inp.length;i++)s.carry.push(inp[i]);
var need=Math.floor(s.carry.length/ratio);if(need<1)return;
var pcm=new Int16Array(need);
for(i=0;i<need;i++){var p2=i*ratio,i0=Math.floor(p2),i1=Math.min(i0+1,s.carry.length-1),f=p2-i0;
var v=s.carry[i0]*(1-f)+s.carry[i1]*f;v=clamp(v,-1,1);pcm[i]=v<0?v*0x8000:v*0x7FFF;}
s.carry=s.carry.slice(Math.floor(need*ratio));
s.ws.send(pcm.buffer);};
s.src.connect(s.proc);s.proc.connect(s.ctx.destination);
s.on=true;setHeard("\u2026","rec");return true;
}).catch(function(){toast(T.noMic,"bad");return false;});});},
stop:function(){var s=this;if(!s.on)return;s.on=false;
try{if(s.proc)s.proc.disconnect();}catch(e){}try{if(s.src)s.src.disconnect();}catch(e){}
try{if(s.ctx)s.ctx.close();}catch(e){}try{if(s.stream)s.stream.getTracks().forEach(function(t){t.stop();});}catch(e){}
s.proc=s.src=s.ctx=s.stream=null;
try{if(s.ws&&s.ws.readyState===1)s.ws.send(JSON.stringify({action:"final"}));}catch(e){}}};
function verdict(t){if(G.phase!=="play"||!G.word)return;
if(growl(t)){setHeard(t,"bad");pushH(t,G.word.w,false,T.growl);return;}
var b=judge(t,G.word.w);
if(b.ok){VK.fails=0;setHeard(b.text,"ok");pushH(b.text,G.word.w,true,"");acceptWord();
try{if(VK.ws&&VK.ws.readyState===1)VK.ws.send(JSON.stringify({action:"reset"}));}catch(e){}}
else{VK.fails++;setHeard(b.text||t,"bad");pushH(b.text||t,G.word.w,false,b.reason);AU.no();showManual();
if(VK.fails>=2)toast(T.sayWhole+G.word.w,"bad");}}
function showManual(){$("okBtn").classList.remove("hidden");}

/* ---------- friends art ---------- */
var FR=[{k:"hatch",n:"\u0414\u0440\u0430\u043a\u043e\u043d\u0447\u0438\u043a"},{k:"bunny",n:"\u0417\u0430\u0439\u0447\u0438\u043a"},{k:"kitten",n:"\u041a\u043e\u0442\u0451\u043d\u043e\u043a"},{k:"fox",n:"\u041b\u0438\u0441\u0451\u043d\u043e\u043a"},{k:"penguin",n:"\u041f\u0438\u043d\u0433\u0432\u0438\u043d"},{k:"girl",n:"\u0414\u0435\u0432\u043e\u0447\u043a\u0430"}];
function limb(c,x1,y1,x2,y2,w,col){c.strokeStyle=col;c.lineWidth=w;c.lineCap="round";c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.stroke();}
function paw(c,x,y,rx,ry,col){c.fillStyle=col;c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);c.fill();}
function eyes(c,x1,x2,y,r,bl){[x1,x2].forEach(function(x){
if(bl){c.strokeStyle="#2b1d3a";c.lineWidth=r*.42;c.lineCap="round";c.beginPath();c.arc(x,y+r*.2,r*.95,Math.PI*1.12,Math.PI*1.88);c.stroke();return;}
c.fillStyle="#fff8ec";c.beginPath();c.ellipse(x,y,r*1.16,r*1.2,0,0,TAU);c.fill();
c.fillStyle="#4b3a63";c.beginPath();c.arc(x+r*.14,y+r*.12,r*.82,0,TAU);c.fill();
c.fillStyle="#140f1e";c.beginPath();c.arc(x+r*.2,y+r*.18,r*.46,0,TAU);c.fill();
c.fillStyle="rgba(255,255,255,.96)";c.beginPath();c.arc(x+r*.5,y-r*.36,r*.3,0,TAU);c.fill();});}
function friend(c,k,s,t,bl,run){c.save();c.scale(s/100,s/100);
var st=run?Math.sin(t*17)*9*run:0,bo=run?Math.abs(Math.sin(t*17))*5*run:Math.sin(t*2.2)*1.6;
c.translate(0,-bo);if(run)c.rotate(-.07*run);
if(k==="hatch"){limb(c,-14,26,-20+st,44,15,"#2fbf9a");paw(c,-21+st,45,10,6,"#57f2a8");
limb(c,14,26,20-st,44,15,"#2fbf9a");paw(c,21-st,45,10,6,"#57f2a8");
c.strokeStyle="#2fbf9a";c.lineWidth=10;c.lineCap="round";c.beginPath();c.moveTo(18,24);c.quadraticCurveTo(40,30,44,12+Math.sin(t*2.4)*4);c.stroke();
c.fillStyle="#ffd23f";c.beginPath();c.moveTo(44,6);c.lineTo(52,12);c.lineTo(44,18);c.closePath();c.fill();
c.fillStyle="#2fbf9a";c.beginPath();c.moveTo(-16,-4);c.quadraticCurveTo(-42,-22,-34,4);c.quadraticCurveTo(-26,10,-14,8);c.closePath();c.fill();
c.beginPath();c.moveTo(16,-4);c.quadraticCurveTo(42,-22,34,4);c.quadraticCurveTo(26,10,14,8);c.closePath();c.fill();
c.fillStyle="#57f2a8";c.beginPath();c.ellipse(0,16,25,27,0,0,TAU);c.fill();
c.fillStyle="#bfefff";c.beginPath();c.ellipse(0,22,15,17,0,0,TAU);c.fill();
limb(c,-22,10,-30-st*.5,26,11,"#57f2a8");paw(c,-31-st*.5,27,7,6,"#2fbf9a");
limb(c,22,10,30+st*.5,26,11,"#57f2a8");paw(c,31+st*.5,27,7,6,"#2fbf9a");
c.fillStyle="#57f2a8";c.beginPath();c.ellipse(0,-14,23,21,0,0,TAU);c.fill();
c.fillStyle="#2fbf9a";c.beginPath();c.moveTo(-14,-28);c.lineTo(-9,-44);c.lineTo(-3,-29);c.closePath();c.fill();
c.beginPath();c.moveTo(4,-29);c.lineTo(10,-42);c.lineTo(14,-28);c.closePath();c.fill();
c.beginPath();c.ellipse(0,-6,12,8,0,0,TAU);c.fill();
eyes(c,-9,9,-18,5,bl);
c.strokeStyle="#1c7f66";c.lineWidth=2;c.beginPath();c.arc(0,-3,6,.15*Math.PI,.85*Math.PI);c.stroke();}
else if(k==="bunny"){limb(c,-11,28,-13+st,44,15,"#f3e3cf");paw(c,-14+st,45,11,7,"#fff3e2");
limb(c,11,28,13-st,44,15,"#f3e3cf");paw(c,14-st,45,11,7,"#fff3e2");
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,18,24,26,0,0,TAU);c.fill();
c.fillStyle="#ffe9d6";c.beginPath();c.ellipse(0,24,14,16,0,0,TAU);c.fill();
limb(c,-21,8,-28-st*.5,26,11,"#fff3e2");paw(c,-29-st*.5,27,7,6,"#ffd9ec");
limb(c,21,8,28+st*.5,26,11,"#fff3e2");paw(c,29+st*.5,27,7,6,"#ffd9ec");
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(-10,-34,7,19,-.14,0,TAU);c.fill();
c.beginPath();c.ellipse(10,-34,7,19,.14,0,TAU);c.fill();
c.fillStyle="#ffb3d9";c.beginPath();c.ellipse(-10,-34,3.2,12,-.14,0,TAU);c.fill();
c.beginPath();c.ellipse(10,-34,3.2,12,.14,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,-9,24,22,0,0,TAU);c.fill();
eyes(c,-9,9,-12,5,bl);
c.fillStyle="#ff7fb8";c.beginPath();c.moveTo(0,-2);c.lineTo(-4,2);c.lineTo(4,2);c.closePath();c.fill();}
else if(k==="kitten"){limb(c,-12,28,-14+st,44,15,"#ef8f36");paw(c,-15+st,45,11,7,"#fff3e2");
limb(c,12,28,14-st,44,15,"#ef8f36");paw(c,15-st,45,11,7,"#fff3e2");
c.strokeStyle="#ef8f36";c.lineWidth=9;c.lineCap="round";c.beginPath();c.moveTo(20,22);c.quadraticCurveTo(44,24,42,-2+Math.sin(t*2.6)*5);c.stroke();
c.fillStyle="#ff9f45";c.beginPath();c.ellipse(0,17,24,26,0,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,23,14,17,0,0,TAU);c.fill();
limb(c,-21,7,-28-st*.5,25,11,"#ff9f45");paw(c,-29-st*.5,26,7,6,"#fff3e2");
limb(c,21,7,28+st*.5,25,11,"#ff9f45");paw(c,29+st*.5,26,7,6,"#fff3e2");
c.fillStyle="#ff9f45";c.beginPath();c.moveTo(-22,-16);c.lineTo(-17,-38);c.lineTo(-5,-22);c.closePath();c.fill();
c.beginPath();c.moveTo(22,-16);c.lineTo(17,-38);c.lineTo(5,-22);c.closePath();c.fill();
c.beginPath();c.ellipse(0,-9,24,22,0,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,1,13,9,0,0,TAU);c.fill();
eyes(c,-9,9,-13,5,bl);
c.fillStyle="#ff7fb8";c.beginPath();c.moveTo(0,-1);c.lineTo(-3.5,2.5);c.lineTo(3.5,2.5);c.closePath();c.fill();}
else if(k==="fox"){limb(c,-12,28,-14+st,44,15,"#e0651f");paw(c,-15+st,45,11,7,"#3a2418");
limb(c,12,28,14-st,44,15,"#e0651f");paw(c,15-st,45,11,7,"#3a2418");
c.strokeStyle="#e0651f";c.lineWidth=13;c.lineCap="round";c.beginPath();c.moveTo(19,22);c.quadraticCurveTo(46,26,44,Math.sin(t*2.2)*4);c.stroke();
c.strokeStyle="#fff3e2";c.lineWidth=8;c.beginPath();c.moveTo(43,4);c.lineTo(44,-1+Math.sin(t*2.2)*4);c.stroke();
c.fillStyle="#ff7a2f";c.beginPath();c.ellipse(0,17,24,26,0,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,24,14,16,0,0,TAU);c.fill();
limb(c,-21,7,-28-st*.5,25,11,"#ff7a2f");paw(c,-29-st*.5,26,7,6,"#3a2418");
limb(c,21,7,28+st*.5,25,11,"#ff7a2f");paw(c,29+st*.5,26,7,6,"#3a2418");
c.fillStyle="#ff7a2f";c.beginPath();c.moveTo(-23,-14);c.lineTo(-19,-40);c.lineTo(-5,-22);c.closePath();c.fill();
c.beginPath();c.moveTo(23,-14);c.lineTo(19,-40);c.lineTo(5,-22);c.closePath();c.fill();
c.beginPath();c.ellipse(0,-9,24,22,0,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.moveTo(-16,-5);c.quadraticCurveTo(0,24,16,-5);c.quadraticCurveTo(0,4,-16,-5);c.fill();
eyes(c,-10,10,-14,5,bl);
c.fillStyle="#2a1a12";c.beginPath();c.ellipse(0,7,4.5,3.5,0,0,TAU);c.fill();}
else if(k==="penguin"){paw(c,-11+st*.6,44,11,6,"#ff9f45");paw(c,11-st*.6,44,11,6,"#ff9f45");
limb(c,-9,30,-10+st*.6,42,14,"#16233f");limb(c,9,30,10-st*.6,42,14,"#16233f");
c.fillStyle="#1b2b52";c.beginPath();c.ellipse(0,8,26,34,0,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,14,18,26,0,0,TAU);c.fill();
limb(c,-24,-2,-30-st*.4,22,12,"#16233f");limb(c,24,-2,30+st*.4,22,12,"#16233f");
c.fillStyle="#1b2b52";c.beginPath();c.ellipse(0,-16,20,18,0,0,TAU);c.fill();
c.fillStyle="#fff3e2";c.beginPath();c.ellipse(0,-13,15,13,0,0,TAU);c.fill();
eyes(c,-8,8,-18,4.6,bl);
c.fillStyle="#ff9f45";c.beginPath();c.moveTo(0,-9);c.lineTo(-7,-3);c.lineTo(7,-3);c.closePath();c.fill();
c.fillStyle="#ff4fd8";c.beginPath();c.ellipse(0,-30,20,7,0,0,TAU);c.fill();c.beginPath();c.arc(0,-38,7,0,TAU);c.fill();}
else{limb(c,-9,30,-10+st,46,12,"#ffcfa8");paw(c,-11+st,48,9,5,"#ff4fd8");
limb(c,9,30,10-st,46,12,"#ffcfa8");paw(c,11-st,48,9,5,"#ff4fd8");
c.fillStyle="#ff4fd8";c.beginPath();c.moveTo(-24,34);c.quadraticCurveTo(-15,4,-13,-4);c.lineTo(13,-4);c.quadraticCurveTo(15,4,24,34);c.quadraticCurveTo(0,40,-24,34);c.closePath();c.fill();
c.fillStyle="#ffd23f";c.beginPath();c.ellipse(0,34,24,5,0,0,TAU);c.fill();
limb(c,-14,0,-25-st*.6,18,10,"#ff4fd8");paw(c,-26-st*.6,19,6,6,"#ffcfa8");
limb(c,14,0,25+st*.6,18,10,"#ff4fd8");paw(c,26+st*.6,19,6,6,"#ffcfa8");
limb(c,0,-8,0,-14,12,"#ffcfa8");
c.fillStyle="#ffcfa8";c.beginPath();c.ellipse(0,-22,20,19,0,0,TAU);c.fill();
c.fillStyle="#5a3a22";c.beginPath();c.arc(0,-26,20,Math.PI,TAU);c.fill();
c.beginPath();c.ellipse(-19,-14,6,13,.2,0,TAU);c.fill();c.beginPath();c.ellipse(19,-14,6,13,-.2,0,TAU);c.fill();
c.fillStyle="#3fe0ff";c.beginPath();c.arc(0,-34,21,Math.PI,TAU);c.fill();c.fillRect(-21,-35,42,7);
c.fillStyle="#fff3e2";c.beginPath();c.arc(0,-55,7,0,TAU);c.fill();
eyes(c,-8,8,-22,4.8,bl);
c.strokeStyle="#c96a52";c.lineWidth=2;c.beginPath();c.arc(0,-14,6,.15*Math.PI,.85*Math.PI);c.stroke();}
c.restore();}
var TH={};
(function(){FR.forEach(function(f){var cv=document.createElement("canvas");cv.width=cv.height=104;
var x=cv.getContext("2d");x.translate(52,54);friend(x,f.k,88,0,false,0);TH[f.k]=cv.toDataURL();});})();

/* ---------- game ---------- */
var G={phase:"start",level:0,fuel:100,ice:110,iceMax:110,melt:0,firing:false,hold:false,
word:null,wi:0,cooldown:0,blink:0,blinkT:2,wordsSaid:0,fullTanks:0,t0:0,elapsed:0,shake:0,rescueT:0,
runner:null,cols:[],puddle:0,dripAcc:0,
fire:[],snow:[],drips:[],ripples:[],hearts:[],steam:[],sparkles:[],dust:[]};
var cvs=$("stage"),ctx=cvs.getContext("2d",{alpha:false}),W=0,H=0,DPR=1,bg=null,L={};
function layout(){var s=clamp(Math.min(W/1180,(H-260)/540),.42,1.3);
L.s=s;L.ds=s*S.ds/100;L.is=s*S.is/100;
L.groundY=H-190;L.iceW=170*L.is;L.iceH=210*L.is;
L.iceX=W*.72;L.iceY=L.groundY-L.iceH*.5;
L.dragonX=W*.24;L.dragonY=L.groundY-88*L.ds;
L.mouthX=L.dragonX+100*L.ds;L.mouthY=L.dragonY-46*L.ds;
L.puddleY=L.groundY+4*L.is;L.runY=L.groundY-52*L.s;}
function resize(){DPR=Math.min(2,window.devicePixelRatio||1);W=innerWidth;H=innerHeight;
cvs.width=W*DPR;cvs.height=H*DPR;cvs.style.width=W+"px";cvs.style.height=H+"px";
ctx.setTransform(DPR,0,0,DPR,0,0);layout();bake();seed();}
function bake(){bg=document.createElement("canvas");bg.width=W*DPR;bg.height=H*DPR;
var b=bg.getContext("2d");b.setTransform(DPR,0,0,DPR,0,0);
var g=b.createLinearGradient(0,0,W*.3,H);g.addColorStop(0,"#050a18");g.addColorStop(.42,"#0a1430");g.addColorStop(.78,"#10224a");g.addColorStop(1,"#16305e");
b.fillStyle=g;b.fillRect(0,0,W,H);
for(var i=0;i<170;i++){b.globalAlpha=rnd(.25,.95);b.fillStyle=i%9?"#fff3e2":"#bfefff";b.beginPath();b.arc(rnd(0,W),rnd(0,H*.6),rnd(.4,1.8),0,TAU);b.fill();}
b.globalAlpha=1;
var mx=W*.86,my=Math.max(70,L.groundY*.22);
var mg=b.createRadialGradient(mx,my,4,mx,my,130);mg.addColorStop(0,"rgba(191,239,255,.5)");mg.addColorStop(1,"rgba(191,239,255,0)");
b.fillStyle=mg;b.beginPath();b.arc(mx,my,130,0,TAU);b.fill();
b.fillStyle="#e8f7ff";b.beginPath();b.arc(mx,my,27,0,TAU);b.fill();
var gY=L.groundY;
[{y:gY*.78,h:gY*.3,c1:"#132a55",c2:"#0c1c3c",n:7,a:.85},{y:gY*.88,h:gY*.24,c1:"#1b3a6f",c2:"#12294f",n:5,a:1},{y:gY*.96,h:gY*.18,c1:"#27528f",c2:"#1a3763",n:4,a:1}].forEach(function(r,li){
b.globalAlpha=r.a;var gg=b.createLinearGradient(0,r.y-r.h,0,r.y+r.h);gg.addColorStop(0,r.c1);gg.addColorStop(1,r.c2);
b.fillStyle=gg;b.beginPath();b.moveTo(-40,r.y+r.h);
var step=(W+80)/r.n,i,px,py;
for(i=0;i<=r.n;i++){px=-40+i*step;py=r.y-r.h*(.55+.45*Math.abs(Math.sin(i*1.7+li*2.1)));b.lineTo(px,py);b.lineTo(px+step*.5,r.y-r.h*.18);}
b.lineTo(W+40,r.y+r.h);b.closePath();b.fill();
b.fillStyle="rgba(191,239,255,.5)";
for(i=0;i<=r.n;i++){px=-40+i*step;py=r.y-r.h*(.55+.45*Math.abs(Math.sin(i*1.7+li*2.1)));
b.beginPath();b.moveTo(px,py);b.lineTo(px-13,py+17);b.lineTo(px-4,py+13);b.lineTo(px+3,py+19);b.lineTo(px+13,py+16);b.closePath();b.fill();}});
b.globalAlpha=1;
var gr=b.createLinearGradient(0,gY-26,0,H);gr.addColorStop(0,"#2a5c9e");gr.addColorStop(.3,"#1b3f77");gr.addColorStop(1,"#0b1b3c");
b.fillStyle=gr;b.fillRect(0,gY-26,W,H-gY+26);}
function seed(){G.snow.length=0;var n=W<700?70:130;
for(var i=0;i<n;i++)G.snow.push({x:rnd(0,W),y:rnd(0,H),r:rnd(.8,3),v:rnd(14,52),d:rnd(-14,14),ph:rnd(0,TAU),far:Math.random()<.55});}
function makeCols(){G.cols=[];for(var i=0;i<44;i++){var u=i/43,e=Math.pow(Math.abs(u-.5)*2,2.2);
G.cols.push({top:.3+Math.random()*.9+e*Math.random()*.4,ph:Math.random()*TAU,wob:.5+Math.random()*.5});}}
function iceHP(l){return Math.round(S.ice*(1+l*.22));}
function nextWord(){var pool=words.slice().sort(function(a,b){return a.n-b.n;});
var head=pool.slice(0,Math.max(3,Math.ceil(pool.length*.5)));
G.word=head[ri(0,head.length-1)];
$("wWord").innerHTML=esc(G.word.w).replace(/\u0440/g,"<em>\u0440</em>");
$("wPos").textContent=T["pos"+pos(G.word.w)];}
function buildQueue(){var q=$("queue");q.innerHTML="<h4>"+T.save+"</h4>";
FR.forEach(function(f,i){var d=document.createElement("div");d.className="chip frozen";d.id="chip"+i;
var im=document.createElement("img");im.src=TH[f.k];d.appendChild(im);q.appendChild(d);});}
function updQueue(){FR.forEach(function(f,i){var c=$("chip"+i);if(c)c.className="chip "+(i<G.level?"free":i===G.level?"active frozen":"frozen");});}
function hint(){var h=$("hint"),left=FR.length-G.level;
if(G.phase==="rescue")h.innerHTML=T.hRescue;
else if(G.phase==="win")h.innerHTML=T.hWin;
else if(G.fuel>=99.5)h.innerHTML=T.hFull.replace("%L%",left);
else if(G.fuel<=.5)h.innerHTML=T.hWord.replace("%W%",esc(G.word?G.word.w:""));
else h.innerHTML=T.hRoar.replace("%L%",left);}
function startGame(mic){$("startVeil").classList.add("hidden");
G.phase="play";G.t0=performance.now();G.level=0;G.fuel=100;G.wordsSaid=0;G.fullTanks=0;G.puddle=0;
G.fire.length=0;G.drips.length=0;G.ripples.length=0;G.hearts.length=0;G.steam.length=0;G.sparkles.length=0;G.dust.length=0;
G.runner=null;G.melt=0;G.iceMax=iceHP(0);G.ice=G.iceMax;makeCols();
SND.load();
if(mic){Mic.start().then(function(ok){if(ok){$("micBtn").className="tbtn on";VK.connect().then(function(r){if(r)$("sayBtn").classList.remove("hidden");});}else toast(T.noMic,"bad");});}
nextWord();buildQueue();updQueue();SND.cue("help_"+FR[0].k);hint();}
function acceptWord(){if(G.phase!=="play"||G.cooldown>0||!G.word)return;
G.cooldown=.9;G.word.n=(G.word.n|0)+1;saveWords();G.wordsSaid++;
var b=G.fuel;G.fuel=clamp(G.fuel+S.refuel,0,100);var d=Math.round(G.fuel-b);
var isF=G.fuel>=99.5&&b<99.5;
if(isF){G.fullTanks++;SND.cue("success");toast(T.full+G.word.w,"full");}
else{SND.cue("word");toast(T.credit+G.word.w+" +"+d+"%");}
setHeard(G.word.w+" \u2714","ok");
setTimeout(function(){if(G.phase==="play"){nextWord();setHeard("","");hint();}},850);
renderW();hint();}
function rescue(){if(G.phase!=="play")return;G.phase="rescue";G.rescueT=0;G.firing=false;AU.fire(false,0);
G.ice=0;G.melt=1;SND.cue("rescue");G.shake=8;
G.runner={k:FR[G.level].k,x:L.iceX,y:L.iceY,s0:L.iceH*.62,s:112*L.s,t:0,st:"e",d:0};
for(var i=0;i<36;i++)G.drips.push({x:L.iceX+rnd(-L.iceW*.45,L.iceW*.45),y:L.iceY+rnd(-30,50),vx:rnd(-90,90),vy:rnd(-160,-40),r:rnd(3,9)*L.is,l:2.4,m:2.4});
for(var j=0;j<14;j++)G.hearts.push({x:L.iceX+rnd(-50,50),y:L.iceY+rnd(-50,20),vy:rnd(-95,-40),vx:rnd(-30,30),l:rnd(1,1.9),m:1.9,s:rnd(9,18)*L.s});
toast(FR[G.level].n+" "+T.saved);hint();}
function nextLevel(){G.level++;G.puddle=clamp(G.puddle+.22,0,1);updQueue();
if(G.level>=FR.length){win();return;}
G.iceMax=iceHP(G.level);G.ice=G.iceMax;G.melt=0;G.dripAcc=0;makeCols();
G.phase="play";G.runner=null;SND.cue("help_"+FR[G.level].k);hint();}
function win(){G.phase="win";G.melt=1;G.ice=0;SND.cue("win");hint();
var st=$("winStars");st.innerHTML="";
FR.forEach(function(f,i){var d=document.createElement("div");d.className="star";d.style.animationDelay=(i*.09)+"s";
var im=document.createElement("img");im.src=TH[f.k];d.appendChild(im);st.appendChild(d);});
$("stWords").textContent=G.wordsSaid;
var s=Math.floor(G.elapsed);$("stTime").textContent=Math.floor(s/60)+":"+String(s%60).padStart(2,"0");
$("stFull").textContent=G.fullTanks;
setTimeout(function(){$("winVeil").classList.remove("hidden");},800);}
function emitFire(dt){var tx=L.iceX-L.iceW*.38,ty=L.iceY-L.iceH*.12+G.melt*L.iceH*.35;
var dx=tx-L.mouthX,dy=ty-L.mouthY,dist=Math.max(60,Math.hypot(dx,dy));
var n=Math.min(12,Math.ceil(dt*300));
for(var i=0;i<n;i++){var life=rnd(.34,.5),sp=dist/life*rnd(.95,1.12),a=Math.atan2(dy,dx)+rnd(-.1,.1);
G.fire.push({x:L.mouthX+rnd(-5,5),y:L.mouthY+rnd(-5,5),vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,l:life,m:life,r:rnd(7,15)*L.s,h:rnd(0,1)});}
if(G.fire.length>340)G.fire.splice(0,G.fire.length-340);}
function drip(){var m=G.melt,w=L.iceW*(1+m*.34),h=L.iceH*(1-m*.5);
G.drips.push({x:L.iceX+rnd(-w*.42,w*.42),y:L.iceY+h*.5-rnd(0,6),vx:rnd(-12,12),vy:rnd(8,34),r:rnd(2.5,6)*L.is*(.6+m*.7),l:2.4,m:2.4});}
function update(dt){Mic.update(dt);
G.cooldown=Math.max(0,G.cooldown-dt);G.blinkT-=dt;if(G.blinkT<=0){G.blink=.12;G.blinkT=rnd(2.4,5.5);}G.blink=Math.max(0,G.blink-dt);
G.shake=Math.max(0,G.shake-dt*26);
var assist=!Mic.on||true;
var want=(Mic.on&&Mic.gate)||(G.hold&&assist);
var firing=G.phase==="play"&&G.fuel>.4&&want&&!VK.on;
if(firing!==G.firing){G.firing=firing;AU.fire(firing,1);hint();}
if(G.phase==="play"){G.elapsed=(performance.now()-G.t0)/1000;
if(firing){G.fuel=Math.max(0,G.fuel-S.drain*dt);G.ice=Math.max(0,G.ice-S.power*dt);G.melt=clamp(1-G.ice/G.iceMax,0,1);
emitFire(dt);G.dripAcc+=dt*(2.2+G.melt*11);while(G.dripAcc>1){G.dripAcc-=1;drip();}
if(Math.random()<dt*(5+G.melt*8))G.steam.push({x:L.iceX+rnd(-60,60)*L.is,y:L.iceY+rnd(-50,50)*L.is,vy:rnd(-46,-18),vx:rnd(-18,18),l:rnd(.9,1.7),m:1.7,r:rnd(10,24)*L.is});
if(Math.random()<dt*(2+G.melt*4))AU.drip();
if(Math.random()<dt*1.1)AU.settle();
if(G.ice<=0)rescue();}
else if(want&&G.fuel<=.4&&Math.random()<dt*1.2)AU.no();}
else if(G.phase==="rescue"){G.rescueT+=dt;G.melt=clamp(G.melt+dt*2.2,0,1);
if(G.melt<1&&Math.random()<dt*22)drip();
var R=G.runner;
if(R){R.t+=dt;
if(R.st==="e"){var k=clamp(R.t/.75,0,1),e=1-Math.pow(1-k,3);
R.s=lerp(R.s0,112*L.s,e);R.x=L.iceX;R.y=lerp(L.iceY,L.runY,e)-Math.sin(k*Math.PI)*26*L.s;
if(k>=1){R.st="r";R.t=0;}}
else{R.y=L.runY;R.x-=S.run*L.s*dt;R.d+=dt*14;
while(R.d>1){R.d-=1;G.dust.push({x:R.x+rnd(-8,14)*L.s,y:L.groundY-rnd(0,5),vx:rnd(20,70)*L.s,vy:rnd(-26,-6),r:rnd(3,8)*L.s,l:.55,m:.55});}
if(R.x<-140*L.s)nextLevel();}}
else nextLevel();
if(G.rescueT>14)nextLevel();}
else if(G.phase==="win"&&Math.random()<dt*10)G.sparkles.push({x:rnd(0,W),y:H+10,vx:rnd(-30,30),vy:rnd(-220,-120),l:rnd(1.2,2.2),m:2.2,c:"#ffd23f",r:rnd(2,5)});
var i,p;
for(i=G.fire.length-1;i>=0;i--){p=G.fire[i];p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy-=40*dt;p.r+=22*dt;if(p.l<=0)G.fire.splice(i,1);}
for(i=G.drips.length-1;i>=0;i--){p=G.drips[i];p.l-=dt;p.vy+=700*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;
if(p.y>=L.puddleY){G.ripples.push({x:p.x,y:L.puddleY,r:p.r*1.2,l:.6,m:.6});G.drips.splice(i,1);continue;}if(p.l<=0)G.drips.splice(i,1);}
for(i=G.ripples.length-1;i>=0;i--){p=G.ripples[i];p.l-=dt;p.r+=44*dt;if(p.l<=0)G.ripples.splice(i,1);}
for(i=G.steam.length-1;i>=0;i--){p=G.steam[i];p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.r+=18*dt;if(p.l<=0)G.steam.splice(i,1);}
for(i=G.dust.length-1;i>=0;i--){p=G.dust[i];p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=40*dt;p.r+=10*dt;if(p.l<=0)G.dust.splice(i,1);}
for(i=G.hearts.length-1;i>=0;i--){p=G.hearts[i];p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=26*dt;if(p.l<=0)G.hearts.splice(i,1);}
for(i=G.sparkles.length-1;i>=0;i--){p=G.sparkles[i];p.l-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=180*dt;if(p.l<=0)G.sparkles.splice(i,1);}
G.snow.forEach(function(s){s.y+=s.v*dt*(s.far?.55:1);s.x+=(s.d+Math.sin(s.ph+performance.now()/1400)*10)*dt;
if(s.y>H+6){s.y=-6;s.x=rnd(0,W);}if(s.x<-8)s.x=W+8;if(s.x>W+8)s.x=-8;});
hud();wave();}
function hud(){var f=Math.round(G.fuel),m=Math.round(G.melt*100);
$("fuelNum").textContent=f+"%";$("fuelFill").style.width=f+"%";
$("fuelFill").className=f>=99.5?"max":f<=20?"low":"";
$("meltNum").textContent=m+"%";$("meltFill").style.width=m+"%";
$("micNum").textContent=Math.round(Mic.level*100);$("micFill").style.width=(Mic.level*100)+"%";
var sc=Math.round(Mic.score*100);
$("trillFill").style.width=sc+"%";$("trillGate").style.left=(Mic.th()*100)+"%";
$("trillNum").textContent=!Mic.on?T.micOff:Mic.gate?T.rrr:(Mic.level>.06?Math.round(Mic.freq)+" \u0413\u0446":T.silence);
$("trillG").className="gauge"+(Mic.gate?" hot":"");
$("dock").className="dock"+(G.fuel<=1&&G.phase==="play"?" hungry":"");
$("roarBtn").className=G.hold?"held":"";
$("listenState").textContent=VK.on?T.speak:(Mic.on?T.listen:T.micOff);}
function wave(){var c=$("wave").getContext("2d"),w=116,h=64;
c.clearRect(0,0,w,h);c.fillStyle="#050d1e";c.fillRect(0,0,w,h);
c.strokeStyle=VK.on?"#ff4fd8":Mic.gate?"#ffd23f":"#3fe0ff";c.lineWidth=2;c.beginPath();
if(Mic.on&&Mic.an&&Mic.td){var n=Mic.td.length,st=Math.floor(n/w);
for(var x=0;x<w;x++){var v=(Mic.td[x*st]-128)/128,y=h/2+v*h*.46;if(!x)c.moveTo(x,y);else c.lineTo(x,y);}}
else{c.moveTo(0,h/2);c.lineTo(w,h/2);}c.stroke();}
function aurora(t){ctx.save();ctx.globalCompositeOperation="lighter";
var cols=[["rgba(63,224,255,","0.16"],["rgba(124,255,212,","0.13"],["rgba(255,79,216,","0.10"]];
for(var k=0;k<3;k++){var base=H*(.16+k*.075),amp=26+k*12,sp=.00022+k*.00008;
var g=ctx.createLinearGradient(0,base-70,0,base+90);
g.addColorStop(0,cols[k][0]+"0)");g.addColorStop(.45,cols[k][0]+cols[k][1]+")");g.addColorStop(1,cols[k][0]+"0)");
ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-20,base+90);
for(var x=-20;x<=W+20;x+=22){var y=base+Math.sin(x*.006+t*sp*1000+k*1.7)*amp+Math.sin(x*.0021-t*sp*620)*amp*.6;ctx.lineTo(x,y);}
ctx.lineTo(W+20,base+90);ctx.closePath();ctx.fill();}
ctx.restore();}
function dragonEye(cx,cy,s,lid){ctx.fillStyle="#fff8ec";ctx.beginPath();ctx.ellipse(cx,cy,12*s,12.4*s,0,0,TAU);ctx.fill();
var ig=ctx.createRadialGradient(cx+2*s,cy-1*s,1,cx+2*s,cy+1*s,8.6*s);
ig.addColorStop(0,"#ffe27a");ig.addColorStop(.55,"#ff9f2e");ig.addColorStop(1,"#c2451a");
ctx.fillStyle=ig;ctx.beginPath();ctx.arc(cx+2*s,cy+.4*s,8.4*s,0,TAU);ctx.fill();
ctx.fillStyle="#160d1f";ctx.beginPath();ctx.ellipse(cx+2.6*s,cy+1*s,4.4*s,4.9*s,0,0,TAU);ctx.fill();
ctx.fillStyle="rgba(255,255,255,.97)";ctx.beginPath();ctx.arc(cx+5.4*s,cy-4.2*s,2.9*s,0,TAU);ctx.fill();
ctx.fillStyle="rgba(255,255,255,.62)";ctx.beginPath();ctx.arc(cx-1.4*s,cy+4.6*s,1.5*s,0,TAU);ctx.fill();
if(lid>.02){ctx.save();ctx.beginPath();ctx.ellipse(cx,cy,12.4*s,12.8*s,0,0,TAU);ctx.clip();
ctx.fillStyle="#f08a2a";ctx.fillRect(cx-13*s,cy-13.4*s,26*s,26*s*lid);ctx.restore();}
ctx.strokeStyle="rgba(150,60,20,.5)";ctx.lineWidth=1.6*s;ctx.beginPath();ctx.ellipse(cx,cy,12*s,12.4*s,0,0,TAU);ctx.stroke();}
function dragon(t){var s=L.ds,x=L.dragonX,y=L.dragonY,f=G.firing;
var br=Math.sin(t*1.9)*3*s,wg=Math.sin(t*(f?11:3.1))*(f?.5:.26),tired=G.fuel<=.5&&!f;
ctx.save();ctx.translate(x,y+br+(tired?3*s:0));
ctx.fillStyle="rgba(3,8,20,.45)";ctx.beginPath();ctx.ellipse(0,90*s,92*s,16*s,0,0,TAU);ctx.fill();
ctx.strokeStyle="#e0561d";ctx.lineWidth=18*s;ctx.lineCap="round";
ctx.beginPath();ctx.moveTo(-34*s,40*s);ctx.quadraticCurveTo(-104*s,54*s+Math.sin(t*2.3)*10*s,-122*s,12*s+Math.sin(t*2.3)*14*s);ctx.stroke();
var tx=-122*s,ty=12*s+Math.sin(t*2.3)*14*s;
ctx.fillStyle="#ffd23f";ctx.beginPath();ctx.moveTo(tx,ty-14*s);ctx.lineTo(tx-22*s,ty);ctx.lineTo(tx,ty+14*s);ctx.closePath();ctx.fill();
ctx.save();ctx.translate(-6*s,-24*s);ctx.rotate(-.5+wg*.7);
var g2=ctx.createLinearGradient(0,0,-70*s,-60*s);g2.addColorStop(0,"#c2352a");g2.addColorStop(1,"#8a1f4a");
ctx.fillStyle=g2;ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(-58*s,-72*s,-98*s,-30*s);ctx.quadraticCurveTo(-58*s,-14*s,0,10*s);ctx.closePath();ctx.fill();ctx.restore();
limb(ctx,-24*s,52*s,-28*s,80*s,24*s,"#d9501c");limb(ctx,26*s,52*s,30*s,80*s,24*s,"#d9501c");
paw(ctx,-30*s,84*s,20*s,11*s,"#e0561d");paw(ctx,32*s,84*s,20*s,11*s,"#e0561d");
ctx.fillStyle="#ffd23f";[-30,32].forEach(function(dx){for(var j=-1;j<2;j++){ctx.beginPath();ctx.ellipse((dx+j*8)*s,90*s,3.6*s,4.6*s,0,0,TAU);ctx.fill();}});
var bg=ctx.createLinearGradient(-50*s,-60*s,50*s,70*s);bg.addColorStop(0,"#ffb03a");bg.addColorStop(.5,"#ff7a1f");bg.addColorStop(1,"#e0431c");
ctx.fillStyle=bg;ctx.beginPath();ctx.ellipse(0,26*s,56*s,60*s,0,0,TAU);ctx.fill();
ctx.fillStyle="#ffe0a8";ctx.beginPath();ctx.ellipse(6*s,38*s,35*s,42*s,0,0,TAU);ctx.fill();
ctx.strokeStyle="rgba(200,110,40,.42)";ctx.lineWidth=2*s;
for(var i=0;i<4;i++){ctx.beginPath();ctx.arc(6*s,(20+i*15)*s,27*s-i*3*s,.15*Math.PI,.85*Math.PI);ctx.stroke();}
ctx.fillStyle="#ffd23f";
for(var k=0;k<5;k++){var px=(-30+k*13)*s,py=(-24-Math.sin(k*.8)*10)*s;
ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(px+5*s,py-16*s);ctx.lineTo(px+11*s,py+2*s);ctx.closePath();ctx.fill();}
ctx.save();ctx.translate(2*s,-28*s);ctx.rotate(-.28+wg);
var g3=ctx.createLinearGradient(0,0,-70*s,-80*s);g3.addColorStop(0,"#ff8a1f");g3.addColorStop(.6,"#ff3b2f");g3.addColorStop(1,"#ff4fd8");
ctx.fillStyle=g3;ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(-46*s,-94*s,-106*s,-52*s);ctx.quadraticCurveTo(-56*s,-18*s,0,14*s);ctx.closePath();ctx.fill();
ctx.strokeStyle="rgba(90,20,40,.4)";ctx.lineWidth=2.4*s;
for(var m=1;m<4;m++){ctx.beginPath();ctx.moveTo(0,4*s);ctx.lineTo((-30-m*22)*s,(-64+m*13)*s);ctx.stroke();}
ctx.restore();
ctx.fillStyle=bg;ctx.beginPath();ctx.moveTo(18*s,-10*s);ctx.quadraticCurveTo(52*s,-30*s,58*s,-54*s);
ctx.lineTo(84*s,-42*s);ctx.quadraticCurveTo(58*s,-6*s,32*s,16*s);ctx.closePath();ctx.fill();
ctx.save();ctx.translate(64*s,-58*s);ctx.rotate(f?-.12:tired?.07:Math.sin(t*1.5)*.04);
var hg=ctx.createLinearGradient(-24*s,-24*s,34*s,20*s);hg.addColorStop(0,"#ffb03a");hg.addColorStop(1,"#ff6a1c");
ctx.fillStyle=hg;ctx.beginPath();ctx.ellipse(0,0,33*s,26*s,0,0,TAU);ctx.fill();
ctx.beginPath();ctx.ellipse(25*s,6*s,21*s,15*s,.12,0,TAU);ctx.fill();
ctx.fillStyle="#ffe0a8";ctx.beginPath();ctx.ellipse(27*s,11*s,17*s,9*s,.12,0,TAU);ctx.fill();
ctx.fillStyle="#ffd23f";
ctx.beginPath();ctx.moveTo(-10*s,-20*s);ctx.lineTo(-21*s,-46*s);ctx.lineTo(-2*s,-24*s);ctx.closePath();ctx.fill();
ctx.beginPath();ctx.moveTo(6*s,-22*s);ctx.lineTo(2*s,-46*s);ctx.lineTo(17*s,-24*s);ctx.closePath();ctx.fill();
dragonEye(6*s,-7*s,s,G.blink>0?.94:tired?.3:.05);
ctx.strokeStyle="#c2451a";ctx.lineWidth=2.8*s;ctx.lineCap="round";ctx.beginPath();
ctx.moveTo(-5*s,(tired?-20:-22)*s);ctx.quadraticCurveTo(6*s,(tired?-25:-26)*s,16*s,(tired?-19:-23)*s);ctx.stroke();
ctx.fillStyle="#b8391a";ctx.beginPath();ctx.ellipse(39*s,2*s,2.8*s,2.1*s,0,0,TAU);ctx.fill();
if(f){ctx.fillStyle="#5c1206";ctx.beginPath();ctx.ellipse(35*s,12*s,16*s,11*s,.1,0,TAU);ctx.fill();
var mg=ctx.createRadialGradient(39*s,12*s,1,39*s,12*s,17*s);
mg.addColorStop(0,"#fff3e2");mg.addColorStop(.4,"#ffd23f");mg.addColorStop(1,"rgba(255,59,47,0)");
ctx.fillStyle=mg;ctx.beginPath();ctx.arc(39*s,12*s,17*s,0,TAU);ctx.fill();
ctx.fillStyle="#fff3e2";ctx.beginPath();ctx.moveTo(26*s,5*s);ctx.lineTo(31*s,13*s);ctx.lineTo(35*s,5*s);ctx.closePath();ctx.fill();}
else{ctx.strokeStyle="#a8331a";ctx.lineWidth=2.6*s;ctx.beginPath();
ctx.arc(31*s,7*s,9*s,tired?.85*Math.PI:.1*Math.PI,tired?1.95*Math.PI:.75*Math.PI);ctx.stroke();}
if(tired){ctx.fillStyle="rgba(63,224,255,.85)";var dy=(-2+Math.sin(t*3)*2)*s;
ctx.beginPath();ctx.ellipse(-16*s,dy,3.2*s,4.6*s,.2,0,TAU);ctx.fill();}
ctx.restore();ctx.restore();}
function puddle(){var a=clamp(Math.max(G.puddle,G.melt*.9),0,1);if(a<=.01)return;
var w=L.iceW*(.42+a*.95),h=(7+a*15)*L.is,x=L.iceX,y=L.puddleY;
var g=ctx.createRadialGradient(x,y,2,x,y,w);
g.addColorStop(0,"rgba(124,255,212,"+(.15+a*.2)+")");g.addColorStop(.6,"rgba(63,224,255,"+(.14+a*.22)+")");g.addColorStop(1,"rgba(41,98,180,0)");
ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y,w,h,0,0,TAU);ctx.fill();
ctx.strokeStyle="rgba(191,239,255,"+(.14+a*.28)+")";ctx.lineWidth=1.6*L.is;
ctx.beginPath();ctx.ellipse(x,y,w*.92,h*.86,0,0,TAU);ctx.stroke();
G.ripples.forEach(function(r){var al=clamp(r.l/r.m,0,1)*.5;
ctx.strokeStyle="rgba(210,246,255,"+al+")";ctx.lineWidth=1.5*L.is;
ctx.beginPath();ctx.ellipse(r.x,r.y,r.r*2.2,r.r*.7,0,0,TAU);ctx.stroke();});}
function ice(t){if(G.phase==="win")return;var m=clamp(G.melt,0,1);if(m>=.999)return;
var w=L.iceW*(1+m*.34),h=L.iceH*(1-m*.5),x=L.iceX,y=L.iceY,tex=Math.pow(1-m,1.35);
var gl=ctx.createRadialGradient(x,y,10,x,y,w*1.4);
gl.addColorStop(0,"rgba(63,224,255,"+(.2+m*.2)+")");gl.addColorStop(1,"rgba(63,224,255,0)");
ctx.fillStyle=gl;ctx.beginPath();ctx.arc(x,y,w*1.4,0,TAU);ctx.fill();
var tops=[],i;
for(i=0;i<G.cols.length;i++){var c=G.cols[i],u=i/(G.cols.length-1);
var px=(u-.5)*w*(1-m*.24);
var wob=Math.sin(t*2.4+c.ph)*2*(.25+m);
var ty=-h/2+h*1.28*m*c.top*(.6+c.wob*.4)+wob;
ty=Math.min(ty,h/2-2);tops.push({x:px,y:ty});}
ctx.save();ctx.translate(x,y);
function path(){ctx.beginPath();ctx.moveTo(tops[0].x,tops[0].y);
for(var j=0;j<tops.length-1;j++){var a=tops[j],b=tops[j+1];ctx.quadraticCurveTo(a.x,a.y,(a.x+b.x)/2,(a.y+b.y)/2);}
ctx.lineTo(tops[tops.length-1].x,h/2);ctx.lineTo(tops[0].x,h/2);ctx.closePath();}
ctx.save();path();ctx.clip();
if(m<.85){ctx.globalAlpha=clamp(.5+m*.5,0,1);
friend(ctx,FR[Math.min(G.level,FR.length-1)].k,h*.66,t,G.blink>0,0);ctx.globalAlpha=1;}
var tn=ctx.createLinearGradient(-w/2,-h/2,w/2,h/2);
tn.addColorStop(0,"rgba(63,224,255,"+(.42*tex+.06)+")");tn.addColorStop(.5,"rgba(191,239,255,"+(.22*tex+.04)+")");tn.addColorStop(1,"rgba(41,98,180,"+(.44*tex+.08)+")");
ctx.fillStyle=tn;ctx.fillRect(-w,-h,w*2,h*2);
ctx.globalAlpha=.3*tex;ctx.fillStyle="#fff";
ctx.beginPath();ctx.moveTo(-w/2,-h/2);ctx.lineTo(-w*.08,-h/2);ctx.lineTo(-w/2,h*.2);ctx.closePath();ctx.fill();
ctx.globalAlpha=.5*tex;
for(i=0;i<18;i++){var a2=i*2.399,rr=(i/18)*w*.44;ctx.beginPath();ctx.arc(Math.cos(a2)*rr,Math.sin(a2)*rr*1.1,1.7*L.is,0,TAU);ctx.fill();}
ctx.globalAlpha=1;
var wt=ctx.createLinearGradient(-w*.3,-h/2,-w*.1,h/2);
wt.addColorStop(0,"rgba(255,255,255,"+(.1+m*.34)+")");wt.addColorStop(.5,"rgba(255,255,255,0)");wt.addColorStop(1,"rgba(255,255,255,"+(.05+m*.18)+")");
ctx.fillStyle=wt;ctx.fillRect(-w,-h,w*2,h*2);
if(G.firing){var ht=ctx.createLinearGradient(-w/2,0,w*.2,0);
ht.addColorStop(0,"rgba(255,170,60,"+(.3+m*.1)+")");ht.addColorStop(1,"rgba(255,120,40,0)");
ctx.fillStyle=ht;ctx.fillRect(-w,-h,w*2,h*2);}
ctx.restore();
path();ctx.strokeStyle="rgba(210,246,255,"+(.55+m*.4)+")";ctx.lineWidth=(3.2-m*1.4)*L.is;ctx.stroke();
ctx.restore();
var bw=L.iceW*.95,bh=8*L.is,bx=x-bw/2,by=y-L.iceH*.5-26*L.is,fr=G.ice/G.iceMax;
ctx.fillStyle="rgba(5,10,24,.72)";ctx.fillRect(bx,by,bw,bh);
var hg=ctx.createLinearGradient(bx,0,bx+bw,0);hg.addColorStop(0,"#3fe0ff");hg.addColorStop(1,"#bfefff");
ctx.fillStyle=hg;ctx.fillRect(bx,by,Math.max(0,bw*fr),bh);
ctx.fillStyle="#bfefff";ctx.font="800 "+(11*L.is)+"px Nunito,sans-serif";ctx.textAlign="center";
ctx.fillText(T.meltPct+Math.round(m*100)+"%",x,by-6*L.is);}
function drips(){G.drips.forEach(function(d){var a=clamp(d.l/d.m,0,1);
var g=ctx.createLinearGradient(d.x,d.y-d.r*1.6,d.x,d.y+d.r);
g.addColorStop(0,"rgba(210,246,255,"+(.55*a)+")");g.addColorStop(1,"rgba(63,224,255,"+(.9*a)+")");
ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(d.x,d.y-d.r*1.8);
ctx.quadraticCurveTo(d.x+d.r,d.y-d.r*.2,d.x,d.y+d.r);ctx.quadraticCurveTo(d.x-d.r,d.y-d.r*.2,d.x,d.y-d.r*1.8);ctx.fill();
ctx.fillStyle="rgba(255,255,255,"+(.6*a)+")";ctx.beginPath();ctx.arc(d.x-d.r*.3,d.y-d.r*.2,d.r*.24,0,TAU);ctx.fill();});}
function render(t){ctx.setTransform(DPR,0,0,DPR,0,0);
var sh=G.shake;if(sh>.2)ctx.translate(rnd(-sh,sh),rnd(-sh,sh));
if(bg)ctx.drawImage(bg,0,0,W,H);
aurora(t);
ctx.fillStyle="rgba(191,239,255,.5)";
G.snow.forEach(function(p){if(p.far){ctx.beginPath();ctx.arc(p.x,p.y,p.r*.7,0,TAU);ctx.fill();}});
if(G.firing){var g0=ctx.createRadialGradient(L.iceX,L.groundY,10,L.iceX,L.groundY,280*L.s);
g0.addColorStop(0,"rgba(255,138,31,.28)");g0.addColorStop(1,"rgba(255,138,31,0)");
ctx.fillStyle=g0;ctx.beginPath();ctx.ellipse(L.iceX,L.groundY,280*L.s,64*L.s,0,0,TAU);ctx.fill();}
puddle();ice(t);dragon(t);
G.dust.forEach(function(p){ctx.fillStyle="rgba(191,239,255,"+(clamp(p.l/p.m,0,1)*.45)+")";ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();});
if(G.runner){var R=G.runner;
ctx.fillStyle="rgba(3,8,20,.4)";ctx.beginPath();ctx.ellipse(R.x,L.groundY+2,R.s*.34,R.s*.08,0,0,TAU);ctx.fill();
ctx.save();ctx.translate(R.x,R.y);friend(ctx,R.k,R.s,t,false,R.st==="r"?1:0);ctx.restore();}
drips();
ctx.save();ctx.globalCompositeOperation="lighter";
G.fire.forEach(function(p){var a=clamp(p.l/p.m,0,1);
var col=p.h<.3?"255,243,226":p.h<.6?"255,210,63":p.h<.85?"255,138,31":"255,59,47";
var g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);
g.addColorStop(0,"rgba("+col+","+(a*.9)+")");g.addColorStop(.55,"rgba(255,79,216,"+(a*.18)+")");g.addColorStop(1,"rgba(255,59,47,0)");
ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();});
if(G.firing){var gm=ctx.createRadialGradient(L.mouthX,L.mouthY,2,L.mouthX,L.mouthY,58*L.s);
gm.addColorStop(0,"rgba(255,243,226,.85)");gm.addColorStop(.4,"rgba(255,210,63,.4)");gm.addColorStop(1,"rgba(255,59,47,0)");
ctx.fillStyle=gm;ctx.beginPath();ctx.arc(L.mouthX,L.mouthY,58*L.s,0,TAU);ctx.fill();}
G.sparkles.forEach(function(p){ctx.fillStyle=p.c;ctx.globalAlpha=clamp(p.l/p.m,0,1);ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();});
ctx.globalAlpha=1;ctx.restore();
G.steam.forEach(function(p){var a=clamp(p.l/p.m,0,1)*.28;
var g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);
g.addColorStop(0,"rgba(255,255,255,"+a+")");g.addColorStop(1,"rgba(191,239,255,0)");
ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();});
G.hearts.forEach(function(p){ctx.save();ctx.translate(p.x,p.y);ctx.scale(p.s/16,p.s/16);ctx.globalAlpha=clamp(p.l/p.m,0,1);
ctx.fillStyle="#ff4fd8";ctx.beginPath();ctx.moveTo(0,6);ctx.bezierCurveTo(-12,-4,-8,-14,0,-7);ctx.bezierCurveTo(8,-14,12,-4,0,6);ctx.fill();ctx.restore();});
ctx.globalAlpha=1;
ctx.fillStyle="rgba(255,255,255,.85)";
G.snow.forEach(function(p){if(!p.far){ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();}});
var v=ctx.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.78);
v.addColorStop(0,"rgba(0,0,0,0)");v.addColorStop(1,"rgba(2,5,14,.62)");
ctx.fillStyle=v;ctx.fillRect(0,0,W,H);
ctx.setTransform(DPR,0,0,DPR,0,0);}

/* ---------- ui wiring ---------- */
function renderW(){var b=$("wlist");b.innerHTML="";
words.forEach(function(w,i){var r=document.createElement("div");r.className="wrow";
r.innerHTML='<span class="sp">'+esc(w.w).replace(/\u0440/g,"<em>\u0440</em>")+'</span><span class="tag">'+T["pos"+pos(w.w)]+'</span><span class="tag">\u00d7'+(w.n|0)+'</span>';
var d=document.createElement("button");d.className="iconbtn";d.textContent="\u2715";
d.onclick=function(){words.splice(i,1);if(!words.length)words=[{w:"\u0440\u0430\u043a",n:0}];saveWords();renderW();if(G.word&&words.indexOf(G.word)<0)nextWord();};
r.appendChild(d);b.appendChild(r);});}
$("addWord").onclick=function(){var v=$("newWord").value.trim().replace(/\s+/g," ");if(!v)return;
if(words.some(function(w){return w.w===v;})){$("newWord").value="";return;}
words.push({w:v,n:0});saveWords();$("newWord").value="";renderW();};
function syncUI(){$("setTrill").value=S.trill;$("outTrill").textContent=Math.round(Mic.th()*100)+"%";
$("setHold").value=S.hold;$("outHold").textContent=S.hold;
$("setMatch").value=S.match;$("outMatch").textContent=S.match+"%";
$("setIce").value=S.ice;$("outIce").textContent=S.ice;
$("setDrain").value=S.drain;$("outDrain").textContent=S.drain;
$("setPower").value=S.power;$("outPower").textContent=S.power;
$("setRefuel").value=S.refuel;$("outRefuel").textContent="+"+S.refuel;
$("setRun").value=S.run;$("outRun").textContent=S.run;
$("setDs").value=S.ds;$("outDs").textContent=S.ds+"%";
$("setIs").value=S.is;$("outIs").textContent=S.is+"%";
$("swNeedR").className="sw"+(S.needR?" on":"");
$("swManual").className="sw"+(S.manual?" on":"");
if(S.manual)$("okBtn").classList.remove("hidden");}
[["setTrill","trill"],["setHold","hold"],["setMatch","match"],["setIce","ice"],["setDrain","drain"],["setPower","power"],["setRefuel","refuel"],["setRun","run"],["setDs","ds"],["setIs","is"]].forEach(function(p){
$(p[0]).addEventListener("input",function(){S[p[1]]=+this.value;saveS();syncUI();layout();bake();
if(G.phase==="play"){G.iceMax=iceHP(G.level);G.ice=Math.min(G.ice,G.iceMax);G.melt=clamp(1-G.ice/G.iceMax,0,1);}});});
function sw(id,key,after){var e=$(id);var tg=function(){S[key]=!S[key];saveS();syncUI();if(after)after();};
e.onclick=tg;}
sw("swNeedR","needR");sw("swManual","manual",function(){if(S.manual)$("okBtn").classList.remove("hidden");});
Array.prototype.forEach.call(document.querySelectorAll(".tabs button"),function(b){
b.onclick=function(){Array.prototype.forEach.call(document.querySelectorAll(".tabs button"),function(x){x.classList.remove("on");});
b.classList.add("on");
Array.prototype.forEach.call(document.querySelectorAll(".tab"),function(t){t.classList.remove("on");});
$("tab-"+b.dataset.tab).classList.add("on");};});
$("cabBtn").onclick=function(){$("cabVeil").classList.remove("hidden");renderW();renderH();syncUI();};
$("closeCab").onclick=function(){$("cabVeil").classList.add("hidden");};
$("cabVeil").addEventListener("click",function(e){if(e.target===$("cabVeil"))$("cabVeil").classList.add("hidden");});
$("soundBtn").onclick=function(){S.sound=!S.sound;saveS();AU.init();AU.resume();AU.vol();
this.textContent=S.sound?"\ud83d\udd0a":"\ud83d\udd07";this.className="tbtn "+(S.sound?"on":"off");};
$("micBtn").onclick=function(){var b=this;
if(Mic.on){Mic.stop();b.className="tbtn off";$("sayBtn").classList.add("hidden");return;}
Mic.start().then(function(ok){if(ok){b.className="tbtn on";VK.connect().then(function(r){if(r)$("sayBtn").classList.remove("hidden");});}
else toast(T.noMic,"bad");});};
$("restartBtn").onclick=function(){AU.init();AU.resume();startGame(Mic.on);};
$("againBtn").onclick=function(){startGame(Mic.on);};
$("startMic").onclick=function(){AU.init();AU.resume();startGame(true);};
$("startNoMic").onclick=function(){AU.init();AU.resume();startGame(false);};
var rb=$("roarBtn");
rb.addEventListener("pointerdown",function(e){e.preventDefault();G.hold=true;rb.classList.add("held");});
rb.addEventListener("pointerup",function(){G.hold=false;rb.classList.remove("held");});
rb.addEventListener("pointercancel",function(){G.hold=false;rb.classList.remove("held");});
rb.addEventListener("pointerleave",function(){G.hold=false;rb.classList.remove("held");});
var sb=$("sayBtn");
sb.addEventListener("pointerdown",function(e){e.preventDefault();sb.classList.add("rec");sb.textContent="\ud83c\udf99 "+T.speak;VK.start();});
function sbUp(){sb.classList.remove("rec");sb.textContent="\ud83c\udfa4 "+T.say;VK.stop();}
sb.addEventListener("pointerup",sbUp);sb.addEventListener("pointercancel",sbUp);sb.addEventListener("pointerleave",sbUp);
$("okBtn").onclick=function(){pushH(G.word?G.word.w:"\u2014",G.word?G.word.w:"",true,"\u0432\u0440\u0443\u0447\u043d\u0443\u044e");acceptWord();};
document.addEventListener("keydown",function(e){var t=document.activeElement?document.activeElement.tagName:"";
if(t==="INPUT"||t==="TEXTAREA"||t==="SELECT")return;
if(e.code==="Space"&&!e.repeat){e.preventDefault();G.hold=true;rb.classList.add("held");}
if(e.code==="KeyR"&&!e.repeat){e.preventDefault();sb.classList.add("rec");sb.textContent="\ud83c\udf99 "+T.speak;VK.start();}
if(e.code==="Escape")$("cabVeil").classList.add("hidden");});
document.addEventListener("keyup",function(e){
if(e.code==="Space"){G.hold=false;rb.classList.remove("held");}
if(e.code==="KeyR")sbUp();});
window.addEventListener("blur",function(){G.hold=false;rb.classList.remove("held");});
resize();
window.addEventListener("resize",resize);
syncUI();renderW();hint();setHeard("","");
var last=performance.now();
function frame(now){var dt=Math.min(.05,(now-last)/1000);last=now;update(dt);render(now/1000);requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script>
</body>
</html>
"""

with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(HTML)

data = io.open(OUT, encoding="utf-8").read()
assert "DRXGAME v14" in data
assert len(data) > 40000
print("OK index.html bytes=%d" % len(data.encode("utf-8")))
print("OK cyrillic runtime via \\u escapes, source is pure ASCII")