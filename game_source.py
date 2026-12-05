import os, io, shutil
BASE = os.path.dirname(os.path.abspath(__file__))
HTML = r"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Dragon Rrr</title>
<script>
(function(){
  var P=8766,H=location.hostname||"127.0.0.1";
  try{var x=new XMLHttpRequest();x.open("GET","config.json",false);x.send(null);
    if(x.status>=200&&x.status<300){var c=JSON.parse(x.responseText);if(c&&c.wsPort)P=c.wsPort;}}catch(e){}
  if(window.WebSocket&&!window.__shim){window.__shim=1;
    var N=window.WebSocket;
    function W(u,p){var s=String(u);
      if(s.indexOf("ws://")===0||s.indexOf("wss://")===0){s="ws://"+H+":"+P+"/";}
      return (p===undefined)?new N(s):new N(s,p);}
    W.prototype=N.prototype;W.CONNECTING=0;W.OPEN=1;W.CLOSING=2;W.CLOSED=3;
    window.WebSocket=W;}
})();
window.addEventListener("error",function(ev){try{console.error("[DragonRrr]",ev.message,ev.filename,ev.lineno);}catch(e){}});
</script>
<style>
:root{
--abyss:#04070f;--deep:#081226;--frost:#0e2247;--surface:#132a55;--overlay:#0c1830;
--ice:#3fe0ff;--pale:#c7f2ff;--mint:#68ffc4;--fire:#ff8a1f;--ember:#ff3b2f;--gold:#ffd23f;
--magic:#ff45c8;--ok:#4bf2a1;--warn:#ffb020;--bad:#ff5a5a;--info:#59c2ff;
--warm:#fff4e6;--cool:#8ea6c8;--line:rgba(120,168,230,.22);
--sh:0 18px 46px rgba(2,6,18,.66);--dockH:230px}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%}
body{background:var(--abyss);color:var(--warm);overflow:hidden;
font-family:"Nunito","Segoe UI",system-ui,sans-serif;font-weight:700;letter-spacing:.2px}
button{font-family:inherit;font-weight:800;cursor:pointer;border:0;color:inherit}
#stage{position:fixed;inset:0;display:block;touch-action:none}
.hud{position:fixed;top:0;left:0;right:0;padding:10px 14px;display:flex;gap:10px;
align-items:flex-start;flex-wrap:wrap;z-index:20;pointer-events:none}
.hud>*{pointer-events:auto}
.brand{display:flex;align-items:center;gap:9px;padding:8px 15px 8px 11px;border-radius:999px;
background:linear-gradient(135deg,rgba(255,138,31,.24),rgba(255,69,200,.16)),var(--overlay);
border:1px solid var(--line);box-shadow:var(--sh)}
.brand svg{width:28px;height:28px;filter:drop-shadow(0 0 8px rgba(255,138,31,.65))}
.brand b{font-size:14px;letter-spacing:.7px;display:block;line-height:1.1}
.brand i{font-style:normal;font-size:9px;color:var(--cool);letter-spacing:.5px}
.gauges{display:flex;gap:9px;flex:1;min-width:270px;flex-wrap:wrap}
.g{flex:1;min-width:142px;padding:7px 12px;border-radius:15px;background:var(--overlay);
border:1px solid var(--line);box-shadow:var(--sh);transition:.2s}
.g.hot{border-color:var(--fire);box-shadow:0 0 20px rgba(255,138,31,.42)}
.g.full{border-color:var(--gold);box-shadow:0 0 20px rgba(255,210,63,.42)}
.g.mute{border-color:rgba(255,69,200,.5);box-shadow:0 0 16px rgba(255,69,200,.28)}
.g .lab{display:flex;justify-content:space-between;align-items:baseline;gap:6px;
font-size:9px;letter-spacing:1.1px;text-transform:uppercase;color:var(--cool);margin-bottom:5px}
.g .lab b{font-size:12.5px;letter-spacing:0;color:var(--warm);font-variant-numeric:tabular-nums}
.bar{height:11px;border-radius:7px;background:#050d1e;border:1px solid var(--line);overflow:hidden;position:relative}
.bar i{display:block;height:100%;width:0;border-radius:7px}
#fuelFill{background:linear-gradient(90deg,var(--ember),var(--fire) 46%,var(--gold))}
#fuelFill.low{background:linear-gradient(90deg,#7d2416,var(--bad));animation:pl .7s infinite}
#fuelFill.max{background:linear-gradient(90deg,var(--gold),var(--mint))}
@keyframes pl{50%{filter:brightness(1.65)}}
#meltFill{background:linear-gradient(90deg,var(--ice),var(--mint))}
#micFill{background:linear-gradient(90deg,var(--info),var(--ice) 60%,var(--mint))}
#trillFill{background:linear-gradient(90deg,var(--magic),var(--gold) 72%,var(--mint))}
.bar u{position:absolute;top:-2px;bottom:-2px;width:2px;background:var(--warm);opacity:.85}
.tools{display:flex;gap:7px}
.tb{width:42px;height:42px;border-radius:13px;background:var(--overlay);border:1px solid var(--line);
display:grid;place-items:center;font-size:18px;box-shadow:var(--sh);transition:.15s}
.tb:hover{border-color:var(--ice);background:#16294f;transform:translateY(-2px)}
.tb.on{border-color:var(--mint);box-shadow:0 0 15px rgba(104,255,196,.34)}
.tb.off{opacity:.5}
.tb.w{width:auto;padding:0 14px;gap:7px;font-size:12.5px}
.queue{position:fixed;left:14px;top:108px;z-index:18;display:flex;flex-direction:column;gap:7px;
padding:9px;border-radius:17px;background:linear-gradient(180deg,rgba(12,24,48,.94),rgba(4,7,15,.94));
border:1px solid var(--line);box-shadow:var(--sh);max-height:40vh;overflow:auto}
.queue h4{font-size:8.5px;letter-spacing:1.2px;text-transform:uppercase;color:var(--cool);text-align:center}
.chip{width:48px;height:48px;border-radius:13px;background:#091530;border:1px solid var(--line);
display:grid;place-items:center;position:relative;flex:0 0 auto;transition:.2s}
.chip img{width:42px;height:42px}
.chip.frozen img{filter:grayscale(.55) brightness(.86) drop-shadow(0 0 6px rgba(63,224,255,.6))}
.chip.active{border-color:var(--ice);box-shadow:0 0 17px rgba(63,224,255,.55);transform:scale(1.08)}
.chip.free{border-color:var(--ok);background:linear-gradient(135deg,rgba(75,242,161,.2),rgba(104,255,196,.06))}
.chip.free::after{content:"\2605";position:absolute;right:-4px;top:-6px;font-size:13px;color:var(--gold);
text-shadow:0 0 8px rgba(255,210,63,.9)}
.bottom{position:fixed;left:50%;transform:translateX(-50%);bottom:12px;z-index:22;
width:min(980px,calc(100% - 24px));display:flex;flex-direction:column;gap:8px;align-items:center}
.hint{font-size:11.5px;color:var(--cool);background:rgba(4,7,15,.86);padding:6px 15px;border-radius:999px;
border:1px solid var(--line);text-align:center;line-height:1.35;max-width:100%}
.dock{width:100%;display:flex;gap:13px;padding:11px 13px;border-radius:21px;
background:linear-gradient(135deg,rgba(19,42,85,.97),rgba(8,18,38,.97));
border:1px solid var(--line);box-shadow:var(--sh);transition:.25s}
.dock.hungry{border-color:var(--fire);animation:hg 1.1s infinite}
@keyframes hg{0%,100%{box-shadow:0 0 20px rgba(255,138,31,.32),var(--sh)}50%{box-shadow:0 0 44px rgba(255,138,31,.68),var(--sh)}}
.dock.rec{border-color:var(--magic);box-shadow:0 0 28px rgba(255,69,200,.4),var(--sh)}
.wc{flex:1;min-width:0;padding:9px 16px;border-radius:15px;color:#2a1405;position:relative;overflow:hidden;
background:linear-gradient(150deg,var(--warm),#ffe4bd)}
.wc::before{content:"";position:absolute;inset:0;pointer-events:none;
background:radial-gradient(120% 90% at 0 0,rgba(255,138,31,.26),transparent 62%)}
.poolrow{display:flex;align-items:center;gap:7px;margin-bottom:6px;position:relative;flex-wrap:wrap}
.poolrow span{font-size:8.5px;letter-spacing:1.1px;text-transform:uppercase;color:#9a5a1e}
.poolrow select{padding:4px 8px;border-radius:9px;font-size:11px;font-weight:900;max-width:190px;
background:#2a1405;color:#ffe4bd;border:1px solid rgba(42,20,5,.4)}
.poolrow select:focus{outline:0;border-color:var(--ember)}
.poolrow b{font-size:10px;color:#8a5320;letter-spacing:.4px}
.poolrow i{width:9px;height:9px;border-radius:50%;background:#8a5320;flex:0 0 auto}
.wc .pos{font-size:8.5px;letter-spacing:1.2px;text-transform:uppercase;color:#9a5a1e;position:relative}
.wc .w{font-size:clamp(23px,4.8vw,40px);line-height:1.06;font-weight:900;letter-spacing:1px;
white-space:nowrap;overflow:hidden;text-overflow:ellipsis;position:relative}
.wc .w em{font-style:normal;color:var(--ember);text-shadow:0 2px 0 rgba(255,210,63,.55)}
.wc .syl{font-size:11.5px;color:#8a5320;letter-spacing:2px;margin-top:2px;min-height:14px;position:relative}
.side{display:flex;flex-direction:column;gap:6px;width:296px;flex:0 0 auto}
.listen{display:flex;align-items:center;gap:8px;padding:6px 9px;border-radius:12px;
background:#07112a;border:1px solid var(--line);transition:.2s}
.listen canvas{width:58px;height:30px;flex:0 0 auto;border-radius:6px;background:#040b1a}
.listen .tx{flex:1;min-width:0}
.listen .st{display:flex;align-items:center;gap:6px;font-size:8.5px;letter-spacing:.7px;
text-transform:uppercase;color:var(--cool)}
.listen .hd{font-size:13.5px;font-weight:900;color:var(--mint);margin-top:1px;
white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.listen.ok{border-color:var(--ok)}.listen.ok .hd{color:var(--ok)}
.listen.bad{border-color:rgba(255,176,32,.55)}.listen.bad .hd{color:var(--warn)}
.listen.rec{border-color:var(--magic)}.listen.rec .hd{color:var(--magic)}
.vt{font-size:8px;padding:2px 6px;border-radius:999px;border:1px solid var(--line);color:var(--cool)}
.vt.ok{background:var(--ok);color:#04121f;border-color:transparent}
.vt.bad{background:var(--warn);color:#2a0d02;border-color:transparent}
.vt.rec{background:var(--magic);color:#fff;border-color:transparent}
.dot{width:8px;height:8px;border-radius:50%;background:var(--cool);flex:0 0 auto}
.dot.live{background:var(--mint);box-shadow:0 0 8px var(--mint);animation:bl 1.1s infinite}
.dot.rec{background:var(--magic);box-shadow:0 0 8px var(--magic);animation:bl .45s infinite}
@keyframes bl{50%{opacity:.35}}
.row2{display:flex;gap:6px}
.bb{flex:1;padding:10px 8px;border-radius:13px;font-size:12.5px;letter-spacing:.3px;transition:.15s;
background:linear-gradient(135deg,var(--fire),var(--ember));color:#2a0d02;box-shadow:0 8px 20px rgba(255,90,30,.32)}
.bb:hover{filter:brightness(1.12);transform:translateY(-2px)}
.bb.gh{background:#0e1e40;color:var(--warm);border:1px solid var(--line);box-shadow:none;font-size:11.5px;padding:9px 8px}
.bb.gh:hover{border-color:var(--ice)}
#sayBtn{background:linear-gradient(135deg,var(--magic),#8f2fe0);color:#fff;box-shadow:0 8px 20px rgba(255,69,200,.32)}
#sayBtn.rec{filter:brightness(1.3)}
#sayBtn.need{animation:nd .9s infinite}
@keyframes nd{50%{box-shadow:0 0 28px rgba(255,69,200,.85)}}
#roarBtn{background:linear-gradient(135deg,var(--gold),var(--fire) 58%,var(--ember));font-size:14.5px}
#roarBtn.held{filter:brightness(1.42);transform:scale(.97)}
#roarBtn.paused{filter:grayscale(.55) brightness(.8)}
.hide{display:none!important}
.veil{position:fixed;inset:0;z-index:40;display:none;place-items:center;padding:16px;
background:radial-gradient(90% 80% at 50% 18%,rgba(14,34,71,.88),rgba(3,6,14,.96));backdrop-filter:blur(7px)}
.veil.show{display:grid}
.pnl{width:min(720px,100%);max-height:92vh;overflow:auto;padding:22px;border-radius:24px;
background:linear-gradient(160deg,rgba(19,42,85,.98),rgba(7,14,32,.98));border:1px solid var(--line);
box-shadow:0 30px 80px rgba(0,0,0,.72)}
.pnl h1{font-size:clamp(23px,4.4vw,32px);line-height:1.1;margin-bottom:6px;
background:linear-gradient(92deg,var(--gold),var(--fire) 42%,var(--magic));
-webkit-background-clip:text;background-clip:text;color:transparent}
.pnl h2{font-size:18px;color:var(--pale);margin-bottom:10px}
.pnl h3{font-size:10px;letter-spacing:1.1px;text-transform:uppercase;color:var(--cool);margin:14px 0 7px}
.pnl p{font-size:13.5px;line-height:1.55;color:var(--cool);margin-bottom:12px}
.pnl p b{color:var(--warm)}
.steps{display:grid;gap:9px;margin-bottom:16px}
.step{display:flex;gap:11px;padding:10px 12px;border-radius:14px;background:#0a1631;border:1px solid var(--line)}
.step i{flex:0 0 auto;width:28px;height:28px;border-radius:9px;display:grid;place-items:center;
font-style:normal;font-size:14px;background:linear-gradient(135deg,var(--fire),var(--magic));color:#2a0d02}
.step div{font-size:12.5px;line-height:1.45;color:var(--cool)}
.step div b{display:block;font-size:13.5px;color:var(--warm);margin-bottom:1px}
.rw{display:flex;gap:9px;flex-wrap:wrap}
.rw .bb{min-width:140px}
.tabs{display:flex;gap:4px;padding:4px;margin-bottom:12px;border-radius:13px;background:#07112a;border:1px solid var(--line);flex-wrap:wrap}
.tabs button{flex:1;min-width:70px;padding:8px;border-radius:9px;background:transparent;color:var(--cool);font-size:11.5px}
.tabs button.on{background:linear-gradient(135deg,var(--ice),var(--info));color:#04121f}
.tab{display:none}.tab.on{display:block}
.add{display:flex;gap:7px;margin-bottom:10px;flex-wrap:wrap}
.add input{flex:1;min-width:130px;padding:11px 13px;border-radius:12px;background:#07112a;
border:1px solid var(--line);color:var(--warm);font-family:inherit;font-weight:800;font-size:14px}
.add input:focus{outline:0;border-color:var(--ice);box-shadow:0 0 0 3px rgba(63,224,255,.15)}
.add input.sm{flex:0 0 auto;width:88px;min-width:88px;text-align:center}
select{padding:10px;border-radius:11px;background:#07112a;border:1px solid var(--line);
color:var(--warm);font-family:inherit;font-weight:800;font-size:11.5px}
select:focus{outline:0;border-color:var(--ice)}
.flt{display:flex;gap:5px;margin-bottom:9px;flex-wrap:wrap;align-items:center}
.flt button{padding:6px 11px;border-radius:999px;background:#0a1631;border:1px solid var(--line);color:var(--cool);font-size:10.5px}
.flt button.on{border-color:var(--gold);color:var(--gold);background:rgba(255,210,63,.1)}
.flt button .n{opacity:.65;margin-left:5px;font-size:9.5px}
.flt .plus{width:30px;height:28px;padding:0;border-radius:999px;font-size:15px;line-height:1;
background:linear-gradient(135deg,var(--magic),#8f2fe0);color:#fff;border-color:transparent}
.flt .plus:hover{filter:brightness(1.15)}
.catadd{display:flex;gap:7px;margin-bottom:10px;flex-wrap:wrap;padding:10px;border-radius:13px;
background:#0a1631;border:1px dashed rgba(255,69,200,.45)}
.catadd input{flex:1;min-width:120px;padding:9px 11px;border-radius:10px;background:#07112a;
border:1px solid var(--line);color:var(--warm);font-family:inherit;font-weight:800;font-size:13px}
.catadd input:focus{outline:0;border-color:var(--magic)}
.catadd input.sm{flex:0 0 auto;width:76px;min-width:76px;text-align:center}
.lst{max-height:26vh;overflow:auto;display:grid;gap:5px;padding-right:5px}
.lst.tall{max-height:30vh}
.wr{display:flex;align-items:center;gap:8px;padding:8px 11px;border-radius:12px;background:#0a1631;border:1px solid var(--line)}
.wr .ww{flex:1;font-size:15px;font-weight:900;letter-spacing:.4px;min-width:0}
.wr .ww em{font-style:normal;color:var(--fire)}
.wr select{padding:5px 7px;font-size:10px;border-radius:8px;max-width:130px}
.tg{font-size:8.5px;letter-spacing:.8px;text-transform:uppercase;color:var(--cool);
padding:3px 7px;border-radius:999px;border:1px solid var(--line);flex:0 0 auto}
.tg.have{color:var(--ok);border-color:rgba(75,242,161,.45)}
.wr .cn{font-size:10.5px;color:var(--mint);min-width:26px;text-align:right;font-variant-numeric:tabular-nums}
.ib{width:30px;height:28px;border-radius:8px;background:#0e1e40;border:1px solid var(--line);color:var(--ice);font-size:12px;flex:0 0 auto}
.ib:hover{background:#16294f;border-color:var(--ice)}
.ib.dl{color:var(--bad);background:#190f2c;border-color:rgba(255,90,90,.3)}
.cd{width:11px;height:11px;border-radius:50%;flex:0 0 auto;box-shadow:0 0 8px currentColor}
.cr input{flex:1;min-width:0;padding:6px 9px;border-radius:9px;background:#07112a;border:1px solid var(--line);
color:var(--warm);font-family:inherit;font-weight:800;font-size:13px}
.cr input:focus{outline:0;border-color:var(--ice)}
.cr input.ch{flex:0 0 auto;width:52px;text-align:center}
.calib{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;margin-bottom:10px}
.cal{padding:9px 6px;border-radius:12px;background:#07112a;border:1px solid var(--line);text-align:center}
.cal b{display:block;font-size:18px;color:var(--ice);font-variant-numeric:tabular-nums}
.cal span{font-size:8.5px;letter-spacing:.7px;text-transform:uppercase;color:var(--cool)}
.cal.hit{border-color:var(--fire);box-shadow:0 0 14px rgba(255,138,31,.3)}
.cal.hit b{color:var(--gold)}
.sr{display:flex;align-items:center;gap:11px;padding:11px;border-radius:13px;background:#0a1631;border:1px solid var(--line);margin-bottom:8px}
.sr label{flex:1;font-size:12.5px;color:var(--warm)}
.sr label span{display:block;font-size:10.5px;color:var(--cool);margin-top:2px}
.sr output{font-size:12.5px;color:var(--gold);min-width:54px;text-align:right;font-variant-numeric:tabular-nums}
input[type=range]{-webkit-appearance:none;appearance:none;width:140px;height:6px;border-radius:6px;
background:linear-gradient(90deg,var(--ice),var(--magic));outline:0}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:19px;height:19px;border-radius:50%;
background:var(--warm);border:3px solid var(--fire);cursor:pointer;box-shadow:0 0 9px rgba(255,138,31,.7)}
input[type=range]::-moz-range-thumb{width:15px;height:15px;border-radius:50%;background:var(--warm);border:3px solid var(--fire);cursor:pointer}
.sw{width:48px;height:26px;border-radius:999px;background:#182444;border:1px solid var(--line);position:relative;cursor:pointer;flex:0 0 auto;transition:.2s}
.sw::after{content:"";position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:var(--cool);transition:.2s}
.sw.on{background:linear-gradient(90deg,var(--mint),var(--ice));border-color:transparent}
.sw.on::after{left:25px;background:#04121f}
textarea{width:100%;min-height:100px;padding:11px;border-radius:12px;background:#07112a;border:1px solid var(--line);
color:var(--cool);font-family:Consolas,monospace;font-size:11.5px;resize:vertical}
textarea:focus{outline:0;border-color:var(--ice)}
.empty{padding:16px;text-align:center;color:var(--cool);font-size:12.5px;line-height:1.5}
.stars{display:flex;gap:7px;justify-content:center;margin:6px 0 14px;flex-wrap:wrap}
.star{width:56px;height:56px;border-radius:15px;display:grid;place-items:center;
border:1px solid rgba(75,242,161,.45);background:linear-gradient(135deg,rgba(75,242,161,.2),rgba(104,255,196,.05));
animation:pp .5s backwards}
.star img{width:48px;height:48px}
@keyframes pp{from{transform:scale(0) rotate(-25deg);opacity:0}}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:16px}
.stat{padding:11px;border-radius:14px;background:#0a1631;border:1px solid var(--line);text-align:center}
.stat b{display:block;font-size:22px;color:var(--gold);font-variant-numeric:tabular-nums}
.stat span{font-size:9px;letter-spacing:.9px;text-transform:uppercase;color:var(--cool)}
.toast{position:fixed;left:50%;top:104px;transform:translate(-50%,-24px);z-index:36;padding:13px 24px;
border-radius:17px;background:linear-gradient(135deg,var(--mint),var(--ice));color:#04121f;
font-size:17px;font-weight:900;opacity:0;pointer-events:none;text-align:center;max-width:min(92vw,560px);
transition:.34s cubic-bezier(.2,1.4,.4,1);box-shadow:0 16px 38px rgba(63,224,255,.4)}
.toast.show{opacity:1;transform:translate(-50%,0)}
.toast.fire{background:linear-gradient(135deg,var(--gold),var(--fire));color:#2a0d02}
.toast.bad{background:linear-gradient(135deg,var(--warn),var(--ember));color:#2a0d02}
.toast.full{background:linear-gradient(135deg,var(--gold),var(--mint) 60%,var(--ice));font-size:20px}
.saved{position:fixed;right:14px;bottom:14px;z-index:60;padding:8px 15px;border-radius:999px;
background:linear-gradient(135deg,var(--mint),var(--ice));color:#04121f;font-size:11.5px;font-weight:900;
opacity:0;transform:translateY(9px);transition:.24s;pointer-events:none}
.saved.show{opacity:1;transform:none}
.queue::-webkit-scrollbar,.pnl::-webkit-scrollbar,.lst::-webkit-scrollbar,textarea::-webkit-scrollbar{width:9px;height:9px}
.queue::-webkit-scrollbar-track,.pnl::-webkit-scrollbar-track,.lst::-webkit-scrollbar-track,textarea::-webkit-scrollbar-track{background:#050d1e;border-radius:9px}
.queue::-webkit-scrollbar-thumb,.pnl::-webkit-scrollbar-thumb,.lst::-webkit-scrollbar-thumb,textarea::-webkit-scrollbar-thumb{
border-radius:9px;border:2px solid #050d1e;background:linear-gradient(180deg,var(--ice),var(--magic))}
.queue::-webkit-scrollbar-thumb:hover,.pnl::-webkit-scrollbar-thumb:hover,.lst::-webkit-scrollbar-thumb:hover{background:linear-gradient(180deg,var(--gold),var(--fire))}
.queue,.pnl,.lst,textarea{scrollbar-width:thin;scrollbar-color:var(--ice) #050d1e}
@media (max-width:900px){
.queue{top:auto;bottom:calc(var(--dockH) + 20px);left:12px;flex-direction:row;max-height:none;
max-width:calc(100% - 24px);padding:7px}
.queue h4{display:none}.chip{width:40px;height:40px}.chip img{width:34px;height:34px}
.dock{flex-direction:column;gap:9px}.side{width:100%}.brand i{display:none}}
@media (max-width:560px){
.gauges{order:3;width:100%}.g{min-width:96px}.stats{grid-template-columns:1fr}
.tb.w span{display:none}.tb.w{width:42px;padding:0}.hint{font-size:10.5px}
.toast{top:auto;bottom:calc(var(--dockH) + 66px)}.poolrow select{max-width:140px}}
</style>
</head>
<body>
<canvas id="stage"></canvas>

<div class="hud">
  <div class="brand">
    <svg viewBox="0 0 32 32" aria-hidden="true">
      <defs><linearGradient id="bg1" x1="0" y1="0" x2="32" y2="32">
        <stop offset="0" stop-color="#ffd23f"/><stop offset=".5" stop-color="#ff8a1f"/><stop offset="1" stop-color="#ff45c8"/>
      </linearGradient></defs>
      <path d="M6 22c0-7 5-12 11-12 3 0 5 1 7 3l4-3-1 5 3 2-4 1c0 6-5 10-11 10-5 0-9-3-9-6z" fill="url(#bg1)"/>
      <circle cx="20" cy="15" r="3.4" fill="#fff4e6"/><circle cx="20.7" cy="15.4" r="1.7" fill="#160d1f"/>
      <circle cx="21.7" cy="14.2" r=".7" fill="#fff"/>
      <path d="M4 24c2 3 6 4 9 3" stroke="#3fe0ff" stroke-width="2" fill="none" stroke-linecap="round"/>
    </svg>
    <div><b data-t="brand"></b><i data-t="tag"></i></div>
  </div>
  <div class="gauges">
    <div class="g" id="gFuel"><div class="lab"><span data-t="fuel"></span><b id="fuelNum">100%</b></div>
      <div class="bar"><i id="fuelFill" style="width:100%"></i></div></div>
    <div class="g" id="gMelt"><div class="lab"><span data-t="melt"></span><b id="meltNum">0%</b></div>
      <div class="bar"><i id="meltFill"></i></div></div>
    <div class="g"><div class="lab"><span data-t="vol"></span><b id="micNum">0</b></div>
      <div class="bar"><i id="micFill"></i></div></div>
    <div class="g" id="gTrill"><div class="lab"><span data-t="det"></span><b id="trillNum"></b></div>
      <div class="bar"><i id="trillFill"></i><u id="trillGate" style="left:30%"></u></div></div>
  </div>
  <div class="tools">
    <button class="tb on" id="soundBtn">&#128266;</button>
    <button class="tb off" id="micBtn">&#127908;</button>
    <button class="tb" id="restartBtn">&#8635;</button>
    <button class="tb w" id="cabBtn">&#128203; <span data-t="cab"></span></button>
  </div>
</div>

<div class="queue" id="queue"><h4 data-t="save"></h4></div>

<div class="bottom" id="bottom">
  <div class="hint" id="hint"></div>
  <div class="dock" id="dock">
    <div class="wc">
      <div class="poolrow">
        <i id="poolDot"></i><span data-t="pool"></span>
        <select id="poolSel"></select><b id="poolCnt"></b>
      </div>
      <div class="pos" id="wPos"></div>
      <div class="w" id="wWord"></div>
      <div class="syl" id="wSyl"></div>
    </div>
    <div class="side">
      <div class="listen" id="listen">
        <span class="dot" id="dot"></span>
        <canvas id="wave" width="116" height="60"></canvas>
        <div class="tx">
          <div class="st"><span id="lState"></span><span class="vt" id="lTag"></span></div>
          <div class="hd" id="lHeard">&mdash;</div>
        </div>
      </div>
      <div class="row2">
        <button class="bb" id="sayBtn"></button>
        <button class="bb gh hide" id="okBtn"></button>
      </div>
      <button class="bb" id="roarBtn"></button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>
<div class="saved" id="saved"></div>

<div class="veil show" id="startVeil">
  <div class="pnl">
    <h1 data-t="sTitle"></h1>
    <p data-t="sLead"></p>
    <div class="steps">
      <div class="step"><i>1</i><div><b data-t="s1t"></b><span data-t="s1d"></span></div></div>
      <div class="step"><i>2</i><div><b data-t="s2t"></b><span data-t="s2d"></span></div></div>
      <div class="step"><i>3</i><div><b data-t="s3t"></b><span data-t="s3d"></span></div></div>
      <div class="step"><i>4</i><div><b data-t="s4t"></b><span data-t="s4d"></span></div></div>
    </div>
    <div class="rw">
      <button class="bb" id="startMic"></button>
      <button class="bb gh" id="startNo"></button>
      <button class="bb gh" id="startCab"></button>
    </div>
  </div>
</div>

<div class="veil" id="winVeil">
  <div class="pnl" style="text-align:center">
    <h1 data-t="wTitle"></h1>
    <p data-t="wLead"></p>
    <div class="stars" id="winStars"></div>
    <div class="stats">
      <div class="stat"><b id="stW">0</b><span data-t="stWords"></span></div>
      <div class="stat"><b id="stT">0:00</b><span data-t="stTime"></span></div>
      <div class="stat"><b id="stF">0</b><span data-t="stFull"></span></div>
    </div>
    <div class="rw"><button class="bb" id="againBtn"></button><button class="bb gh" id="winCab"></button></div>
  </div>
</div>

<div class="veil" id="cabVeil">
  <div class="pnl">
    <h2 data-t="cabTitle"></h2>
    <div class="tabs" id="tabs">
      <button class="on" data-tab="words" data-t="tWords"></button>
      <button data-tab="voice" data-t="tVoice"></button>
      <button data-tab="sound" data-t="tSound"></button>
      <button data-tab="game" data-t="tGame"></button>
      <button data-tab="data" data-t="tData"></button>
    </div>

    <div class="tab on" id="tab-words">
      <div class="add">
        <input type="text" id="newWord" maxlength="24" autocomplete="off">
        <select id="newPos">
          <option value="auto" data-t="pAuto"></option>
          <option value="start" data-t="pStart"></option>
          <option value="mid" data-t="pMid"></option>
          <option value="end" data-t="pEnd"></option>
          <option value="other" data-t="pOther"></option>
        </select>
        <select id="newCat"></select>
        <button class="bb" id="addBtn" style="flex:0 0 auto;min-width:112px"></button>
      </div>
      <div class="flt" id="flt"></div>
      <div class="catadd hide" id="catAdd">
        <input type="text" id="catName" maxlength="28" autocomplete="off">
        <input type="text" id="catChar" class="sm" maxlength="2" autocomplete="off">
        <button class="bb" id="catCreate" style="flex:0 0 auto;min-width:104px"></button>
        <button class="bb gh" id="catCancel" style="flex:0 0 auto;min-width:88px"></button>
      </div>
      <h3 data-t="catsTitle"></h3>
      <div class="lst" id="catList" style="max-height:20vh"></div>
      <h3 data-t="wordsTitle"></h3>
      <div class="lst tall" id="wList"></div>
      <div class="rw" style="margin-top:11px"><button class="bb gh" id="resetWords"></button><button class="bb gh" data-close></button></div>
    </div>

    <div class="tab" id="tab-voice">
      <div class="calib">
        <div class="cal" id="calF"><b id="calFreq">0</b><span data-t="calHz"></span></div>
        <div class="cal" id="calD"><b id="calDepth">0%</b><span data-t="calDepth"></span></div>
        <div class="cal" id="calS"><b id="calScore">0%</b><span data-t="calScore"></span></div>
      </div>
      <div class="sr"><label data-t="trillMode"><span data-t="trillModeD"></span></label>
        <select id="selTrill"><option value="soft" data-t="soft"></option><option value="normal" data-t="normal"></option><option value="hard" data-t="hard"></option></select></div>
      <div class="sr"><label data-t="sens"><span data-t="sensD"></span></label><input type="range" id="rSens" min="10" max="95" step="5"><output id="oSens"></output></div>
      <div class="sr"><label data-t="hold"><span data-t="holdD"></span></label><input type="range" id="rHold" min="60" max="500" step="20"><output id="oHold"></output></div>
      <div class="sr"><label data-t="strict"><span data-t="strictD"></span></label>
        <select id="selStrict"><option value="soft" data-t="soft"></option><option value="normal" data-t="normal"></option><option value="hard" data-t="hard"></option></select></div>
      <div class="sr"><label data-t="needR"><span data-t="needRD"></span></label><div class="sw" id="swNeedR" tabindex="0"></div></div>
      <div class="sr"><label data-t="manual"><span data-t="manualD"></span></label><div class="sw" id="swManual" tabindex="0"></div></div>
      <div class="sr"><label data-t="assist"><span data-t="assistD"></span></label><div class="sw on" id="swAssist" tabindex="0"></div></div>
      <h3 data-t="heardLog"></h3>
      <div class="lst" id="hLog"></div>
      <div class="rw" style="margin-top:11px"><button class="bb gh" id="micTest"></button><button class="bb gh" data-close></button></div>
    </div>

    <div class="tab" id="tab-sound">
      <div class="sr"><label data-t="volume"><span data-t="volumeD"></span></label><input type="range" id="rVol" min="0" max="100" step="5"><output id="oVol"></output></div>
      <h3 data-t="roles"></h3>
      <div class="lst tall" id="sList"></div>
      <div class="rw" style="margin-top:11px"><button class="bb gh" id="reloadSnd"></button><button class="bb gh" data-close></button></div>
    </div>

    <div class="tab" id="tab-game">
      <div class="sr"><label data-t="iceS"><span data-t="iceSD"></span></label><input type="range" id="rIce" min="60" max="220" step="10"><output id="oIce"></output></div>
      <div class="sr"><label data-t="drain"><span data-t="drainD"></span></label><input type="range" id="rDrain" min="8" max="40" step="2"><output id="oDrain"></output></div>
      <div class="sr"><label data-t="power"><span data-t="powerD"></span></label><input type="range" id="rPower" min="8" max="36" step="2"><output id="oPower"></output></div>
      <div class="sr"><label data-t="refuel"><span data-t="refuelD"></span></label><input type="range" id="rRefuel" min="20" max="100" step="5"><output id="oRefuel"></output></div>
      <div class="sr"><label data-t="run"><span data-t="runD"></span></label><input type="range" id="rRun" min="200" max="900" step="20"><output id="oRun"></output></div>
      <div class="sr"><label data-t="dScale"><span data-t="dScaleD"></span></label><input type="range" id="rD" min="85" max="170" step="5"><output id="oD"></output></div>
      <div class="sr"><label data-t="iScale"><span data-t="iScaleD"></span></label><input type="range" id="rI" min="85" max="180" step="5"><output id="oI"></output></div>
      <div class="sr"><label data-t="syl"><span data-t="sylD"></span></label><div class="sw on" id="swSyl" tabindex="0"></div></div>
      <div class="rw" style="margin-top:11px"><button class="bb gh" id="resetSet"></button><button class="bb gh" data-close></button></div>
    </div>

    <div class="tab" id="tab-data">
      <p data-t="dataLead"></p>
      <textarea id="dataBox" spellcheck="false"></textarea>
      <div class="rw" style="margin-top:11px"><button class="bb" id="loadData"></button><button class="bb gh" id="copyData"></button><button class="bb gh" data-close></button></div>
    </div>
  </div>
</div>

<script>
"use strict";
var L={
brand:"\u0414\u0420\u0410\u041a\u041e\u041d\u0427\u0418\u041a \u0420\u0420\u0420",
tag:"\u0440\u0430\u0441\u0442\u043e\u043f\u0438 \u043b\u0451\u0434 \u0433\u043e\u043b\u043e\u0441\u043e\u043c",
fuel:"\u0422\u043e\u043f\u043b\u0438\u0432\u043e",melt:"\u0420\u0430\u0441\u0442\u0430\u044f\u043b\u043e",
vol:"\u0413\u0440\u043e\u043c\u043a\u043e\u0441\u0442\u044c",det:"\u0414\u0435\u0442\u0435\u043a\u0442\u043e\u0440 \u0420",
cab:"\u041b\u043e\u0433\u043e\u043f\u0435\u0434",save:"\u0421\u043f\u0430\u0441\u0442\u0438",
pool:"\u041f\u0443\u043b \u0441\u043b\u043e\u0432",poolAll:"\u0412\u0441\u0435 \u0441\u043b\u043e\u0432\u0430",
catsTitle:"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438",wordsTitle:"\u0421\u043b\u043e\u0432\u0430",
catNamePh:"\u043d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438",
catCharPh:"\u0431\u0443\u043a\u0432\u0430",catCreate:"\u0421\u043e\u0437\u0434\u0430\u0442\u044c",catCancel:"\u041e\u0442\u043c\u0435\u043d\u0430",
catAdded:"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f \u0441\u043e\u0437\u0434\u0430\u043d\u0430",
catDeleted:"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f \u0443\u0434\u0430\u043b\u0435\u043d\u0430",
catDup:"\u0422\u0430\u043a\u0430\u044f \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f \u0443\u0436\u0435 \u0435\u0441\u0442\u044c",
catEmpty:"\u0412 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438 \u043d\u0435\u0442 \u0441\u043b\u043e\u0432 \u2014 \u0431\u0435\u0440\u0451\u043c \u0432\u0435\u0441\u044c \u043d\u0430\u0431\u043e\u0440",
noCat:"\u0431\u0435\u0437 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438",catWords:"\u0441\u043b\u043e\u0432",
silence:"\u0442\u0438\u0448\u0438\u043d\u0430",off:"\u0432\u044b\u043a\u043b",steady:"\u0440\u043e\u0432\u043d\u044b\u0439 \u0437\u0432\u0443\u043a",
vowel:"\u043d\u0435 \u0420",paused:"\u043f\u0430\u0443\u0437\u0430",
roar:"\ud83d\udd25 \u0420\u042b\u0427\u0410\u0422\u042c (\u041b\u041a\u041c)",
say:"\ud83c\udfa4 \u0421\u043a\u0430\u0437\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e",
saying:"\ud83c\udf99 \u0421\u043b\u0443\u0448\u0430\u044e\u2026",
manual:"\u2714 \u0412\u0440\u0443\u0447\u043d\u0443\u044e",
sTitle:"\u0420\u0430\u0441\u0442\u043e\u043f\u0438 \u043b\u0451\u0434 \u0440\u044b\u0447\u0430\u043d\u0438\u0435\u043c!",
sLead:"\u041b\u0435\u0434\u044f\u043d\u0430\u044f \u0431\u0443\u0440\u044f \u0437\u0430\u043c\u043e\u0440\u043e\u0437\u0438\u043b\u0430 \u0448\u0435\u0441\u0442\u0435\u0440\u044b\u0445 \u043c\u0430\u043b\u044b\u0448\u0435\u0439. \u0414\u0440\u0430\u043a\u043e\u043d\u0447\u0438\u043a \u0420\u0440\u0440 \u0434\u044b\u0448\u0438\u0442 \u043e\u0433\u043d\u0451\u043c \u0442\u043e\u043b\u044c\u043a\u043e \u043e\u0442 \u043d\u0430\u0441\u0442\u043e\u044f\u0449\u0435\u0433\u043e \u00ab\u0420\u0440\u0440\u0440\u0440\u00bb.",
s1t:"\u041e\u0433\u043e\u043d\u044c: \u0437\u0430\u0436\u043c\u0438 \u041b\u041a\u041c \u0438\u043b\u0438 \u0440\u044b\u0447\u0438",
s1d:"\u0414\u0435\u0440\u0436\u0438 \u043b\u0435\u0432\u0443\u044e \u043a\u043d\u043e\u043f\u043a\u0443 \u043c\u044b\u0448\u0438 \u2014 \u0438\u043b\u0438 \u0440\u044b\u0447\u0438 \u00ab\u0420\u0440\u0440\u0440\u0440\u00bb. \u0413\u043b\u0430\u0441\u043d\u044b\u0435 \u0438 \u043a\u0440\u0438\u043a \u043e\u0433\u043e\u043d\u044c \u043d\u0435 \u0437\u0430\u0436\u0433\u0443\u0442.",
s2t:"\u0421\u043b\u0435\u0434\u0438 \u0437\u0430 \u0442\u043e\u043f\u043b\u0438\u0432\u043e\u043c",
s2d:"\u041a\u043e\u0433\u0434\u0430 \u0431\u0430\u043a \u043e\u043f\u0443\u0441\u0442\u0435\u0435\u0442 \u2014 \u0438\u0433\u0440\u0430 \u0441\u0430\u043c\u0430 \u043d\u0430\u0447\u043d\u0451\u0442 \u0441\u043b\u0443\u0448\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e, \u0430 \u0440\u044b\u043a \u0432\u0441\u0442\u0430\u043d\u0435\u0442 \u043d\u0430 \u043f\u0430\u0443\u0437\u0443.",
s3t:"\u041f\u0440\u043e\u0431\u0435\u043b \u2014 \u0441\u043b\u0443\u0448\u0430\u0442\u044c \u0441\u043b\u043e\u0432\u043e",
s3d:"\u0417\u0430\u0436\u043c\u0438 \u043f\u0440\u043e\u0431\u0435\u043b \u0438\u043b\u0438 \u043d\u0430\u0436\u043c\u0438 \u043e\u0434\u0438\u043d \u0440\u0430\u0437. \u041f\u043e\u0441\u043b\u0435 \u0437\u0430\u0447\u0451\u0442\u0430 \u0440\u044b\u043a \u0441\u043d\u043e\u0432\u0430 \u0440\u0430\u0431\u043e\u0442\u0430\u0435\u0442.",
s4t:"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438 \u0434\u043b\u044f \u043a\u0430\u0436\u0434\u043e\u0433\u043e \u0440\u0435\u0431\u0451\u043d\u043a\u0430",
s4d:"\u041b\u043e\u0433\u043e\u043f\u0435\u0434 \u0441\u043e\u0437\u0434\u0430\u0451\u0442 \u0441\u0432\u043e\u0438 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0438 (\u0420, \u0421, \u0429\u2026) \u0438 \u0432\u044b\u0431\u0438\u0440\u0430\u0435\u0442, \u0438\u0437 \u043a\u0430\u043a\u043e\u0439 \u043f\u0430\u0434\u0430\u044e\u0442 \u0441\u043b\u043e\u0432\u0430.",
startMic:"\ud83c\udfa4 \u0421 \u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d\u043e\u043c",
startNo:"\u0411\u0435\u0437 \u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d\u0430",startCab:"\ud83d\udccb \u041a\u0430\u0431\u0438\u043d\u0435\u0442",
wTitle:"\u0412\u0441\u0435 \u0441\u043f\u0430\u0441\u0435\u043d\u044b!",
wLead:"\u041b\u044c\u0434\u0438\u043d\u043a\u0438 \u0440\u0430\u0441\u0442\u0430\u044f\u043b\u0438, \u0434\u0440\u0443\u0437\u044c\u044f \u0443\u0431\u0435\u0436\u0430\u043b\u0438 \u0434\u043e\u043c\u043e\u0439. \u0422\u044b \u043e\u0442\u043b\u0438\u0447\u043d\u043e \u0440\u044b\u0447\u0430\u043b \u0438 \u043a\u0440\u0430\u0441\u0438\u0432\u043e \u0433\u043e\u0432\u043e\u0440\u0438\u043b \u0441\u043b\u043e\u0432\u0430!",
stWords:"\u0441\u043b\u043e\u0432 \u0437\u0430\u0447\u0442\u0435\u043d\u043e",stTime:"\u0432\u0440\u0435\u043c\u044f",stFull:"\u043f\u043e\u043b\u043d\u044b\u0445 \u0431\u0430\u043a\u043e\u0432",
again:"\u0418\u0433\u0440\u0430\u0442\u044c \u0441\u043d\u043e\u0432\u0430",
cabTitle:"\u041a\u0430\u0431\u0438\u043d\u0435\u0442 \u043b\u043e\u0433\u043e\u043f\u0435\u0434\u0430",
tWords:"\u0421\u043b\u043e\u0432\u0430",tVoice:"\u0413\u043e\u043b\u043e\u0441",tSound:"\u0417\u0432\u0443\u043a",tGame:"\u0418\u0433\u0440\u0430",tData:"\u041e\u0431\u043c\u0435\u043d",
pAuto:"\u0430\u0432\u0442\u043e",pStart:"\u0420 \u0432 \u043d\u0430\u0447\u0430\u043b\u0435",pMid:"\u0420 \u0432 \u0441\u0435\u0440\u0435\u0434\u0438\u043d\u0435",
pEnd:"\u0420 \u0432 \u043a\u043e\u043d\u0446\u0435",pOther:"\u0431\u0435\u0437 \u0420",fAll:"\u0412\u0441\u0435",
add:"+ \u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c",newPh:"\u043d\u043e\u0432\u043e\u0435 \u0441\u043b\u043e\u0432\u043e",
resetWords:"\u0411\u0430\u0437\u043e\u0432\u044b\u0439 \u043d\u0430\u0431\u043e\u0440",close:"\u0417\u0430\u043a\u0440\u044b\u0442\u044c",
reloadSnd:"\u041f\u0435\u0440\u0435\u0447\u0438\u0442\u0430\u0442\u044c \u0437\u0432\u0443\u043a\u0438",
calHz:"\u0413\u0446 \u0434\u0440\u043e\u0436\u0430\u043d\u0438\u044f",calDepth:"\u0433\u043b\u0443\u0431\u0438\u043d\u0430",calScore:"\u043f\u043e\u0445\u043e\u0436\u0435 \u043d\u0430 \u0420",
trillMode:"\u0421\u0442\u0440\u043e\u0433\u043e\u0441\u0442\u044c \u0440\u044b\u0447\u0430\u043d\u0438\u044f",trillModeD:"\u043e\u0442\u0441\u0435\u043a\u0430\u0435\u0442 \u0433\u043b\u0430\u0441\u043d\u044b\u0435 \u0438 \u043a\u0440\u0438\u043a",
sens:"\u0427\u0443\u0432\u0441\u0442\u0432\u0438\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u0420",sensD:"\u043f\u0440\u0430\u0432\u0435\u0435 \u2014 \u043e\u0433\u043e\u043d\u044c \u0437\u0430\u0433\u043e\u0440\u0430\u0435\u0442\u0441\u044f \u043b\u0435\u0433\u0447\u0435",
hold:"\u0414\u043b\u0438\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u044c \u0440\u044b\u0447\u0430\u043d\u0438\u044f",holdD:"\u043c\u0441 \u0434\u043e \u0437\u0430\u0436\u0438\u0433\u0430\u043d\u0438\u044f \u043e\u0433\u043d\u044f",
strict:"\u0421\u0442\u0440\u043e\u0433\u043e\u0441\u0442\u044c \u043f\u0440\u043e\u0432\u0435\u0440\u043a\u0438",strictD:"\u0441\u043b\u043e\u0432\u043e \u0434\u043e\u043b\u0436\u043d\u043e \u043f\u0440\u043e\u0437\u0432\u0443\u0447\u0430\u0442\u044c \u0446\u0435\u043b\u0438\u043a\u043e\u043c",
soft:"\u041c\u044f\u0433\u043a\u043e",normal:"\u041e\u0431\u044b\u0447\u043d\u043e",hard:"\u0421\u0442\u0440\u043e\u0433\u043e",
needR:"\u0422\u0440\u0435\u0431\u043e\u0432\u0430\u0442\u044c \u0431\u0443\u043a\u0432\u0443 \u0420",needRD:"\u0434\u043b\u044f \u0434\u0440\u0443\u0433\u0438\u0445 \u0437\u0432\u0443\u043a\u043e\u0432 \u0432\u044b\u043a\u043b\u044e\u0447\u0438",
manualA:"\u041a\u043d\u043e\u043f\u043a\u0430 \u00ab\u0412\u0440\u0443\u0447\u043d\u0443\u044e\u00bb \u0432\u0441\u0435\u0433\u0434\u0430",manualD:"\u0434\u043b\u044f \u0432\u0437\u0440\u043e\u0441\u043b\u043e\u0433\u043e",
assist:"\u041a\u043d\u043e\u043f\u043a\u0430 \u00ab\u0420\u044b\u0447\u0430\u0442\u044c\u00bb",assistD:"\u043f\u043e\u043a\u0430\u0437\u044b\u0432\u0430\u0442\u044c \u043a\u043d\u043e\u043f\u043a\u0443 \u043e\u0433\u043d\u044f \u043f\u0440\u0438 \u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d\u0435",
heardLog:"\u0427\u0442\u043e \u0443\u0441\u043b\u044b\u0448\u0430\u043b\u0430 \u0438\u0433\u0440\u0430",micTest:"\u041f\u0440\u043e\u0432\u0435\u0440\u0438\u0442\u044c \u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d",
volume:"\u0413\u0440\u043e\u043c\u043a\u043e\u0441\u0442\u044c",volumeD:"\u043e\u0431\u0449\u0430\u044f \u0433\u0440\u043e\u043c\u043a\u043e\u0441\u0442\u044c \u0438\u0433\u0440\u044b",
roles:"\u0417\u0432\u0443\u043a\u0438 \u0438\u0437 \u043f\u0430\u043f\u043a\u0438 assets",
iceS:"\u041a\u0440\u0435\u043f\u043e\u0441\u0442\u044c \u043b\u044c\u0434\u0430",iceSD:"\u0441\u043a\u043e\u043b\u044c\u043a\u043e \u043e\u0433\u043d\u044f \u043d\u0430 \u043b\u044c\u0434\u0438\u043d\u043a\u0443",
drain:"\u0420\u0430\u0441\u0445\u043e\u0434 \u0442\u043e\u043f\u043b\u0438\u0432\u0430",drainD:"\u043a\u0430\u043a \u0431\u044b\u0441\u0442\u0440\u043e \u0434\u0440\u0430\u043a\u043e\u043d \u0432\u044b\u0434\u044b\u0445\u0430\u0435\u0442\u0441\u044f",
power:"\u0421\u0438\u043b\u0430 \u043e\u0433\u043d\u044f",powerD:"\u0441\u043a\u043e\u0440\u043e\u0441\u0442\u044c \u043f\u043b\u0430\u0432\u043b\u0435\u043d\u0438\u044f",
refuel:"\u0417\u0430\u043f\u0440\u0430\u0432\u043a\u0430 \u0437\u0430 \u0441\u043b\u043e\u0432\u043e",refuelD:"\u0441\u043a\u043e\u043b\u044c\u043a\u043e \u0442\u043e\u043f\u043b\u0438\u0432\u0430 \u0434\u0430\u0451\u0442 \u0441\u043b\u043e\u0432\u043e",
run:"\u0421\u043a\u043e\u0440\u043e\u0441\u0442\u044c \u043f\u043e\u0431\u0435\u0433\u0430",runD:"\u043a\u0430\u043a \u0431\u044b\u0441\u0442\u0440\u043e \u0441\u043f\u0430\u0441\u0451\u043d\u043d\u044b\u0439 \u0431\u0435\u0436\u0438\u0442 \u0434\u043e\u043c\u043e\u0439",
dScale:"\u0420\u0430\u0437\u043c\u0435\u0440 \u0434\u0440\u0430\u043a\u043e\u043d\u0430",dScaleD:"\u043c\u0430\u0441\u0448\u0442\u0430\u0431 \u043f\u0435\u0440\u0441\u043e\u043d\u0430\u0436\u0430",
iScale:"\u0420\u0430\u0437\u043c\u0435\u0440 \u043b\u044c\u0434\u0438\u043d\u044b",iScaleD:"\u043c\u0430\u0441\u0448\u0442\u0430\u0431 \u0433\u043b\u044b\u0431\u044b",
syl:"\u041f\u043e\u043a\u0430\u0437\u044b\u0432\u0430\u0442\u044c \u043f\u043e \u0441\u043b\u043e\u0433\u0430\u043c",sylD:"\u043f\u043e\u0434\u0441\u043a\u0430\u0437\u043a\u0430 \u0434\u043b\u044f \u0447\u0442\u0435\u043d\u0438\u044f",
resetSet:"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438",
dataLead:"\u0421\u043a\u043e\u043f\u0438\u0440\u0443\u0439 \u043d\u0430\u0431\u043e\u0440 \u0441\u043b\u043e\u0432 \u0438 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0439 \u0438\u043b\u0438 \u0432\u0441\u0442\u0430\u0432\u044c \u0441\u0432\u043e\u0439 \u0438 \u043d\u0430\u0436\u043c\u0438 \u00ab\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c\u00bb.",
load:"\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c",copy:"\u0421\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u0442\u044c",
saved:"\u0421\u043e\u0445\u0440\u0430\u043d\u0435\u043d\u043e \u2714",
listenIdle:"\u043c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u0432\u044b\u043a\u043b",listenWait:"\u0436\u0434\u0443 \u0441\u043b\u043e\u0432\u043e",
listenRec:"\u0441\u043b\u0443\u0448\u0430\u044e \u0441\u043b\u043e\u0432\u043e",listenAuto:"\u0430\u0432\u0442\u043e\u043f\u0440\u043e\u0441\u043b\u0443\u0448\u0438\u0432\u0430\u043d\u0438\u0435",
listenVosk:"Vosk \u0433\u043e\u0442\u043e\u0432",
noModel:"\u041c\u043e\u0434\u0435\u043b\u044c \u043d\u0435 \u043d\u0430\u0439\u0434\u0435\u043d\u0430 \u2014 \u0436\u043c\u0438 \u00ab\u0412\u0440\u0443\u0447\u043d\u0443\u044e\u00bb",
tagIdle:"\u2014",tagListen:"\u0441\u043b\u0443\u0448\u0430\u044e",tagRec:"\u0437\u0430\u043f\u0438\u0441\u044c",tagOk:"\u0437\u0430\u0447\u0451\u0442",
tagMiss:"\u043c\u0438\u043c\u043e",tagGrowl:"\u0440\u044b\u0447\u0430\u043d\u0438\u0435",
accepted:"\u0417\u0430\u0447\u0442\u0435\u043d\u043e: ",fullTank:"\u041f\u043e\u043b\u043d\u044b\u0439 \u0431\u0430\u043a! ",wellDone:" \u2014 \u043c\u043e\u043b\u043e\u0434\u0435\u0446!",
sayWhole:"\u0421\u043a\u0430\u0436\u0438 \u0446\u0435\u043b\u0438\u043a\u043e\u043c: ",noServer:"\u041d\u0435\u0442 \u0441\u0432\u044f\u0437\u0438 \u0441 \u0441\u0435\u0440\u0432\u0435\u0440\u043e\u043c. \u0417\u0430\u043f\u0443\u0441\u0442\u0438 Play.bat",
micDenied:"\u041c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u043d\u0435\u0434\u043e\u0441\u0442\u0443\u043f\u0435\u043d",micOn:"\u041c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u0432\u043a\u043b\u044e\u0447\u0451\u043d",
micOff:"\u041c\u0438\u043a\u0440\u043e\u0444\u043e\u043d \u0432\u044b\u043a\u043b\u044e\u0447\u0435\u043d",againToast:"\u0417\u0430\u043d\u043e\u0432\u043e!",
freed:" \u0441\u043f\u0430\u0441\u0451\u043d!",freedF:" \u0441\u043f\u0430\u0441\u0435\u043d\u0430!",
hintRoar:"\u0417\u0430\u0436\u043c\u0438 \u041b\u041a\u041c \u0438\u043b\u0438 \u0440\u044b\u0447\u0438 \u00ab\u0420\u0440\u0440\u0440\u0440\u00bb. \u041e\u0441\u0442\u0430\u043b\u043e\u0441\u044c: ",
hintWord:"\u0421\u043b\u0443\u0448\u0430\u044e \u0441\u043b\u043e\u0432\u043e: ",
hintFull:"\u0411\u0430\u043a \u043f\u043e\u043b\u043e\u043d! \u0416\u0433\u0438 \u043b\u0451\u0434. \u041e\u0441\u0442\u0430\u043b\u043e\u0441\u044c: ",
hintRun:"\u041b\u0451\u0434 \u0440\u0430\u0441\u0442\u0430\u044f\u043b \u2014 \u0434\u0440\u0443\u0433 \u0431\u0435\u0436\u0438\u0442 \u0434\u043e\u043c\u043e\u0439!",
hintWin:"\u0412\u0441\u0435 \u0434\u0440\u0443\u0437\u044c\u044f \u0441\u043f\u0430\u0441\u0435\u043d\u044b \u0438 \u0443\u0436\u0435 \u0434\u043e\u043c\u0430!",
hintSpace:" \u00b7 \u041f\u0440\u043e\u0431\u0435\u043b \u2014 \u0434\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0442\u043e\u043f\u043b\u0438\u0432\u0430",
roarPause:" \u00b7 \u0440\u044b\u043a \u043d\u0430 \u043f\u0430\u0443\u0437\u0435",
meltLabel:"\u0420\u0410\u0421\u0422\u0410\u042f\u041b\u041e ",
posStart:"\u0437\u0432\u0443\u043a \u0420 \u0432 \u043d\u0430\u0447\u0430\u043b\u0435",posMid:"\u0437\u0432\u0443\u043a \u0420 \u0432 \u0441\u0435\u0440\u0435\u0434\u0438\u043d\u0435",
posEnd:"\u0437\u0432\u0443\u043a \u0420 \u0432 \u043a\u043e\u043d\u0446\u0435",posOther:"\u0434\u0440\u0443\u0433\u043e\u0439 \u0437\u0432\u0443\u043a",
shortStart:"\u043d\u0430\u0447\u0430\u043b\u043e",shortMid:"\u0441\u0435\u0440\u0435\u0434\u0438\u043d\u0430",shortEnd:"\u043a\u043e\u043d\u0435\u0446",shortOther:"\u0431\u0435\u0437 \u0420",
noWords:"\u0412 \u044d\u0442\u043e\u0439 \u0433\u0440\u0443\u043f\u043f\u0435 \u043d\u0435\u0442 \u0441\u043b\u043e\u0432.",
noCats:"\u0421\u0432\u043e\u0438\u0445 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u0439 \u043f\u043e\u043a\u0430 \u043d\u0435\u0442. \u041d\u0430\u0436\u043c\u0438 + \u0441\u043f\u0440\u0430\u0432\u0430 \u043e\u0442 \u0444\u0438\u043b\u044c\u0442\u0440\u043e\u0432.",
noLog:"\u041f\u043e\u043a\u0430 \u043f\u0443\u0441\u0442\u043e. \u0421\u043a\u0430\u0436\u0438 \u0441\u043b\u043e\u0432\u043e \u0441 \u043a\u0430\u0440\u0442\u043e\u0447\u043a\u0438.",
dup:"\u0422\u0430\u043a\u043e\u0435 \u0441\u043b\u043e\u0432\u043e \u0443\u0436\u0435 \u0435\u0441\u0442\u044c",added:"\u0421\u043b\u043e\u0432\u043e \u0434\u043e\u0431\u0430\u0432\u043b\u0435\u043d\u043e",
baseBack:"\u0411\u0430\u0437\u043e\u0432\u044b\u0439 \u043d\u0430\u0431\u043e\u0440 \u0432\u043e\u0437\u0432\u0440\u0430\u0449\u0451\u043d",setReset:"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438 \u0441\u0431\u0440\u043e\u0448\u0435\u043d\u044b",
copied:"\u0421\u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d\u043e",loaded:"\u041d\u0430\u0431\u043e\u0440 \u0437\u0430\u0433\u0440\u0443\u0436\u0435\u043d",badData:"\u041d\u0435 \u0443\u0434\u0430\u043b\u043e\u0441\u044c \u0440\u0430\u0437\u043e\u0431\u0440\u0430\u0442\u044c \u043d\u0430\u0431\u043e\u0440",
sndReload:"\u0417\u0432\u0443\u043a\u0438 \u043f\u0435\u0440\u0435\u0447\u0438\u0442\u0430\u043d\u044b",
notWhole:"\u043d\u0435 \u0446\u0435\u043b\u0438\u043a\u043e\u043c",noR:"\u043d\u0435\u0442 \u0420",manualTag:"\u0432\u0440\u0443\u0447\u043d\u0443\u044e",
target:"\u0446\u0435\u043b\u044c: ",ok:"\u0437\u0430\u0447\u0451\u0442",miss:"\u043c\u0438\u043c\u043e",
rSuccess:"\u041f\u043e\u043b\u043d\u044b\u0439 \u0431\u0430\u043a \u2014 \u043f\u043e\u0445\u0432\u0430\u043b\u0430",
rCorrect:"\u0421\u043b\u043e\u0432\u043e \u0437\u0430\u0447\u0442\u0435\u043d\u043e",rWin:"\u041f\u043e\u0431\u0435\u0434\u0430 \u2014 \u0444\u0438\u043d\u0430\u043b",
rHelp:"\u041a\u0440\u0438\u043a \u0434\u0440\u0443\u0433\u0430 \u0432\u043e \u043b\u044c\u0434\u0443",rFree:"\u0413\u043e\u043b\u043e\u0441 \u0441\u043f\u0430\u0441\u0451\u043d\u043d\u043e\u0433\u043e",
file:"\u0444\u0430\u0439\u043b",synth:"\u0441\u0438\u043d\u0442\u0435\u0437",play:"\u25b6"
};
var FN={hatch:"\u0414\u0440\u0430\u043a\u043e\u043d\u0447\u0438\u043a",bunny:"\u0417\u0430\u0439\u0447\u0438\u043a",
kitten:"\u041a\u043e\u0442\u0451\u043d\u043e\u043a",fox:"\u041b\u0438\u0441\u0451\u043d\u043e\u043a",
penguin:"\u041f\u0438\u043d\u0433\u0432\u0438\u043d",girl:"\u0414\u0435\u0432\u043e\u0447\u043a\u0430"};
var BASE_WORDS=["\u0440\u0430\u043a","\u0440\u044b\u0431\u0430","\u0440\u043e\u0437\u0430","\u0440\u0443\u043a\u0430","\u0440\u0435\u043a\u0430",
"\u0440\u0430\u0434\u0443\u0433\u0430","\u0440\u0430\u043a\u0435\u0442\u0430","\u0440\u0430\u0431\u043e\u0442\u0430","\u0433\u043e\u0440\u0430","\u043d\u043e\u0440\u0430",
"\u043a\u043e\u0440\u0430","\u0442\u043e\u043f\u043e\u0440","\u0441\u044b\u0440","\u043c\u0438\u0440","\u0448\u0430\u0440","\u0442\u0438\u0433\u0440",
"\u0434\u0440\u0430\u043a\u043e\u043d","\u0432\u043e\u0440\u043e\u043d\u0430","\u0434\u043e\u0440\u043e\u0433\u0430","\u043a\u043e\u043c\u0430\u0440",
"\u0437\u0430\u0431\u043e\u0440","\u043f\u0438\u0440\u043e\u0433","\u043e\u0433\u0443\u0440\u0435\u0446","\u0431\u0430\u0440\u0430\u0431\u0430\u043d",
"\u0442\u0440\u0430\u043a\u0442\u043e\u0440","\u0444\u043e\u043d\u0430\u0440\u044c","\u043f\u043e\u0432\u0430\u0440","\u0431\u0435\u0440\u0451\u0437\u0430",
"\u043a\u0430\u0440\u0442\u0438\u043d\u0430","\u0441\u0430\u043c\u043e\u0432\u0430\u0440"];
var R_CHAR="\u0440";
function $(i){return document.getElementById(i);}
function cl(v,a,b){return v<a?a:v>b?b:v;}
function lp(a,b,t){return a+(b-a)*t;}
function rn(a,b){return a+Math.random()*(b-a);}
function ri(a,b){return Math.floor(rn(a,b+1));}
var TAU=Math.PI*2;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function norm(s){return String(s||"").toLowerCase().replace(/\u0451/g,"\u0435")
  .replace(/[^\u0430-\u044fa-z0-9 ]/g," ").replace(/\s+/g," ").trim();}
function cons(s){var o="",v="\u0430\u0435\u0451\u0438\u043e\u0443\u044b\u044d\u044e\u044f";
  for(var i=0;i<s.length;i++)if(v.indexOf(s[i])<0)o+=s[i];return o;}
function lev(a,b){var m=a.length,n=b.length;if(!m)return n;if(!n)return m;
  var p=[],c=[],i,j;for(j=0;j<=n;j++)p[j]=j;
  for(i=1;i<=m;i++){c[0]=i;for(j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));
  var t=p;p=c;c=t;}return p[n];}
function posOf(w){var s=norm(w),i=s.indexOf(R_CHAR);
  return i<0?"other":i===0?"start":i===s.length-1?"end":"mid";}
function syl(w){var v="\u0430\u0435\u0451\u0438\u043e\u0443\u044b\u044d\u044e\u044f",s=String(w).toLowerCase(),o=[],c="";
  for(var i=0;i<s.length;i++){c+=s[i];
    if(v.indexOf(s[i])>=0){var a=s[i+1],b=s[i+2];
      if(a&&v.indexOf(a)<0&&b&&v.indexOf(b)>=0){o.push(c);c="";}}}
  if(c)o.push(c);return o.length>1?o.join("-"):w;}

/* ---------- storage ---------- */
var WK="drrr.words.v22",SK="drrr.set.v23",CK="drrr.cats.v1";
var DEF={ice:110,drain:22,power:17,refuel:45,run:560,dscale:130,iscale:135,
  sens:62,hold:150,trillMode:"normal",strict:"soft",needR:false,manual:false,assist:true,
  syl:true,sound:true,volume:85,pool:"all"};
var S=JSON.parse(JSON.stringify(DEF));
try{var rawS=JSON.parse(localStorage.getItem(SK)||localStorage.getItem("drrr.set.v22")||"{}");
  Object.keys(rawS).forEach(function(k){if(k in S)S[k]=rawS[k];});}catch(e){}
if(["soft","normal","hard"].indexOf(S.trillMode)<0)S.trillMode="normal";
var FIXED=[{id:"start",k:"pStart"},{id:"mid",k:"pMid"},{id:"end",k:"pEnd"},{id:"other",k:"pOther"}];
var HUES=["#ff45c8","#ffd23f","#3fe0ff","#68ffc4","#ff8a1f","#9a6bff","#4bf2a1","#59c2ff","#ff7a9e","#c7f2ff"];
var cats=[];
function loadCats(){
  try{var a=JSON.parse(localStorage.getItem(CK)||"null");
    if(Array.isArray(a))cats=a.filter(function(c){return c&&c.id&&c.name;})
      .map(function(c){return {id:String(c.id),name:String(c.name),ch:String(c.ch||""),hue:c.hue||"#3fe0ff"};});}catch(e){}
}
loadCats();
function saveCats(){try{localStorage.setItem(CK,JSON.stringify(cats));}catch(e){}}
function catById(id){for(var i=0;i<cats.length;i++)if(cats[i].id===id)return cats[i];return null;}
function isFixed(id){for(var i=0;i<FIXED.length;i++)if(FIXED[i].id===id)return true;return false;}
function catName(id){
  if(id==="all")return L.poolAll;
  for(var i=0;i<FIXED.length;i++)if(FIXED[i].id===id)return L[FIXED[i].k];
  var c=catById(id);return c?c.name:L.poolAll;}
function catHue(id){var c=catById(id);return c?c.hue:"#8ea6c8";}
function inCat(w,id){
  if(id==="all")return true;
  if(isFixed(id))return w.pos===id;
  return w.cat===id;}
function poolList(id){return words.filter(function(w){return inCat(w,id);});}
function catCount(id){return poolList(id).length;}
var words=[];
function loadWords(){
  try{var a=JSON.parse(localStorage.getItem(WK)||localStorage.getItem("drrr.words.v21")||"null");
    if(a&&a.length){words=a.filter(function(x){return x&&x.w;}).map(function(x){
      return {w:String(x.w),pos:x.pos||posOf(x.w),cat:x.cat||"",n:x.n|0};});return;}}catch(e){}
  words=BASE_WORDS.map(function(w){return {w:w,pos:posOf(w),cat:"",n:0};});}
loadWords();
function saveWords(){try{localStorage.setItem(WK,JSON.stringify(words));}catch(e){}}
var svT=0;
function saveSet(){try{localStorage.setItem(SK,JSON.stringify(S));}catch(e){}
  var t=$("saved");t.textContent=L.saved;t.classList.add("show");
  clearTimeout(svT);svT=setTimeout(function(){t.classList.remove("show");},900);}
function hiWord(s){
  var c=catById(S.pool),ch=(c&&c.ch)?c.ch:R_CHAR;
  var safe=ch.replace(/[^\u0430-\u044f\u0451]/gi,"");
  if(!safe)safe=R_CHAR;
  var re=new RegExp("["+safe+"]","gi");
  return esc(s).replace(re,function(m){return "<em>"+m+"</em>";});}

/* ---------- synth sound ---------- */
var Snd={ctx:null,master:null,fg:null,rg:null,ff:null,ready:false,nb:null,
init:function(){if(this.ready)return;var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
  try{this.ctx=new AC();}catch(e){return;}var c=this.ctx;
  this.master=c.createGain();this.master.gain.value=S.sound?S.volume/100:0;
  var cp=c.createDynamicsCompressor();this.master.connect(cp);cp.connect(c.destination);
  var n=Math.floor(c.sampleRate*2),b=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0),l=0;
  for(var i=0;i<n;i++){var w=Math.random()*2-1;l=(l+.02*w)/1.02;d[i]=l*3.2;}this.nb=b;
  var s=c.createBufferSource();s.buffer=b;s.loop=true;
  var bp=c.createBiquadFilter();bp.type="bandpass";bp.frequency.value=900;
  var hp=c.createBiquadFilter();hp.type="highpass";hp.frequency.value=220;
  this.fg=c.createGain();this.fg.gain.value=0;
  s.connect(bp);bp.connect(hp);hp.connect(this.fg);this.fg.connect(this.master);s.start();this.ff=bp;
  var o=c.createOscillator();o.type="sawtooth";o.frequency.value=66;
  var lpf=c.createBiquadFilter();lpf.type="lowpass";lpf.frequency.value=270;
  this.rg=c.createGain();this.rg.gain.value=0;
  var lf=c.createOscillator();lf.frequency.value=23;var lg=c.createGain();lg.gain.value=14;
  lf.connect(lg);lg.connect(o.frequency);lf.start();
  o.connect(lpf);lpf.connect(this.rg);this.rg.connect(this.master);o.start();
  var ws=c.createBufferSource();ws.buffer=b;ws.loop=true;
  var wf=c.createBiquadFilter();wf.type="lowpass";wf.frequency.value=400;
  var wg=c.createGain();wg.gain.value=.03;ws.connect(wf);wf.connect(wg);wg.connect(this.master);ws.start();
  this.ready=true;},
resume:function(){if(this.ctx&&this.ctx.state==="suspended")this.ctx.resume();},
vol:function(){if(this.ready)this.master.gain.setTargetAtTime(S.sound?S.volume/100:0,this.ctx.currentTime,.05);
  Object.keys(Files.voices).forEach(function(k){Files.voices[k].forEach(function(a){a.volume=S.sound?S.volume/100:0;});});},
fire:function(on,k){if(!this.ready)return;var t=this.ctx.currentTime;
  this.fg.gain.setTargetAtTime(on?.19*k:0,t,.06);
  this.rg.gain.setTargetAtTime(on?.12*k:0,t,.08);
  this.ff.frequency.setTargetAtTime(700+900*k,t,.1);},
blip:function(f,du,ty,v,sl){if(!this.ready||!S.sound)return;var c=this.ctx,t=c.currentTime,
  o=c.createOscillator(),g=c.createGain();o.type=ty||"triangle";o.frequency.setValueAtTime(f,t);
  if(sl)o.frequency.exponentialRampToValueAtTime(Math.max(40,sl),t+du);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v||.2,t+.012);
  g.gain.exponentialRampToValueAtTime(.0001,t+du);
  o.connect(g);g.connect(this.master);o.start(t);o.stop(t+du+.03);},
noise:function(du,f,v,ty){if(!this.ready||!S.sound)return;var c=this.ctx,t=c.currentTime,
  s=c.createBufferSource();s.buffer=this.nb;var bf=c.createBiquadFilter();bf.type=ty||"highpass";bf.frequency.value=f;
  var g=c.createGain();g.gain.setValueAtTime(v||.3,t);g.gain.exponentialRampToValueAtTime(.0001,t+du);
  s.connect(bf);bf.connect(g);g.connect(this.master);s.start(t);s.stop(t+du+.02);},
drip:function(){this.blip(940,.13,"sine",.08,440);},
settle:function(){this.noise(.34,520,.12,"lowpass");},
word:function(){var s=this;s.blip(680,.12,"triangle",.17);setTimeout(function(){s.blip(1010,.22,"triangle",.17);},100);},
full:function(){var s=this;[659,880,1047,1319].forEach(function(f,i){setTimeout(function(){s.blip(f,.34,"triangle",.2);},i*100);});},
nope:function(){this.blip(300,.14,"sine",.08,220);},
rescue:function(){var s=this;[523,659,784,1047].forEach(function(f,i){setTimeout(function(){s.blip(f,.32,"triangle",.18);},i*92);});},
win:function(){var s=this;[523,659,784,1047,1319,1568].forEach(function(f,i){setTimeout(function(){s.blip(f,.4,"triangle",.18);},i*125);});},
empty:function(){this.blip(190,.2,"sawtooth",.07,110);}};

/* ---------- asset voices ---------- */
var Files={pool:{},voices:{},vix:{},ok:{},src:{},lock:false,cur:null,lockT:0,
list:[
["correct",["correct.mp3","correct.wav","correct.ogg"],"rCorrect"],
["win",["win.mp3","win.wav","win.ogg"],"rWin"],
["success",["success.mp3"],"rSuccess"],
["help_hatch",["help_hatch.mp3"],"rHelp"],["help_bunny",["help_bunny.mp3"],"rHelp"],
["help_kitten",["help_kitten.mp3"],"rHelp"],["help_fox",["help_fox.mp3"],"rHelp"],
["help_penguin",["help_penguin.mp3"],"rHelp"],["help_girl",["help_girl.mp3"],"rHelp"],
["free_hatch",["free_hatch.mp3","hatch.mp3"],"rFree"],["free_bunny",["free_bunny.mp3","bunny.mp3"],"rFree"],
["free_kitten",["free_kitten.mp3","kitten.mp3"],"rFree"],["free_fox",["free_fox.mp3","fox.mp3"],"rFree"],
["free_penguin",["free_penguin.mp3","penguin.mp3"],"rFree"],["free_girl",["free_girl.mp3","girl.mp3"],"rFree"]],
load:function(){var self=this;this.list.forEach(function(it){self.tryKey(it,0);});},
reload:function(){this.release();this.pool={};this.voices={};this.vix={};this.ok={};this.src={};this.load();},
tryKey:function(it,idx){var self=this;
  if(idx>=it[1].length){self.ok[it[0]]=false;renderSound();return;}
  var a=new Audio();a.preload="auto";a.volume=S.sound?S.volume/100:0;
  a.addEventListener("loadeddata",function(){
    if(self.pool[it[0]])return;
    var v=[a];
    for(var n=1;n<3;n++){var b=new Audio(a.src);b.preload="auto";b.volume=a.volume;v.push(b);}
    self.pool[it[0]]=a;self.voices[it[0]]=v;self.vix[it[0]]=0;
    self.ok[it[0]]=true;self.src[it[0]]=it[1][idx];renderSound();});
  a.addEventListener("error",function(){self.tryKey(it,idx+1);});
  a.src="assets/"+it[1][idx];try{a.load();}catch(e){}},
release:function(){if(this.lockT){clearTimeout(this.lockT);this.lockT=0;}
  if(this.cur){try{this.cur.pause();}catch(e){}this.cur=null;}this.lock=false;},
play:function(k,v,mode){
  if(!S.sound)return false;
  var vs=this.voices[k];if(!vs||!vs.length)return false;
  if(mode!=="ui"&&mode!=="force"&&this.lock)return false;
  if(mode==="force")this.release();
  var n=this.vix[k]||0;this.vix[k]=(n+1)%vs.length;
  var c=vs[n];
  try{c.currentTime=0;}catch(e){}
  c.volume=cl(S.volume/100*(v==null?1:v),0,1);
  if(mode!=="ui"){
    this.lock=true;this.cur=c;var self=this;
    var rel=function(){if(self.cur===c)self.release();};
    c.onended=rel;c.onerror=rel;
    var d=(c.duration&&isFinite(c.duration))?c.duration*1000+220:1500;
    this.lockT=setTimeout(rel,cl(d,350,7000));
  }else{c.onended=null;c.onerror=null;}
  try{var p=c.play();if(p&&p.catch)p.catch(function(){if(mode!=="ui"&&Files.cur===c)Files.release();});}
  catch(e){if(mode!=="ui"&&this.cur===c)this.release();return false;}
  return true;},
help:function(kind){return this.play("help_"+kind);},
free:function(kind){if(this.play("free_"+kind,null,"force"))return true;Snd.rescue();return false;},
wordSfx:function(){if(this.play("correct",null,"force"))return true;Snd.word();return false;},
fullSfx:function(){if(this.play("success",null,"force"))return true;Snd.full();return false;},
winSfx:function(){if(this.play("win",null,"force"))return true;Snd.win();return false;}};

/* ---------- trill analyser ---------- */
function makeCore(){
  var N=512,env=new Float32Array(N),ei=0,fill=0;
  function c01(v){return v<0?0:v>1?1:v;}
  return {push:function(v){env[ei]=v;ei=(ei+1)%N;if(fill<N)fill++;},
  analyze:function(rate,mode){
    var M=Math.min(fill,170),i,zero={level:0,depth:0,freq:0,score:0};
    if(M<70)return zero;
    var a=new Float32Array(M);
    for(i=0;i<M;i++)a[i]=env[(ei-M+i+N)%N];
    var sm=new Float32Array(M);
    for(i=0;i<M;i++){var p=a[i>0?i-1:0],q=a[i],r=a[i<M-1?i+1:M-1];sm[i]=(p+2*q+r)*0.25;}
    var mean=0;for(i=0;i<M;i++)mean+=sm[i];mean/=M;
    if(mean<0.006)return {level:mean,depth:0,freq:0,score:0};
    var W=18,pre=new Float32Array(M+1),ac=new Float32Array(M);
    for(i=0;i<M;i++)pre[i+1]=pre[i]+sm[i];
    for(i=0;i<M;i++){var l=Math.max(0,i-W),r2=Math.min(M-1,i+W);ac[i]=sm[i]-(pre[r2+1]-pre[l])/(r2-l+1);}
    var e0=0;for(i=0;i<M;i++)e0+=ac[i]*ac[i];
    if(e0<1e-10)return {level:mean,depth:0,freq:0,score:0};
    var depth=Math.sqrt(e0/M)/mean,low=0,mx=0,mn=1e9;
    for(i=0;i<M;i++){if(sm[i]<mean*0.55)low++;if(sm[i]>mx)mx=sm[i];if(sm[i]<mn)mn=sm[i];}
    var valley=low/M;
    var ptd=(mx-mn)/(mean+1e-6);
    function peak(lo,hi){var b=0,bl=0;lo=Math.max(2,lo);hi=Math.min(M-8,hi);
      for(var lag=lo;lag<=hi;lag++){var s=0,n=M-lag;
        for(var k=0;k<n;k++)s+=ac[k]*ac[k+lag];
        var rr=s/e0;if(rr>b){b=rr;bl=lag;}}
      return {v:b,lag:bl};}
    var tr=peak(Math.floor(rate/45),Math.ceil(rate/12));
    var fa=peak(2,Math.floor(rate/60));
    var freq=tr.lag?rate/tr.lag:0;
    var p0=.26,pR=.32,d0=.14,dR=.28,v0=.06,vR=.14;
    if(mode==="soft"){p0=.19;pR=.30;d0=.09;dR=.24;v0=.03;vR=.11;}
    else if(mode==="hard"){p0=.36;pR=.32;d0=.22;dR=.28;v0=.10;vR=.14;}
    var pS=c01((tr.v-p0)/pR);
    var dS=c01((Math.max(depth,ptd*0.55)-d0)/dR);
    var vS=c01((valley-v0)/vR);
    var lS=c01((mean-0.008)/0.05);
    var quality=pS*(0.45+0.55*dS)*(0.55+0.45*vS);
    var dom=tr.v>fa.v*1.05?1:(tr.v>fa.v*0.85?0.5:0.15);
    var band=(freq>=12&&freq<=45)?1:((freq>=9&&freq<=52)?0.45:0.1);
    return {level:mean,depth:depth,freq:freq,score:quality*lS*dom*band};}};
}
var Mic={on:false,ctx:null,stream:null,an:null,td:null,sp:null,src:null,core:null,
level:0,score:0,raw:0,freq:0,depth:0,gate:false,above:0,below:0,
start:function(){var self=this;if(this.on)return Promise.resolve(true);
  if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia)return Promise.resolve(false);
  return navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}})
  .then(function(st){
    self.stream=st;Snd.init();Snd.resume();
    var AC=window.AudioContext||window.webkitAudioContext;self.ctx=new AC();
    var src=self.ctx.createMediaStreamSource(st);self.src=src;
    self.an=self.ctx.createAnalyser();self.an.fftSize=1024;self.an.smoothingTimeConstant=.3;
    src.connect(self.an);self.td=new Uint8Array(self.an.fftSize);
    var mute=self.ctx.createGain();mute.gain.value=0;mute.connect(self.ctx.destination);
    self.core=makeCore();
    var rate=self.ctx.sampleRate/256,k=0;
    self.sp=self.ctx.createScriptProcessor(512,1,1);
    self.sp.onaudioprocess=function(ev){
      var ch=ev.inputBuffer.getChannelData(0);
      for(var a=0;a<ch.length;a+=256){var s=0,n=0,e=Math.min(a+256,ch.length);
        for(var j=a;j<e;j++){var v=ch[j];s+=v*v;n++;}
        self.core.push(Math.sqrt(s/(n||1))*2.2);
        if((++k)%4===0){var r=self.core.analyze(rate,S.trillMode);
          self.raw=r.score;self.freq=r.freq;self.depth=r.depth;}}
      Vosk.feed(ch,self.ctx.sampleRate);};
    src.connect(self.sp);self.sp.connect(mute);
    self.on=true;return true;
  }).catch(function(){return false;});},
stop:function(){try{if(this.sp){this.sp.onaudioprocess=null;this.sp.disconnect();}}catch(e){}
  try{if(this.src)this.src.disconnect();}catch(e){}
  try{if(this.ctx)this.ctx.close();}catch(e){}
  if(this.stream)this.stream.getTracks().forEach(function(t){t.stop();});
  this.sp=this.src=this.ctx=this.stream=null;this.on=false;
  this.level=this.score=this.raw=0;this.gate=false;this.above=0;this.below=0;},
th:function(){return .46-S.sens/100*.38;},
update:function(dt){
  if(!this.on){this.level=lp(this.level,0,cl(dt*8,0,1));this.score=lp(this.score,0,cl(dt*6,0,1));
    this.gate=false;this.above=0;return;}
  this.an.getByteTimeDomainData(this.td);
  var s=0;for(var i=0;i<this.td.length;i++){var v=(this.td[i]-128)/128;s+=v*v;}
  this.level=lp(this.level,cl(Math.sqrt(s/this.td.length)*5.5,0,1),cl(dt*20,0,1));
  this.score=lp(this.score,this.raw,cl(dt*17,0,1));
  if(Vosk.rec){this.gate=false;this.above=0;this.below=0;return;}
  var th=this.th();
  if(!this.gate){if(this.score>th)this.above+=dt;else this.above=Math.max(0,this.above-dt*.8);
    if(this.above>S.hold/1000){this.gate=true;this.below=0;}}
  else{if(this.score<th*.5)this.below+=dt;else this.below=0;
    if(this.below>.2){this.gate=false;this.above=0;}}}};

var Listen={mode:null,downAt:0,tap:false,lastAuto:0,
begin:function(mode){var self=this;
  if(!Mic.on){toast(L.micDenied,"bad");showManual();return Promise.resolve(false);}
  return Vosk.begin().then(function(ok){if(ok){self.mode=mode;self.tap=false;Mic.gate=false;Mic.above=0;}return ok;});},
end:function(){var was=Vosk.rec;Vosk.end();this.mode=null;this.tap=false;
  if(was){Mic.above=0;Mic.below=0;}},
auto:function(){if(this.mode||Vosk.rec)return;
  var now=performance.now();if(now-this.lastAuto<1400)return;this.lastAuto=now;this.begin("auto");}};

var Vosk={ws:null,ready:false,rec:false,carry:[],fails:0,noModel:false,
connect:function(){var self=this;return new Promise(function(res){
  if(self.ws&&self.ready){res(true);return;}
  try{
    var ws=new WebSocket("ws://127.0.0.1:8766/");self.ws=ws;ws.binaryType="arraybuffer";var done=false;
    function fin(v){if(done)return;done=true;res(v);}
    ws.onmessage=function(ev){var d;try{d=JSON.parse(ev.data);}catch(e){return;}
      if(d.status==="no_model"){self.noModel=true;self.ready=false;fin(false);return;}
      if(d.status==="ready"){self.ready=true;fin(true);return;}
      if(d.partial&&d.partial.partial){if(self.rec)setLine(d.partial.partial,"rec",L.tagListen);return;}
      if(d.final){var t=(d.final.text||"").trim();if(t)self.verdict(t);}};
    ws.onerror=function(){self.ready=false;fin(false);};
    ws.onclose=function(){self.ready=false;};
    setTimeout(function(){fin(self.ready);},4000);
  }catch(e){res(false);}});},
feed:function(ch,inRate){
  if(!this.rec||G.firing||!this.ws||this.ws.readyState!==1)return;
  var ratio=inRate/16000,i;
  for(i=0;i<ch.length;i++)this.carry.push(ch[i]);
  var need=Math.floor(this.carry.length/ratio);if(need<1)return;
  var pcm=new Int16Array(need);
  for(i=0;i<need;i++){var p=i*ratio,i0=Math.floor(p),i1=Math.min(i0+1,this.carry.length-1),f=p-i0;
    var v=this.carry[i0]*(1-f)+this.carry[i1]*f;v=cl(v,-1,1);pcm[i]=v<0?v*0x8000:v*0x7FFF;}
  this.carry=this.carry.slice(Math.floor(need*ratio));
  try{this.ws.send(pcm.buffer);}catch(e){}},
begin:function(){var self=this;
  if(!Mic.on){toast(L.micDenied,"bad");return Promise.resolve(false);}
  return this.connect().then(function(ok){
    if(!ok){toast(self.noModel?L.noModel:L.noServer,"bad");showManual();return false;}
    self.carry=[];self.rec=true;
    try{self.ws.send(JSON.stringify({action:"reset"}));}catch(e){}
    setLine("\u2026","rec",L.tagRec);return true;});},
end:function(){if(!this.rec)return;this.rec=false;this.carry=[];
  try{if(this.ws&&this.ws.readyState===1)this.ws.send(JSON.stringify({action:"final"}));}catch(e){}},
verdict:function(txt){
  if(G.phase!=="play"||!G.word)return;
  var target=G.word.w,n=norm(txt),compact=n.replace(/ /g,"");
  if(/^(.)\1+$/.test(compact)||/\u0440\u0440/.test(compact)){
    setLine(txt,"bad",L.tagGrowl);logHeard(txt,target,false,L.tagGrowl);return;}
  var t=norm(target),pool=[n].concat(n.split(" ").filter(Boolean)),best=null;
  var thr=S.strict==="soft"?.66:(S.strict==="hard"?1:.84),tol=S.strict==="hard"?0:1;
  var need=S.needR&&t.indexOf(R_CHAR)>=0;
  for(var i=0;i<pool.length;i++){var c=pool[i];if(!c)continue;
    if(c.length<t.length){if(!best)best={ok:false,text:c,reason:L.notWhole,score:0};continue;}
    var d=lev(c,t),sc=c===t?1:1-d/Math.max(c.length,t.length);
    var dc=lev(cons(c),cons(t)),hasR=c.indexOf(R_CHAR)>=0;
    var near=S.strict!=="hard"&&d<=1;
    var ok=(sc>=thr||near)&&dc<=tol&&(!need||hasR);
    var cand={ok:ok,text:c,reason:need&&!hasR?L.noR:"",score:sc};
    if(!best||sc>best.score)best=cand;
    if(ok){best=cand;break;}}
  if(!best)best={ok:false,text:n,reason:"",score:0};
  if(best.ok){this.fails=0;setLine(best.text,"ok",L.tagOk);logHeard(best.text,target,true,"");
    var wasAuto=Listen.mode==="auto";acceptWord();if(wasAuto)Listen.end();}
  else{this.fails++;setLine(best.text||txt,"bad",best.reason||L.tagMiss);
    logHeard(best.text||txt,target,false,best.reason);Snd.nope();showManual();
    if(this.fails>=2&&Listen.mode!=="auto")toast(L.sayWhole+target,"bad");
    if(Listen.mode==="auto")this.carry=[];}}};

/* ---------- characters ---------- */
var KINDS=["hatch","bunny","kitten","fox","penguin","girl"];
function limb(c,x1,y1,x2,y2,w,col){c.strokeStyle=col;c.lineWidth=w;c.lineCap="round";
  c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.stroke();}
function paw(c,x,y,rx,ry,col){c.fillStyle=col;c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);c.fill();}
function eyes(c,x1,x2,y,r,blink){[x1,x2].forEach(function(x){
  if(blink){c.strokeStyle="#2b1d3a";c.lineWidth=r*.42;c.lineCap="round";
    c.beginPath();c.arc(x,y+r*.2,r*.95,Math.PI*1.12,Math.PI*1.88);c.stroke();return;}
  c.fillStyle="#fff8ec";c.beginPath();c.ellipse(x,y,r*1.16,r*1.2,0,0,TAU);c.fill();
  c.fillStyle="#4b3a63";c.beginPath();c.arc(x+r*.14,y+r*.12,r*.82,0,TAU);c.fill();
  c.fillStyle="#140f1e";c.beginPath();c.arc(x+r*.2,y+r*.18,r*.46,0,TAU);c.fill();
  c.fillStyle="rgba(255,255,255,.96)";c.beginPath();c.arc(x+r*.5,y-r*.36,r*.3,0,TAU);c.fill();});}
function drawFriend(c,kind,s,t,blink,run){
  c.save();c.scale(s/100,s/100);
  var st=run?Math.sin(t*19)*10*run:0,bo=run?Math.abs(Math.sin(t*19))*5*run:Math.sin(t*2.2)*1.6;
  c.translate(0,-bo);if(run)c.rotate(-.09*run);
  if(kind==="hatch"){
    limb(c,-14,26,-20+st,44,15,"#2fbf9a");paw(c,-21+st,45,10,6,"#68ffc4");
    limb(c,14,26,20-st,44,15,"#2fbf9a");paw(c,21-st,45,10,6,"#68ffc4");
    c.strokeStyle="#2fbf9a";c.lineWidth=10;c.lineCap="round";
    c.beginPath();c.moveTo(18,24);c.quadraticCurveTo(40,30,44,12+Math.sin(t*2.4)*4);c.stroke();
    c.fillStyle="#ffd23f";c.beginPath();c.moveTo(44,6);c.lineTo(52,12);c.lineTo(44,18);c.closePath();c.fill();
    c.fillStyle="#2fbf9a";
    c.beginPath();c.moveTo(-16,-4);c.quadraticCurveTo(-42,-22,-34,4);c.quadraticCurveTo(-26,10,-14,8);c.closePath();c.fill();
    c.beginPath();c.moveTo(16,-4);c.quadraticCurveTo(42,-22,34,4);c.quadraticCurveTo(26,10,14,8);c.closePath();c.fill();
    c.fillStyle="#4bf2a1";c.beginPath();c.ellipse(0,16,25,27,0,0,TAU);c.fill();
    c.fillStyle="#c7f2ff";c.beginPath();c.ellipse(0,22,15,17,0,0,TAU);c.fill();
    limb(c,-22,10,-30-st*.5,26,11,"#4bf2a1");paw(c,-31-st*.5,27,7,6,"#2fbf9a");
    limb(c,22,10,30+st*.5,26,11,"#4bf2a1");paw(c,31+st*.5,27,7,6,"#2fbf9a");
    c.fillStyle="#4bf2a1";c.beginPath();c.ellipse(0,-14,23,21,0,0,TAU);c.fill();
    c.fillStyle="#2fbf9a";
    c.beginPath();c.moveTo(-14,-28);c.lineTo(-9,-44);c.lineTo(-3,-29);c.closePath();c.fill();
    c.beginPath();c.moveTo(4,-29);c.lineTo(10,-42);c.lineTo(14,-28);c.closePath();c.fill();
    eyes(c,-9,9,-18,5,blink);
    c.strokeStyle="#1c7f66";c.lineWidth=2;c.beginPath();c.arc(0,-3,6,.15*Math.PI,.85*Math.PI);c.stroke();
  }else if(kind==="bunny"){
    limb(c,-11,28,-13+st,44,15,"#f0dfc9");paw(c,-14+st,45,11,7,"#fff4e6");
    limb(c,11,28,13-st,44,15,"#f0dfc9");paw(c,14-st,45,11,7,"#fff4e6");
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,18,24,26,0,0,TAU);c.fill();
    c.fillStyle="#ffe9d6";c.beginPath();c.ellipse(0,24,14,16,0,0,TAU);c.fill();
    limb(c,-21,8,-28-st*.5,26,11,"#fff4e6");paw(c,-29-st*.5,27,7,6,"#ffd9ec");
    limb(c,21,8,28+st*.5,26,11,"#fff4e6");paw(c,29+st*.5,27,7,6,"#ffd9ec");
    var tilt=run?.25:0;
    c.fillStyle="#fff4e6";
    c.beginPath();c.ellipse(-10,-34,7,19,-.14-tilt,0,TAU);c.fill();
    c.beginPath();c.ellipse(10,-34,7,19,.14-tilt,0,TAU);c.fill();
    c.fillStyle="#ffb3d9";
    c.beginPath();c.ellipse(-10,-34,3.2,12,-.14-tilt,0,TAU);c.fill();
    c.beginPath();c.ellipse(10,-34,3.2,12,.14-tilt,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,-9,24,22,0,0,TAU);c.fill();
    eyes(c,-9,9,-12,5,blink);
    c.fillStyle="#ff7fb8";c.beginPath();c.moveTo(0,-2);c.lineTo(-4,2);c.lineTo(4,2);c.closePath();c.fill();
  }else if(kind==="kitten"){
    limb(c,-12,28,-14+st,44,15,"#ef8f36");paw(c,-15+st,45,11,7,"#fff4e6");
    limb(c,12,28,14-st,44,15,"#ef8f36");paw(c,15-st,45,11,7,"#fff4e6");
    c.strokeStyle="#ef8f36";c.lineWidth=9;c.lineCap="round";
    c.beginPath();c.moveTo(20,22);c.quadraticCurveTo(44,24,42,-2+Math.sin(t*2.6)*5);c.stroke();
    c.fillStyle="#ff9f45";c.beginPath();c.ellipse(0,17,24,26,0,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,23,14,17,0,0,TAU);c.fill();
    limb(c,-21,7,-28-st*.5,25,11,"#ff9f45");paw(c,-29-st*.5,26,7,6,"#fff4e6");
    limb(c,21,7,28+st*.5,25,11,"#ff9f45");paw(c,29+st*.5,26,7,6,"#fff4e6");
    c.fillStyle="#ff9f45";
    c.beginPath();c.moveTo(-22,-16);c.lineTo(-17,-38);c.lineTo(-5,-22);c.closePath();c.fill();
    c.beginPath();c.moveTo(22,-16);c.lineTo(17,-38);c.lineTo(5,-22);c.closePath();c.fill();
    c.beginPath();c.ellipse(0,-9,24,22,0,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,1,13,9,0,0,TAU);c.fill();
    eyes(c,-9,9,-13,5,blink);
    c.fillStyle="#ff7fb8";c.beginPath();c.moveTo(0,-1);c.lineTo(-3.5,2.5);c.lineTo(3.5,2.5);c.closePath();c.fill();
  }else if(kind==="fox"){
    limb(c,-12,28,-14+st,44,15,"#e0651f");paw(c,-15+st,45,11,7,"#3a2418");
    limb(c,12,28,14-st,44,15,"#e0651f");paw(c,15-st,45,11,7,"#3a2418");
    c.strokeStyle="#e0651f";c.lineWidth=13;c.lineCap="round";
    c.beginPath();c.moveTo(19,22);c.quadraticCurveTo(46,26,44,Math.sin(t*2.2)*4);c.stroke();
    c.strokeStyle="#fff4e6";c.lineWidth=8;
    c.beginPath();c.moveTo(43,4);c.lineTo(44,-1+Math.sin(t*2.2)*4);c.stroke();
    c.fillStyle="#ff7a2f";c.beginPath();c.ellipse(0,17,24,26,0,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,24,14,16,0,0,TAU);c.fill();
    limb(c,-21,7,-28-st*.5,25,11,"#ff7a2f");paw(c,-29-st*.5,26,7,6,"#3a2418");
    limb(c,21,7,28+st*.5,25,11,"#ff7a2f");paw(c,29+st*.5,26,7,6,"#3a2418");
    c.fillStyle="#ff7a2f";
    c.beginPath();c.moveTo(-23,-14);c.lineTo(-19,-40);c.lineTo(-5,-22);c.closePath();c.fill();
    c.beginPath();c.moveTo(23,-14);c.lineTo(19,-40);c.lineTo(5,-22);c.closePath();c.fill();
    c.beginPath();c.ellipse(0,-9,24,22,0,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.moveTo(-16,-5);c.quadraticCurveTo(0,24,16,-5);
    c.quadraticCurveTo(0,4,-16,-5);c.fill();
    eyes(c,-10,10,-14,5,blink);
    c.fillStyle="#2a1a12";c.beginPath();c.ellipse(0,7,4.5,3.5,0,0,TAU);c.fill();
  }else if(kind==="penguin"){
    paw(c,-11+st*.6,44,11,6,"#ff9f45");paw(c,11-st*.6,44,11,6,"#ff9f45");
    limb(c,-9,30,-10+st*.6,42,14,"#16233f");limb(c,9,30,10-st*.6,42,14,"#16233f");
    c.fillStyle="#1b2b52";c.beginPath();c.ellipse(0,8,26,34,0,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,14,18,26,0,0,TAU);c.fill();
    limb(c,-24,-2,-30-st*.4,22,12,"#16233f");limb(c,24,-2,30+st*.4,22,12,"#16233f");
    c.fillStyle="#1b2b52";c.beginPath();c.ellipse(0,-16,20,18,0,0,TAU);c.fill();
    c.fillStyle="#fff4e6";c.beginPath();c.ellipse(0,-13,15,13,0,0,TAU);c.fill();
    eyes(c,-8,8,-18,4.6,blink);
    c.fillStyle="#ff9f45";c.beginPath();c.moveTo(0,-9);c.lineTo(-7,-3);c.lineTo(7,-3);c.closePath();c.fill();
    c.fillStyle="#ff45c8";c.beginPath();c.ellipse(0,-30,20,7,0,0,TAU);c.fill();
    c.beginPath();c.arc(0,-38,7,0,TAU);c.fill();
  }else{
    limb(c,-9,30,-10+st,46,12,"#ffcfa8");paw(c,-11+st,48,9,5,"#ff45c8");
    limb(c,9,30,10-st,46,12,"#ffcfa8");paw(c,11-st,48,9,5,"#ff45c8");
    c.fillStyle="#ff45c8";c.beginPath();c.moveTo(-24,34);c.quadraticCurveTo(-15,4,-13,-4);
    c.lineTo(13,-4);c.quadraticCurveTo(15,4,24,34);c.quadraticCurveTo(0,40,-24,34);c.closePath();c.fill();
    c.fillStyle="#ffd23f";c.beginPath();c.ellipse(0,34,24,5,0,0,TAU);c.fill();
    limb(c,-14,0,-25-st*.6,18,10,"#ff45c8");paw(c,-26-st*.6,19,6,6,"#ffcfa8");
    limb(c,14,0,25+st*.6,18,10,"#ff45c8");paw(c,26+st*.6,19,6,6,"#ffcfa8");
    c.fillStyle="#ffcfa8";c.beginPath();c.ellipse(0,-22,20,19,0,0,TAU);c.fill();
    c.fillStyle="#5a3a22";c.beginPath();c.arc(0,-26,20,Math.PI,TAU);c.fill();
    c.beginPath();c.ellipse(-19,-14,6,13,.2,0,TAU);c.fill();
    c.beginPath();c.ellipse(19,-14,6,13,-.2,0,TAU);c.fill();
    c.fillStyle="#3fe0ff";c.beginPath();c.arc(0,-34,21,Math.PI,TAU);c.fill();c.fillRect(-21,-35,42,7);
    c.fillStyle="#fff4e6";c.beginPath();c.arc(0,-55,7,0,TAU);c.fill();
    eyes(c,-8,8,-22,4.8,blink);
    c.strokeStyle="#c96a52";c.lineWidth=2;c.beginPath();c.arc(0,-14,6,.15*Math.PI,.85*Math.PI);c.stroke();}
  c.restore();}
var TH={};
function makeThumbs(){KINDS.forEach(function(k){var c=document.createElement("canvas");
  c.width=c.height=104;var x=c.getContext("2d");x.translate(52,54);drawFriend(x,k,88,0,false,0);
  TH[k]=c.toDataURL();});}

/* ---------- state ---------- */
var G={phase:"start",level:0,fuel:100,ice:110,iceMax:110,melt:0,puddle:0,
firing:false,hold:false,useMic:false,word:null,last:"",cool:0,
words:0,fulls:0,t0:0,elapsed:0,shake:0,rescueT:0,runner:null,cols:[],
blink:0,blinkT:2,dripAcc:0,winT:0,
fire:[],snow:[],drips:[],ripples:[],hearts:[],steam:[],spark:[],dust:[]};
var cvs=$("stage"),ctx=cvs.getContext("2d",{alpha:false});
var W=0,H=0,DPR=1,bg=null,LO={};
function measure(){var h=$("bottom").offsetHeight||220;
  document.documentElement.style.setProperty("--dockH",(h+12)+"px");return h+12;}
function layout(){
  var dh=parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--dockH"))||230;
  var narrow=W<900,top=narrow?146:120;
  var gy=Math.max(H*.44,H-dh-22),av=Math.max(170,gy-top);
  var s=cl(Math.min(W/1180,av/540),.4,1.3);
  LO.s=s;LO.ds=s*S.dscale/100;LO.is=s*S.iscale/100;LO.gy=gy;
  LO.iw=170*LO.is;LO.ih=212*LO.is;
  LO.ix=W*(narrow?.72:.73);LO.iy=gy-LO.ih*.5;
  LO.dx=W*(narrow?.26:.23);LO.dy=gy-88*LO.ds;
  LO.mx=LO.dx+100*LO.ds;LO.my=LO.dy-46*LO.ds;
  LO.py=gy+4*LO.is;LO.ry=gy-52*s;}
function resize(){DPR=Math.min(2,window.devicePixelRatio||1);
  W=window.innerWidth;H=window.innerHeight;
  cvs.width=Math.floor(W*DPR);cvs.height=Math.floor(H*DPR);
  cvs.style.width=W+"px";cvs.style.height=H+"px";
  ctx.setTransform(DPR,0,0,DPR,0,0);measure();layout();bake();snow();}
function bake(){
  bg=document.createElement("canvas");bg.width=Math.floor(W*DPR);bg.height=Math.floor(H*DPR);
  var b=bg.getContext("2d");b.setTransform(DPR,0,0,DPR,0,0);
  var sky=b.createLinearGradient(0,0,W*.3,H);
  sky.addColorStop(0,"#04070f");sky.addColorStop(.42,"#081226");sky.addColorStop(.78,"#0e2247");sky.addColorStop(1,"#15305c");
  b.fillStyle=sky;b.fillRect(0,0,W,H);
  for(var i=0;i<170;i++){b.globalAlpha=rn(.25,.95);b.fillStyle=i%9?"#fff4e6":"#c7f2ff";
    b.beginPath();b.arc(rn(0,W),rn(0,H*.62),rn(.4,1.8),0,TAU);b.fill();}
  b.globalAlpha=1;
  var mx=W*.86,my=Math.max(66,LO.gy*.22);
  var mg=b.createRadialGradient(mx,my,4,mx,my,130);
  mg.addColorStop(0,"rgba(199,242,255,.5)");mg.addColorStop(1,"rgba(199,242,255,0)");
  b.fillStyle=mg;b.beginPath();b.arc(mx,my,130,0,TAU);b.fill();
  b.fillStyle="#e8f7ff";b.beginPath();b.arc(mx,my,27,0,TAU);b.fill();
  var gy=LO.gy;
  [{y:gy*.78,h:gy*.28,a:"#132a55",bb:"#0b1a38",n:7,o:.85},
   {y:gy*.88,h:gy*.22,a:"#1b3a6f",bb:"#112748",n:5,o:1},
   {y:gy*.96,h:gy*.16,a:"#27528f",bb:"#193561",n:4,o:1}].forEach(function(r,li){
    b.globalAlpha=r.o;var g=b.createLinearGradient(0,r.y-r.h,0,r.y+r.h);
    g.addColorStop(0,r.a);g.addColorStop(1,r.bb);b.fillStyle=g;
    b.beginPath();b.moveTo(-40,r.y+r.h);var step=(W+80)/r.n,i,px,py;
    for(i=0;i<=r.n;i++){px=-40+i*step;py=r.y-r.h*(.55+.45*Math.abs(Math.sin(i*1.7+li*2.1)));
      b.lineTo(px,py);b.lineTo(px+step*.5,r.y-r.h*.18);}
    b.lineTo(W+40,r.y+r.h);b.closePath();b.fill();
    b.fillStyle="rgba(199,242,255,.5)";
    for(i=0;i<=r.n;i++){px=-40+i*step;py=r.y-r.h*(.55+.45*Math.abs(Math.sin(i*1.7+li*2.1)));
      b.beginPath();b.moveTo(px,py);b.lineTo(px-13,py+17);b.lineTo(px+3,py+19);b.lineTo(px+13,py+16);b.closePath();b.fill();}});
  b.globalAlpha=1;
  var gr=b.createLinearGradient(0,gy-26,0,H);
  gr.addColorStop(0,"#2a5c9e");gr.addColorStop(.3,"#1b3f77");gr.addColorStop(1,"#0a1936");
  b.fillStyle=gr;b.fillRect(0,gy-26,W,H-gy+26);
  b.fillStyle="rgba(199,242,255,.08)";
  for(var k=0;k<40;k++){b.beginPath();b.ellipse(rn(0,W),rn(gy,H),rn(6,28),rn(2,6),0,0,TAU);b.fill();}}
function snow(){G.snow.length=0;var n=W<700?60:110;
  for(var i=0;i<n;i++)G.snow.push({x:rn(0,W),y:rn(0,H),r:rn(.8,3),v:rn(14,52),d:rn(-14,14),p:rn(0,TAU),f:Math.random()<.55});}
function makeCols(){G.cols=[];for(var i=0;i<40;i++){var u=i/39,e=Math.pow(Math.abs(u-.5)*2,2.1);
  G.cols.push({top:.32+Math.random()*.9+e*Math.random()*.4,bot:.08+Math.random()*.18,p:Math.random()*TAU,w:Math.random()*.5+.5});}}
function iceHP(l){return Math.round(S.ice*(1+l*.22));}

/* ---------- UI helpers ---------- */
var HC={};
function setTxt(id,v){if(HC[id]!==v){HC[id]=v;var e=$(id);if(e)e.textContent=v;}}
function applyLocale(){
  document.title=L.brand;
  Array.prototype.forEach.call(document.querySelectorAll("[data-t]"),function(e){
    var k=e.getAttribute("data-t");if(L[k]!=null)e.textContent=L[k];});
  $("roarBtn").textContent=L.roar;$("sayBtn").textContent=L.say;$("okBtn").textContent=L.manual;
  $("startMic").textContent=L.startMic;$("startNo").textContent=L.startNo;$("startCab").textContent=L.startCab;
  $("againBtn").textContent=L.again;$("winCab").textContent=L.cab;
  $("addBtn").textContent=L.add;$("newWord").placeholder=L.newPh;
  $("catName").placeholder=L.catNamePh;$("catChar").placeholder=L.catCharPh;
  $("catCreate").textContent=L.catCreate;$("catCancel").textContent=L.catCancel;
  $("resetWords").textContent=L.resetWords;$("micTest").textContent=L.micTest;
  $("reloadSnd").textContent=L.reloadSnd;
  $("resetSet").textContent=L.resetSet;$("loadData").textContent=L.load;$("copyData").textContent=L.copy;
  Array.prototype.forEach.call(document.querySelectorAll("[data-close]"),function(e){e.textContent=L.close;});
  $("lState").textContent=L.listenIdle;$("lTag").textContent=L.tagIdle;
  $("trillNum").textContent=L.off;
  ["sens","hold","strict","needR","manual","assist","volume","iceS","drain","power","refuel","run",
   "dScale","iScale","syl","trillMode"].forEach(function(k){
    var el=document.querySelector('[data-t="'+k+'"]');
    if(el&&el.tagName==="LABEL"){var sp=el.querySelector("span"),d=L[k+"D"];
      el.textContent=L[k==="manual"?"manualA":k];
      if(sp)sp.textContent=d;else if(d){var s2=document.createElement("span");s2.textContent=d;el.appendChild(s2);}}});
}
var toastT=0;
function toast(t,k){var e=$("toast");e.textContent=t;
  var c="toast show";if(k==="full")c+=" full";else if(k==="bad")c+=" bad";else if(k===true||k==="fire")c+=" fire";
  e.className=c;clearTimeout(toastT);toastT=setTimeout(function(){e.className="toast";},k==="full"?2100:1600);}
function setLine(t,k,tag){$("lHeard").textContent=t||"\u2014";
  $("lTag").textContent=tag||L.tagIdle;
  $("lTag").className="vt"+(k==="ok"?" ok":k==="bad"?" bad":k==="rec"?" rec":"");
  $("listen").className="listen"+(k==="ok"?" ok":k==="bad"?" bad":k==="rec"?" rec":"");
  $("dot").className="dot"+(k==="rec"?" rec":Mic.on?" live":"");}
var hLog=[];
function logHeard(t,target,ok,why){hLog.unshift({t:t||"\u2014",g:target||"",ok:!!ok,w:why||""});
  if(hLog.length>14)hLog.pop();renderLog();}
function renderLog(){var b=$("hLog");if(!b)return;
  if(!hLog.length){b.innerHTML='<div class="empty">'+esc(L.noLog)+"</div>";return;}
  b.innerHTML="";hLog.forEach(function(h){
    var r=document.createElement("div");r.className="wr";
    var w=document.createElement("div");w.className="ww";w.style.fontSize="13px";
    w.innerHTML=esc(h.t)+'<span style="display:block;font-size:10px;color:#8ea6c8;font-weight:700">'+
      esc(L.target+h.g)+(h.w?" \u00b7 "+esc(h.w):"")+"</span>";
    var t=document.createElement("span");t.className="tg";t.textContent=h.ok?L.ok:L.miss;
    if(h.ok)t.style.color="#4bf2a1";
    r.appendChild(w);r.appendChild(t);b.appendChild(r);});}
function showManual(){var b=$("okBtn");
  if(S.manual||!Mic.on||!Vosk.ready||Vosk.fails>=2)b.classList.remove("hide");
  else b.classList.add("hide");}
function hint(){var h=$("hint");
  if(G.phase==="rescue")h.textContent=L.hintRun;
  else if(G.phase==="win")h.textContent=L.hintWin;
  else if(Vosk.rec)h.textContent=L.hintWord+"\u00ab"+(G.word?G.word.w:"")+"\u00bb"+L.roarPause;
  else if(G.fuel<=.6)h.textContent=L.hintWord+"\u00ab"+(G.word?G.word.w:"")+"\u00bb";
  else if(G.fuel>=99.5)h.textContent=L.hintFull+(KINDS.length-G.level)+L.hintSpace;
  else h.textContent=L.hintRoar+(KINDS.length-G.level)+L.hintSpace;
  measure();layout();}

/* ---------- categories UI ---------- */
var filter="all";
function renderCats(){
  var flt=$("flt");flt.innerHTML="";
  function chip(id,label){
    var b=document.createElement("button");
    b.className=(filter===id?"on":"");
    b.innerHTML=esc(label)+'<span class="n">'+catCount(id)+"</span>";
    if(!isFixed(id)&&id!=="all"){b.style.borderColor=catHue(id);if(filter!==id)b.style.color=catHue(id);}
    b.onclick=function(){filter=id;renderCats();renderWords();};
    flt.appendChild(b);
  }
  chip("all",L.fAll);
  FIXED.forEach(function(f){chip(f.id,L[f.k]);});
  cats.forEach(function(c){chip(c.id,c.name+(c.ch?" ["+c.ch+"]":""));});
  var plus=document.createElement("button");
  plus.className="plus";plus.textContent="+";plus.title=L.catCreate;
  plus.onclick=function(){$("catAdd").classList.remove("hide");$("catName").focus();};
  flt.appendChild(plus);

  var sel=$("newCat");sel.innerHTML="";
  var o0=document.createElement("option");o0.value="";o0.textContent=L.noCat;sel.appendChild(o0);
  cats.forEach(function(c){var o=document.createElement("option");o.value=c.id;o.textContent=c.name;sel.appendChild(o);});

  var ps=$("poolSel");ps.innerHTML="";
  var pa=document.createElement("option");pa.value="all";pa.textContent=L.poolAll;ps.appendChild(pa);
  FIXED.forEach(function(f){var o=document.createElement("option");o.value=f.id;o.textContent=L[f.k];ps.appendChild(o);});
  cats.forEach(function(c){var o=document.createElement("option");o.value=c.id;o.textContent=c.name;ps.appendChild(o);});
  ps.value=(S.pool==="all"||isFixed(S.pool)||catById(S.pool))?S.pool:"all";
  S.pool=ps.value;

  var cl2=$("catList");cl2.innerHTML="";
  if(!cats.length){cl2.innerHTML='<div class="empty">'+esc(L.noCats)+"</div>";}
  cats.forEach(function(c,i){
    var row=document.createElement("div");row.className="wr cr";
    var dot=document.createElement("i");dot.className="cd";dot.style.background=c.hue;dot.style.color=c.hue;
    var nm=document.createElement("input");nm.value=c.name;nm.maxLength=28;
    nm.onchange=function(){var v=nm.value.trim();if(!v){nm.value=c.name;return;}
      c.name=v;saveCats();renderCats();renderWords();};
    var ch=document.createElement("input");ch.className="ch";ch.value=c.ch;ch.maxLength=2;
    ch.onchange=function(){c.ch=ch.value.replace(/[^\u0430-\u044f\u0451]/gi,"").slice(0,2).toLowerCase();
      ch.value=c.ch;saveCats();renderCats();renderWords();if(G.word)showWord();};
    var cnt=document.createElement("span");cnt.className="cn";cnt.textContent=catCount(c.id);
    var use=document.createElement("button");use.className="ib";use.textContent="\u25b6";use.title=L.pool;
    use.onclick=function(){S.pool=c.id;saveSet();renderCats();nextWord();hint();};
    var del=document.createElement("button");del.className="ib dl";del.textContent="\u2715";
    del.onclick=function(){
      words.forEach(function(w){if(w.cat===c.id)w.cat="";});
      cats.splice(i,1);
      if(S.pool===c.id)S.pool="all";
      if(filter===c.id)filter="all";
      saveCats();saveWords();saveSet();renderCats();renderWords();nextWord();toast(L.catDeleted,false);};
    row.appendChild(dot);row.appendChild(nm);row.appendChild(ch);row.appendChild(cnt);
    row.appendChild(use);row.appendChild(del);
    cl2.appendChild(row);
  });
  updatePoolCnt();
}
function updatePoolCnt(){
  var n=catCount(S.pool);
  setTxt("poolCnt",n+" "+L.catWords);
  var d=$("poolDot");if(d)d.style.background=S.pool==="all"?"#8a5320":(isFixed(S.pool)?"#c2451a":catHue(S.pool));
}
function createCat(){
  var v=$("catName").value.trim();
  if(!v)return;
  for(var i=0;i<cats.length;i++)if(cats[i].name.toLowerCase()===v.toLowerCase()){toast(L.catDup,"bad");return;}
  var ch=$("catChar").value.replace(/[^\u0430-\u044f\u0451]/gi,"").slice(0,2).toLowerCase();
  var id="c"+Date.now().toString(36)+Math.floor(Math.random()*900+100);
  cats.push({id:id,name:v,ch:ch,hue:HUES[cats.length%HUES.length]});
  saveCats();
  $("catName").value="";$("catChar").value="";
  $("catAdd").classList.add("hide");
  filter=id;
  renderCats();renderWords();
  toast(L.catAdded,false);
}

/* ---------- words ---------- */
function showWord(){
  if(!G.word)return;
  $("wPos").textContent=L["pos"+G.word.pos.charAt(0).toUpperCase()+G.word.pos.slice(1)]||L.posOther;
  $("wWord").innerHTML=hiWord(G.word.w);
  $("wSyl").textContent=S.syl?syl(G.word.w):"";
}
function nextWord(){
  if(!words.length){words=[{w:BASE_WORDS[0],pos:"start",cat:"",n:0}];saveWords();}
  var pool=poolList(S.pool),fell=false;
  if(!pool.length){pool=words;fell=true;}
  var sorted=pool.slice().sort(function(a,b){return a.n-b.n;});
  var head=sorted.slice(0,Math.max(3,Math.ceil(sorted.length*.5)));
  var p=head[ri(0,head.length-1)];
  if(p.w===G.last&&head.length>1)p=head[(head.indexOf(p)+1)%head.length];
  G.word=p;G.last=p.w;Vosk.fails=0;
  showWord();updatePoolCnt();
  if(fell)toast(L.catEmpty,"bad");
  measure();layout();}
function renderWords(){var b=$("wList");if(!b)return;
  var list=words.map(function(w,i){return {w:w,i:i};}).filter(function(o){return inCat(o.w,filter);});
  if(!list.length){b.innerHTML='<div class="empty">'+esc(L.noWords)+"</div>";return;}
  b.innerHTML="";list.forEach(function(o){
    var r=document.createElement("div");r.className="wr";
    var w=document.createElement("div");w.className="ww";w.innerHTML=hiWord(o.w.w);
    var t=document.createElement("span");t.className="tg";
    t.textContent=L["short"+o.w.pos.charAt(0).toUpperCase()+o.w.pos.slice(1)]||L.shortOther;
    var sel=document.createElement("select");
    var o0=document.createElement("option");o0.value="";o0.textContent=L.noCat;sel.appendChild(o0);
    cats.forEach(function(c){var op=document.createElement("option");op.value=c.id;op.textContent=c.name;sel.appendChild(op);});
    sel.value=o.w.cat||"";
    sel.onchange=function(){o.w.cat=sel.value;saveWords();renderCats();renderWords();};
    var c=document.createElement("span");c.className="cn";c.textContent="\u00d7"+(o.w.n|0);
    var d=document.createElement("button");d.className="ib dl";d.textContent="\u2715";
    d.onclick=function(){words.splice(o.i,1);if(!words.length)words=[{w:BASE_WORDS[0],pos:"start",cat:"",n:0}];
      saveWords();renderCats();renderWords();nextWord();};
    r.appendChild(w);r.appendChild(t);r.appendChild(sel);r.appendChild(c);r.appendChild(d);b.appendChild(r);});}
function renderSound(){var b=$("sList");if(!b)return;b.innerHTML="";
  Files.list.forEach(function(it){
    var has=!!Files.ok[it[0]];
    var r=document.createElement("div");r.className="wr";r.style.opacity=has?"1":".62";
    var n=document.createElement("div");n.className="ww";n.style.fontSize="12px";
    var label=L[it[2]];
    if(it[0].indexOf("help_")===0||it[0].indexOf("free_")===0)label+=" \u00b7 "+FN[it[0].split("_")[1]];
    n.innerHTML=esc(label)+'<span style="display:block;font-size:10px;color:#8ea6c8;font-weight:700">'+
      esc(Files.src[it[0]]||it[1][0])+"</span>";
    var t=document.createElement("span");t.className="tg"+(has?" have":"");t.textContent=has?L.file:L.synth;
    var p=document.createElement("button");p.className="ib";p.textContent=L.play;
    p.onclick=function(){Snd.init();Snd.resume();
      if(!Files.play(it[0],null,"force")){
        if(it[0]==="win")Snd.win();else if(it[0].indexOf("free_")===0)Snd.rescue();
        else if(it[0]==="success")Snd.full();else Snd.word();}};
    r.appendChild(n);r.appendChild(t);r.appendChild(p);b.appendChild(r);});}

/* ---------- flow ---------- */
function acceptWord(){
  if(G.phase!=="play"||G.cool>0||!G.word)return;
  G.cool=.9;G.word.n=(G.word.n|0)+1;saveWords();G.words++;
  var before=G.fuel;G.fuel=cl(G.fuel+S.refuel,0,100);
  var full=G.fuel>=99.5&&before<99.5,d=Math.round(G.fuel-before);
  if(full){G.fulls++;Files.fullSfx();toast(L.fullTank+G.word.w+L.wellDone,"full");G.shake=Math.max(G.shake,9);
    for(var i=0;i<60;i++)G.spark.push({x:LO.mx,y:LO.my,vx:rn(-230,230),vy:rn(-300,-60),
      life:rn(.7,1.5),max:1.5,c:["#ffd23f","#ff8a1f","#68ffc4","#3fe0ff","#ff45c8"][ri(0,4)],r:rn(2,6)});}
  else{Files.wordSfx();toast(L.accepted+G.word.w+"  +"+d+"%","fire");
    for(var j=0;j<24;j++)G.spark.push({x:LO.mx,y:LO.my,vx:rn(-150,150),vy:rn(-200,-40),
      life:rn(.5,1.1),max:1.1,c:j%3?"#ffd23f":"#ff8a1f",r:rn(2,5)});
    G.shake=Math.max(G.shake,5);}
  setLine(G.word.w+" \u2714","ok",L.tagOk);
  setTimeout(function(){if(G.phase==="play"){nextWord();setLine("\u2014","",L.tagIdle);hint();}},820);
  renderWords();renderCats();hint();}
function announce(){Files.help(KINDS[Math.min(G.level,KINDS.length-1)]);}
function rescue(){
  if(G.phase!=="play")return;
  G.phase="rescue";G.rescueT=0;G.firing=false;Snd.fire(false,0);G.ice=0;G.melt=1;
  Listen.end();
  var k=KINDS[G.level];Files.free(k);G.shake=8;
  G.runner={kind:k,x:LO.ix,y:LO.iy,s0:LO.ih*.60,s:112*LO.s,t:0,stage:0,dust:0};
  for(var i=0;i<36;i++)G.drips.push({x:LO.ix+rn(-LO.iw*.45,LO.iw*.45),y:LO.iy+rn(-30,50),
    vx:rn(-90,90),vy:rn(-170,-40),r:rn(3,9)*LO.is,life:2.4,max:2.4});
  for(var j=0;j<14;j++)G.hearts.push({x:LO.ix+rn(-50,50),y:LO.iy+rn(-50,20),vy:rn(-95,-40),
    vx:rn(-30,30),life:rn(1,1.9),max:1.9,s:rn(9,18)*LO.s});
  toast(FN[k]+(k==="girl"?L.freedF:L.freed),false);hint();}
function nextLevel(){
  if(G.phase!=="rescue")return;
  G.level++;G.puddle=cl(G.puddle+.22,0,1);G.runner=null;queueState();
  if(G.level>=KINDS.length){win();return;}
  G.iceMax=iceHP(G.level);G.ice=G.iceMax;G.melt=0;G.dripAcc=0;makeCols();
  G.phase="play";announce();hint();}
function win(){
  G.phase="win";G.winT=0;G.melt=1;G.ice=0;Listen.end();Files.winSfx();
  for(var i=0;i<80;i++)G.spark.push({x:rn(0,W),y:H+rn(0,50),vx:rn(-60,60),vy:rn(-320,-150),
    life:rn(1.4,2.6),max:2.6,c:["#ffd23f","#ff8a1f","#ff45c8","#68ffc4","#3fe0ff"][ri(0,4)],r:rn(2,6)});
  hint();
  var st=$("winStars");st.innerHTML="";
  KINDS.forEach(function(k,i){var d=document.createElement("div");d.className="star";
    d.style.animationDelay=(i*.09)+"s";var im=document.createElement("img");im.src=TH[k];im.alt=FN[k];
    d.appendChild(im);st.appendChild(d);});
  $("stW").textContent=G.words;
  var s=Math.floor(G.elapsed);$("stT").textContent=Math.floor(s/60)+":"+String(s%60).padStart(2,"0");
  $("stF").textContent=G.fulls;
  setTimeout(function(){$("winVeil").classList.add("show");},760);}
function queueBuild(){var q=$("queue");q.innerHTML="<h4>"+esc(L.save)+"</h4>";
  KINDS.forEach(function(k,i){var d=document.createElement("div");d.className="chip frozen";d.id="chip"+i;
    d.title=FN[k];var im=document.createElement("img");im.src=TH[k];im.alt=FN[k];d.appendChild(im);q.appendChild(d);});}
function queueState(){KINDS.forEach(function(k,i){var c=$("chip"+i);if(!c)return;
  c.className="chip "+(i<G.level?"free":(i===G.level?"active frozen":"frozen"));});}
function startGame(mic){
  $("startVeil").classList.remove("show");$("winVeil").classList.remove("show");
  Snd.init();Snd.resume();Snd.vol();
  G.phase="play";G.level=0;G.fuel=100;G.words=0;G.fulls=0;G.t0=performance.now();G.elapsed=0;
  G.melt=0;G.puddle=0;G.runner=null;G.cool=0;G.shake=0;G.dripAcc=0;G.firing=false;G.hold=false;
  G.fire.length=0;G.drips.length=0;G.ripples.length=0;G.hearts.length=0;G.steam.length=0;G.spark.length=0;G.dust.length=0;
  G.iceMax=iceHP(0);G.ice=G.iceMax;makeCols();
  Listen.mode=null;Listen.tap=false;Vosk.rec=false;Vosk.fails=0;Mic.gate=false;Mic.above=0;
  G.useMic=false;
  nextWord();queueBuild();queueState();setLine("\u2014","",L.tagIdle);showManual();hint();
  if(mic){Mic.start().then(function(ok){
    G.useMic=ok;$("micBtn").className="tb "+(ok?"on":"off");
    if(ok){toast(L.micOn,false);Vosk.connect();}else toast(L.micDenied,"bad");
    showManual();hint();});}
  else $("micBtn").className="tb off";
  announce();}

/* ---------- drawing ---------- */
function aurora(t){ctx.save();ctx.globalCompositeOperation="lighter";
  var cs=[["rgba(63,224,255,","0.16"],["rgba(104,255,196,","0.13"],["rgba(255,69,200,","0.10"]];
  for(var k=0;k<3;k++){var base=H*(.15+k*.075),amp=25+k*12;
    var g=ctx.createLinearGradient(0,base-70,0,base+90);
    g.addColorStop(0,cs[k][0]+"0)");g.addColorStop(.45,cs[k][0]+cs[k][1]+")");g.addColorStop(1,cs[k][0]+"0)");
    ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-20,base+90);
    for(var x=-20;x<=W+20;x+=26)ctx.lineTo(x,base+Math.sin(x*.006+t*.00035+k*1.7)*amp);
    ctx.lineTo(W+20,base+90);ctx.closePath();ctx.fill();}
  ctx.restore();}
function dragonEye(cx,cy,s,lid){
  ctx.fillStyle="#fff8ec";ctx.beginPath();ctx.ellipse(cx,cy,12*s,12.4*s,0,0,TAU);ctx.fill();
  var g=ctx.createRadialGradient(cx+2*s,cy-1*s,1,cx+2*s,cy+1*s,8.6*s);
  g.addColorStop(0,"#ffe27a");g.addColorStop(.55,"#ff9f2e");g.addColorStop(1,"#c2451a");
  ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx+2*s,cy+.4*s,8.4*s,0,TAU);ctx.fill();
  ctx.fillStyle="#160d1f";ctx.beginPath();ctx.ellipse(cx+2.6*s,cy+1*s,4.4*s,4.9*s,0,0,TAU);ctx.fill();
  ctx.fillStyle="rgba(255,255,255,.97)";ctx.beginPath();ctx.arc(cx+5.4*s,cy-4.2*s,2.9*s,0,TAU);ctx.fill();
  if(lid>.02){ctx.save();ctx.beginPath();ctx.ellipse(cx,cy,12.4*s,12.8*s,0,0,TAU);ctx.clip();
    ctx.fillStyle="#f08a2a";ctx.fillRect(cx-13*s,cy-13.4*s,26*s,26*s*lid);ctx.restore();}}
function dragon(t){
  var s=LO.ds,x=LO.dx,y=LO.dy,f=G.firing,tired=G.fuel<=.5&&!f;
  var br=Math.sin(t*1.9)*3*s,wing=Math.sin(t*(f?11:3.1))*(f?.5:.26);
  ctx.save();ctx.translate(x,y+br+(tired?3*s:0));
  ctx.fillStyle="rgba(3,8,20,.45)";ctx.beginPath();ctx.ellipse(0,90*s,92*s,15*s,0,0,TAU);ctx.fill();
  ctx.strokeStyle="#e0561d";ctx.lineWidth=18*s;ctx.lineCap="round";
  ctx.beginPath();ctx.moveTo(-34*s,40*s);
  ctx.quadraticCurveTo(-104*s,54*s+Math.sin(t*2.3)*10*s,-122*s,12*s+Math.sin(t*2.3)*14*s);ctx.stroke();
  var tx=-122*s,ty=12*s+Math.sin(t*2.3)*14*s;
  ctx.fillStyle="#ffd23f";ctx.beginPath();ctx.moveTo(tx,ty-14*s);ctx.lineTo(tx-22*s,ty);ctx.lineTo(tx,ty+14*s);ctx.closePath();ctx.fill();
  ctx.save();ctx.translate(-6*s,-24*s);ctx.rotate(-.5+wing*.7);
  var w2=ctx.createLinearGradient(0,0,-70*s,-60*s);w2.addColorStop(0,"#c2352a");w2.addColorStop(1,"#8a1f4a");
  ctx.fillStyle=w2;ctx.beginPath();ctx.moveTo(0,0);
  ctx.quadraticCurveTo(-58*s,-72*s,-98*s,-30*s);ctx.quadraticCurveTo(-58*s,-14*s,0,10*s);ctx.closePath();ctx.fill();ctx.restore();
  limb(ctx,-24*s,52*s,-28*s,80*s,24*s,"#d9501c");limb(ctx,26*s,52*s,30*s,80*s,24*s,"#d9501c");
  paw(ctx,-30*s,84*s,20*s,11*s,"#e0561d");paw(ctx,32*s,84*s,20*s,11*s,"#e0561d");
  var bgd=ctx.createLinearGradient(-50*s,-60*s,50*s,70*s);
  bgd.addColorStop(0,"#ffb03a");bgd.addColorStop(.5,"#ff7a1f");bgd.addColorStop(1,"#e0431c");
  ctx.fillStyle=bgd;ctx.beginPath();ctx.ellipse(0,26*s,56*s,60*s,0,0,TAU);ctx.fill();
  ctx.fillStyle="#ffe0a8";ctx.beginPath();ctx.ellipse(6*s,38*s,35*s,42*s,0,0,TAU);ctx.fill();
  ctx.fillStyle="#ffd23f";
  for(var k=0;k<5;k++){var px=(-30+k*13)*s,py=(-24-Math.sin(k*.8)*10)*s;
    ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(px+5*s,py-16*s);ctx.lineTo(px+11*s,py+2*s);ctx.closePath();ctx.fill();}
  ctx.save();ctx.translate(2*s,-28*s);ctx.rotate(-.28+wing);
  var wg=ctx.createLinearGradient(0,0,-70*s,-80*s);
  wg.addColorStop(0,"#ff8a1f");wg.addColorStop(.6,"#ff3b2f");wg.addColorStop(1,"#ff45c8");
  ctx.fillStyle=wg;ctx.beginPath();ctx.moveTo(0,0);
  ctx.quadraticCurveTo(-46*s,-94*s,-106*s,-52*s);ctx.quadraticCurveTo(-56*s,-18*s,0,14*s);ctx.closePath();ctx.fill();
  ctx.restore();
  ctx.fillStyle=bgd;ctx.beginPath();ctx.moveTo(18*s,-10*s);
  ctx.quadraticCurveTo(52*s,-30*s,58*s,-54*s);ctx.lineTo(84*s,-42*s);
  ctx.quadraticCurveTo(58*s,-6*s,32*s,16*s);ctx.closePath();ctx.fill();
  ctx.save();ctx.translate(66*s,-58*s);ctx.rotate(f?-.11:(tired?.07:Math.sin(t*1.5)*.04));
  var hg=ctx.createLinearGradient(-24*s,-24*s,34*s,20*s);
  hg.addColorStop(0,"#ffb03a");hg.addColorStop(1,"#ff6a1c");
  ctx.fillStyle=hg;ctx.beginPath();ctx.ellipse(0,0,33*s,26*s,0,0,TAU);ctx.fill();
  ctx.beginPath();ctx.ellipse(25*s,6*s,21*s,15*s,.12,0,TAU);ctx.fill();
  ctx.fillStyle="#ffe0a8";ctx.beginPath();ctx.ellipse(27*s,11*s,17*s,9*s,.12,0,TAU);ctx.fill();
  ctx.fillStyle="#ffd23f";
  ctx.beginPath();ctx.moveTo(-10*s,-20*s);ctx.lineTo(-21*s,-46*s);ctx.lineTo(-2*s,-24*s);ctx.closePath();ctx.fill();
  ctx.beginPath();ctx.moveTo(6*s,-22*s);ctx.lineTo(2*s,-46*s);ctx.lineTo(17*s,-24*s);ctx.closePath();ctx.fill();
  dragonEye(6*s,-7*s,s,G.blink>0?.94:(tired?.3:.05));
  if(f){ctx.fillStyle="#5c1206";ctx.beginPath();ctx.ellipse(35*s,12*s,16*s,11*s,.1,0,TAU);ctx.fill();
    var mg=ctx.createRadialGradient(39*s,12*s,1,39*s,12*s,17*s);
    mg.addColorStop(0,"#fff4e6");mg.addColorStop(.4,"#ffd23f");mg.addColorStop(1,"rgba(255,59,47,0)");
    ctx.fillStyle=mg;ctx.beginPath();ctx.arc(39*s,12*s,17*s,0,TAU);ctx.fill();}
  else{ctx.strokeStyle="#a8331a";ctx.lineWidth=2.6*s;ctx.beginPath();
    ctx.arc(31*s,7*s,9*s,.1*Math.PI,.75*Math.PI);ctx.stroke();}
  ctx.restore();ctx.restore();}
function puddle(){
  var a=cl(Math.max(G.puddle,G.melt*.9),0,1);if(a<=.01)return;
  var w=LO.iw*(.42+a*.95),h=(7+a*15)*LO.is,x=LO.ix,y=LO.py;
  var g=ctx.createRadialGradient(x,y,2,x,y,w);
  g.addColorStop(0,"rgba(104,255,196,"+(.15+a*.2)+")");
  g.addColorStop(.6,"rgba(63,224,255,"+(.14+a*.22)+")");g.addColorStop(1,"rgba(41,98,180,0)");
  ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(x,y,w,h,0,0,TAU);ctx.fill();
  G.ripples.forEach(function(r){var al=cl(r.life/r.max,0,1)*.5;
    ctx.strokeStyle="rgba(199,242,255,"+al+")";ctx.lineWidth=1.5*LO.is;
    ctx.beginPath();ctx.ellipse(r.x,r.y,r.r*2.2,r.r*.7,0,0,TAU);ctx.stroke();});}
function iceEdges(){
  var m=cl(G.melt,0,1),h0=LO.ih,w0=LO.iw,n=G.cols.length||40,sh=1-m*.24;
  var tops=[],bots=[],now=performance.now();
  for(var i=0;i<n;i++){var c=G.cols[i]||{top:1,bot:.1,p:0,w:.7},u=i/(n-1);
    var x=(u-.5)*w0*sh;
    var wob=Math.sin(now/620+c.p)*1.6*LO.is*(.3+m);
    var ty=-h0/2+h0*1.28*m*c.top*(.6+c.w*.4)+wob;
    var by=h0/2-h0*.1*m*c.bot;
    if(ty>by)ty=by;
    tops.push({x:x,y:ty});bots.push({x:x,y:by});}
  return{t:tops,b:bots};}
function ice(t){
  if(G.phase==="win")return;
  var m=cl(G.melt,0,1),x=LO.ix,y=LO.iy;
  var gl=ctx.createRadialGradient(x,y,10,x,y,LO.iw*1.35);
  gl.addColorStop(0,"rgba(63,224,255,"+(.18+m*.18)+")");gl.addColorStop(1,"rgba(63,224,255,0)");
  ctx.fillStyle=gl;ctx.beginPath();ctx.arc(x,y,LO.iw*1.35,0,TAU);ctx.fill();
  if(G.phase==="play"){
    var fs=LO.ih*.60,fy=y+LO.ih*.05;
    ctx.save();ctx.translate(x,fy);drawFriend(ctx,KINDS[Math.min(G.level,KINDS.length-1)],fs,0,false,0);ctx.restore();
    var veil=.30*(1-m);
    if(veil>.01){ctx.fillStyle="rgba(150,225,255,"+veil+")";
      ctx.fillRect(x-fs*.48,fy-fs*.62,fs*.98,fs*1.16);}
  }
  if(m>=.999)return;
  var e=iceEdges(),tex=Math.pow(1-m,1.35);
  ctx.save();ctx.translate(x,y);
  function path(){ctx.beginPath();ctx.moveTo(e.t[0].x,e.t[0].y);var i,a,b;
    for(i=0;i<e.t.length-1;i++){a=e.t[i];b=e.t[i+1];ctx.quadraticCurveTo(a.x,a.y,(a.x+b.x)/2,(a.y+b.y)/2);}
    ctx.lineTo(e.t[e.t.length-1].x,e.t[e.t.length-1].y);
    ctx.lineTo(e.b[e.b.length-1].x,e.b[e.b.length-1].y);
    for(i=e.b.length-1;i>0;i--){a=e.b[i];b=e.b[i-1];ctx.quadraticCurveTo(a.x,a.y,(a.x+b.x)/2,(a.y+b.y)/2);}
    ctx.lineTo(e.b[0].x,e.b[0].y);ctx.closePath();}
  ctx.save();path();ctx.clip();
  var tn=ctx.createLinearGradient(-LO.iw/2,-LO.ih/2,LO.iw/2,LO.ih/2);
  tn.addColorStop(0,"rgba(96,226,255,"+(.40*tex+.05)+")");
  tn.addColorStop(.5,"rgba(199,242,255,"+(.20*tex+.03)+")");
  tn.addColorStop(1,"rgba(52,116,196,"+(.42*tex+.06)+")");
  ctx.fillStyle=tn;ctx.fillRect(-LO.iw,-LO.ih,LO.iw*2,LO.ih*2);
  ctx.globalAlpha=.3*tex;ctx.fillStyle="#fff";
  ctx.beginPath();ctx.moveTo(-LO.iw/2,-LO.ih/2);ctx.lineTo(-LO.iw*.08,-LO.ih/2);ctx.lineTo(-LO.iw/2,LO.ih*.2);ctx.closePath();ctx.fill();
  ctx.globalAlpha=1;
  if(G.firing){ctx.fillStyle="rgba(255,170,60,"+(.26+m*.1)+")";ctx.fillRect(-LO.iw,-LO.ih,LO.iw*2,LO.ih*2);}
  ctx.restore();
  path();ctx.strokeStyle="rgba(210,246,255,"+(.5+m*.4)+")";ctx.lineWidth=(3.2-m*1.4)*LO.is;ctx.stroke();
  ctx.restore();
  var bw=LO.iw*.95,bh=8*LO.is,bx=x-bw/2,by=y-LO.ih*.5-26*LO.is;
  ctx.fillStyle="rgba(4,7,15,.72)";ctx.fillRect(bx,by,bw,bh);
  ctx.fillStyle="#3fe0ff";ctx.fillRect(bx,by,Math.max(0,bw*(1-m)),bh);
  ctx.fillStyle="#c7f2ff";ctx.font="800 "+(11*LO.is)+"px Nunito,sans-serif";ctx.textAlign="center";
  ctx.fillText(L.meltLabel+Math.round(m*100)+"%",x,by-6*LO.is);}
function drawParts(){
  G.drips.forEach(function(d){var a=cl(d.life/d.max,0,1);
    ctx.fillStyle="rgba(63,224,255,"+(.9*a)+")";
    ctx.beginPath();ctx.ellipse(d.x,d.y,d.r*.7,d.r,0,0,TAU);ctx.fill();});
  ctx.save();ctx.globalCompositeOperation="lighter";
  G.fire.forEach(function(p){var a=cl(p.life/p.max,0,1);
    var col=p.h<.3?"255,244,230":(p.h<.6?"255,210,63":(p.h<.85?"255,138,31":"255,59,47"));
    var g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r);
    g.addColorStop(0,"rgba("+col+","+(a*.9)+")");g.addColorStop(1,"rgba(255,59,47,0)");
    ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();});
  G.spark.forEach(function(p){ctx.fillStyle=p.c;ctx.globalAlpha=cl(p.life/p.max,0,1);
    ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();});
  ctx.globalAlpha=1;ctx.restore();
  G.hearts.forEach(function(p){ctx.save();ctx.translate(p.x,p.y);ctx.scale(p.s/16,p.s/16);
    ctx.globalAlpha=cl(p.life/p.max,0,1);ctx.fillStyle="#ff45c8";ctx.beginPath();
    ctx.moveTo(0,6);ctx.bezierCurveTo(-12,-4,-8,-14,0,-7);ctx.bezierCurveTo(8,-14,12,-4,0,6);ctx.fill();ctx.restore();});
  ctx.globalAlpha=1;}
function render(t){
  ctx.setTransform(DPR,0,0,DPR,0,0);
  if(G.shake>.2)ctx.translate(rn(-G.shake,G.shake),rn(-G.shake,G.shake));
  if(bg)ctx.drawImage(bg,0,0,W,H);
  aurora(t);
  ctx.fillStyle="rgba(199,242,255,.5)";
  G.snow.forEach(function(p){if(p.f){ctx.beginPath();ctx.arc(p.x,p.y,p.r*.7,0,TAU);ctx.fill();}});
  puddle();ice(t);dragon(t);
  if(G.runner){var R=G.runner;
    ctx.save();ctx.translate(R.x,R.y);drawFriend(ctx,R.kind,R.s,t,false,R.stage?1:0);ctx.restore();}
  drawParts();
  ctx.fillStyle="rgba(255,255,255,.85)";
  G.snow.forEach(function(p){if(!p.f){ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,TAU);ctx.fill();}});
  var v=ctx.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.78);
  v.addColorStop(0,"rgba(0,0,0,0)");v.addColorStop(1,"rgba(2,5,14,.62)");
  ctx.fillStyle=v;ctx.fillRect(0,0,W,H);
  ctx.setTransform(DPR,0,0,DPR,0,0);}
var wv=$("wave").getContext("2d");
function wave(){var c=wv,w=116,h=60;c.fillStyle="#040b1a";c.fillRect(0,0,w,h);
  c.strokeStyle=Vosk.rec?"#ff45c8":(Mic.gate?"#ffd23f":"#3fe0ff");c.lineWidth=2;c.beginPath();
  if(Mic.on&&Mic.td){var n=Mic.td.length,st=Math.floor(n/w);
    for(var x=0;x<w;x++){var v=(Mic.td[x*st]-128)/128,y=h/2+v*h*.46;if(x===0)c.moveTo(x,y);else c.lineTo(x,y);}}
  else{c.moveTo(0,h/2);c.lineTo(w,h/2);}
  c.stroke();
  var th=Mic.th();
  c.fillStyle=Mic.gate?"rgba(255,210,63,.22)":"rgba(104,255,196,.12)";
  c.fillRect(0,h-Math.max(2,Mic.score*h),w,Math.max(2,Mic.score*h));
  c.strokeStyle="rgba(255,244,230,.5)";c.lineWidth=1;
  c.beginPath();c.moveTo(0,h-th*h);c.lineTo(w,h-th*h);c.stroke();}
function put(i,v){setTxt(i,v);}
function sty(i,p,v){var k=i+p;if(HC[k]!==v){HC[k]=v;$(i).style[p]=v;}}
function cls(i,v){var k="c"+i;if(HC[k]!==v){HC[k]=v;$(i).className=v;}}
function hud(){
  var f=Math.round(G.fuel),m=Math.round(cl(G.melt,0,1)*100);
  put("fuelNum",f+"%");sty("fuelFill","width",f+"%");
  cls("fuelFill",f>=99.5?"max":(f<=20?"low":""));cls("gFuel","g"+(f>=99.5?" full":""));
  put("meltNum",m+"%");sty("meltFill","width",m+"%");
  put("micNum",String(Math.round(Mic.level*100)));sty("micFill","width",(Mic.level*100)+"%");
  var sc=Math.round(Mic.score*100);
  sty("trillFill","width",sc+"%");sty("trillGate","left",(Mic.th()*100)+"%");
  var tl=!Mic.on?L.off:(Vosk.rec?L.paused:(Mic.gate?"\u0420\u0420\u0420!":(Mic.score>.1?Math.round(Mic.freq)+" \u0413\u0446":(Mic.level>.08?L.vowel:L.silence))));
  put("trillNum",tl);
  cls("gTrill","g"+(Mic.gate?" hot":(Vosk.rec?" mute":"")));
  cls("dock","dock"+(Vosk.rec?" rec":(G.fuel<=.6&&G.phase==="play"?" hungry":"")));
  cls("roarBtn","bb"+(G.hold?" held":"")+(Vosk.rec?" paused":""));
  $("roarBtn").classList.toggle("hide",G.useMic&&!S.assist);
  var sb=$("sayBtn");
  if(Vosk.rec){if(HC.say!=="rec"){HC.say="rec";sb.textContent=L.saying;sb.classList.add("rec");}}
  else if(HC.say!=="idle"){HC.say="idle";sb.textContent=L.say;sb.classList.remove("rec");}
  sb.classList.toggle("need",G.fuel<=.6&&G.phase==="play"&&!Vosk.rec);
  put("lState",!Mic.on?L.listenIdle:(Vosk.rec?(Listen.mode==="auto"?L.listenAuto:L.listenRec):(Vosk.ready?L.listenVosk:L.listenWait)));
  if(!Vosk.rec)$("dot").className="dot"+(Mic.on?" live":"");
  if($("cabVeil").classList.contains("show")){
    put("calFreq",String(Math.round(Mic.freq)));
    put("calDepth",Math.round(cl(Mic.depth,0,1.5)*100)+"%");
    put("calScore",sc+"%");
    cls("calF","cal"+(Mic.freq>=15&&Mic.freq<=42&&Mic.score>.1?" hit":""));
    cls("calD","cal"+(Mic.depth>=.22?" hit":""));
    cls("calS","cal"+(Mic.gate?" hit":""));}
  showManual();}

/* ---------- loop ---------- */
function emitFire(dt){
  var tx=LO.ix-LO.iw*.38,ty=LO.iy-LO.ih*.12+G.melt*LO.ih*.35;
  var dx=tx-LO.mx,dy=ty-LO.my,dist=Math.max(60,Math.hypot(dx,dy));
  var n=Math.min(10,Math.ceil(dt*260));
  for(var i=0;i<n;i++){var life=rn(.34,.5),sp=dist/life*rn(.95,1.12),a=Math.atan2(dy,dx)+rn(-.1,.1);
    G.fire.push({x:LO.mx,y:LO.my,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,life:life,max:life,r:rn(7,15)*LO.s,h:rn(0,1)});}
  if(G.fire.length>300)G.fire.splice(0,G.fire.length-300);}
function spawnDrip(){var e=iceEdges();if(!e.b.length)return;
  var i=ri(0,e.b.length-1);if(e.t[i].y>=e.b[i].y-1)return;
  G.drips.push({x:LO.ix+e.b[i].x,y:LO.iy+e.b[i].y,vx:rn(-10,10),vy:rn(8,34),
    r:rn(2.4,6)*LO.is*(.6+G.melt*.7),life:2.6,max:2.6});}
function update(dt){
  Mic.update(dt);
  G.cool=Math.max(0,G.cool-dt);
  G.blinkT-=dt;if(G.blinkT<=0){G.blink=.12;G.blinkT=rn(2.4,5.5);}
  G.blink=Math.max(0,G.blink-dt);
  G.shake=Math.max(0,G.shake-dt*26);
  var want=G.hold||(G.useMic&&Mic.gate&&!Vosk.rec);
  var f=G.phase==="play"&&G.fuel>.4&&want;
  if(f!==G.firing){G.firing=f;Snd.fire(f,1);hint();}
  if(G.phase==="play"&&G.useMic&&Mic.on&&G.fuel<=.6&&!G.firing&&!Vosk.rec&&
     !$("cabVeil").classList.contains("show"))Listen.auto();
  if(G.phase==="play"){
    G.elapsed=(performance.now()-G.t0)/1000;
    if(f){
      G.fuel=Math.max(0,G.fuel-S.drain*dt);
      G.ice=Math.max(0,G.ice-S.power*dt);
      G.melt=cl(1-G.ice/G.iceMax,0,1);
      emitFire(dt);
      G.dripAcc+=dt*(2.2+G.melt*11);
      while(G.dripAcc>1){G.dripAcc-=1;spawnDrip();}
      if(Math.random()<dt*(2+G.melt*4))Snd.drip();
      if(G.ice<=0)rescue();
    }else if(want&&G.fuel<=.4&&Math.random()<dt*1.2)Snd.empty();
  }else if(G.phase==="rescue"){
    G.rescueT+=dt;G.melt=cl(G.melt+dt*2.6,0,1);
    var R=G.runner;
    if(R){R.t+=dt;
      if(!R.stage){var k=cl(R.t/.5,0,1),e=1-Math.pow(1-k,3);
        R.s=lp(R.s0,112*LO.s,e);R.x=LO.ix;
        R.y=lp(LO.iy,LO.ry,e)-Math.sin(k*Math.PI)*24*LO.s;
        if(k>=1){R.stage=1;R.t=0;}}
      else{R.y=LO.ry;R.x-=S.run*LO.s*dt;if(R.x<-140*LO.s)nextLevel();}}
    else nextLevel();
    if(G.phase==="rescue"&&G.rescueT>12)nextLevel();
  }else if(G.phase==="win"){G.winT+=dt;}
  var i,p;
  for(i=G.fire.length-1;i>=0;i--){p=G.fire[i];p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy-=40*dt;p.r+=22*dt;if(p.life<=0)G.fire.splice(i,1);}
  for(i=G.drips.length-1;i>=0;i--){p=G.drips[i];p.life-=dt;p.vy+=700*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;
    if(p.y>=LO.py){G.ripples.push({x:p.x,y:LO.py,r:p.r*1.2,life:.6,max:.6});G.drips.splice(i,1);continue;}
    if(p.life<=0)G.drips.splice(i,1);}
  for(i=G.ripples.length-1;i>=0;i--){p=G.ripples[i];p.life-=dt;p.r+=44*dt;if(p.life<=0)G.ripples.splice(i,1);}
  for(i=G.hearts.length-1;i>=0;i--){p=G.hearts[i];p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=26*dt;if(p.life<=0)G.hearts.splice(i,1);}
  for(i=G.spark.length-1;i>=0;i--){p=G.spark[i];p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=180*dt;if(p.life<=0)G.spark.splice(i,1);}
  G.snow.forEach(function(s){s.y+=s.v*dt*(s.f?.55:1);s.x+=(s.d+Math.sin(s.p+performance.now()/1400)*10)*dt;
    if(s.y>H+6){s.y=-6;s.x=rn(0,W);}if(s.x<-8)s.x=W+8;if(s.x>W+8)s.x=-8;});
  hud();wave();}
var last=performance.now(),frameErr=0;
function frame(now){var dt=Math.min(.05,(now-last)/1000);last=now;
  try{update(dt);}catch(e){if(frameErr<3){frameErr++;console.error("[update]",e);}}
  try{render(now/1000);}catch(e){if(frameErr<3){frameErr++;console.error("[render]",e);}}
  requestAnimationFrame(frame);}

/* ---------- controls ---------- */
function hold(el,on,off){
  el.addEventListener("pointerdown",function(e){
    if(e.pointerType==="mouse"&&e.button!==0)return;
    e.preventDefault();try{el.setPointerCapture(e.pointerId);}catch(x){}on();});
  el.addEventListener("pointerup",function(e){e.preventDefault();off();});
  el.addEventListener("pointercancel",off);el.addEventListener("pointerleave",off);}
function fireOn(){if(G.phase!=="play")return;G.hold=true;Snd.resume();}
function fireOff(){G.hold=false;}
hold(cvs,fireOn,fireOff);
hold($("roarBtn"),fireOn,fireOff);
hold($("sayBtn"),function(){if(G.phase!=="play")return;G.hold=false;Listen.begin("manual");},
  function(){if(Listen.mode==="manual")Listen.end();});
$("okBtn").onclick=function(){logHeard(G.word?G.word.w:"\u2014",G.word?G.word.w:"",true,L.manualTag);
  var wasAuto=Listen.mode==="auto";acceptWord();if(wasAuto)Listen.end();};
$("soundBtn").onclick=function(){S.sound=!S.sound;saveSet();Snd.init();Snd.resume();Snd.vol();Files.release();
  this.innerHTML=S.sound?"&#128266;":"&#128263;";this.className="tb "+(S.sound?"on":"off");};
$("micBtn").onclick=function(){var b=this;
  if(Mic.on){Mic.stop();Listen.end();G.useMic=false;b.className="tb off";hint();toast(L.micOff,"bad");return;}
  Mic.start().then(function(ok){G.useMic=ok;b.className="tb "+(ok?"on":"off");
    if(ok){Vosk.connect();toast(L.micOn,false);}else toast(L.micDenied,"bad");hint();});};
$("restartBtn").onclick=function(){Snd.resume();startGame(G.useMic);toast(L.againToast,"fire");};
$("startMic").onclick=function(){startGame(true);};
$("startNo").onclick=function(){startGame(false);};
$("againBtn").onclick=function(){Snd.resume();startGame(G.useMic);};
$("poolSel").onchange=function(){S.pool=this.value;saveSet();updatePoolCnt();nextWord();hint();this.blur();};
$("poolSel").addEventListener("keydown",function(e){if(e.code==="Space"){e.preventDefault();e.stopPropagation();this.blur();spaceListen();}});
$("poolSel").addEventListener("pointerup",function(){var el=this;setTimeout(function(){if(document.activeElement===el)el.blur();},0);});
function openCab(){$("cabVeil").classList.add("show");renderCats();renderWords();renderSound();renderLog();syncSet();
  $("dataBox").value=JSON.stringify({cats:cats,words:words.map(function(w){return {w:w.w,pos:w.pos,cat:w.cat};})},null,1);
  G.hold=false;Listen.end();}
function closeCab(){$("cabVeil").classList.remove("show");last=performance.now();}
$("cabBtn").onclick=openCab;$("startCab").onclick=openCab;
$("winCab").onclick=function(){$("winVeil").classList.remove("show");openCab();};
Array.prototype.forEach.call(document.querySelectorAll("[data-close]"),function(b){b.onclick=closeCab;});
$("cabVeil").addEventListener("click",function(e){if(e.target===$("cabVeil"))closeCab();});
Array.prototype.forEach.call($("tabs").querySelectorAll("button"),function(b){
  b.onclick=function(){Array.prototype.forEach.call($("tabs").querySelectorAll("button"),function(x){x.classList.remove("on");});
    b.classList.add("on");
    Array.prototype.forEach.call(document.querySelectorAll(".tab"),function(t){t.classList.remove("on");});
    $("tab-"+b.dataset.tab).classList.add("on");
    if(b.dataset.tab==="sound")renderSound();};});
function addWord(){var i=$("newWord"),v=i.value.trim().replace(/\s+/g," ");if(!v)return;
  if(words.some(function(w){return w.w.toLowerCase()===v.toLowerCase();})){i.value="";toast(L.dup,"bad");return;}
  var p=$("newPos").value,c=$("newCat").value;
  words.push({w:v,pos:p==="auto"?posOf(v):p,cat:c||"",n:0});
  saveWords();i.value="";renderCats();renderWords();toast(L.added,false);}
$("addBtn").onclick=addWord;
$("newWord").addEventListener("keydown",function(e){if(e.key==="Enter")addWord();});
$("catCreate").onclick=createCat;
$("catCancel").onclick=function(){$("catAdd").classList.add("hide");$("catName").value="";$("catChar").value="";};
$("catName").addEventListener("keydown",function(e){if(e.key==="Enter")createCat();});
$("catChar").addEventListener("keydown",function(e){if(e.key==="Enter")createCat();});
$("resetWords").onclick=function(){words=BASE_WORDS.map(function(w){return {w:w,pos:posOf(w),cat:"",n:0};});
  saveWords();renderCats();renderWords();nextWord();toast(L.baseBack,false);};
$("micTest").onclick=function(){if(Mic.on){toast(L.micOn,false);return;}
  Mic.start().then(function(ok){G.useMic=ok;$("micBtn").className="tb "+(ok?"on":"off");
    if(ok){Vosk.connect();toast(L.micOn,false);}else toast(L.micDenied,"bad");hint();});};
$("reloadSnd").onclick=function(){Files.reload();toast(L.sndReload,false);};
$("copyData").onclick=function(){var b=$("dataBox");b.select();
  try{navigator.clipboard.writeText(b.value);}catch(e){try{document.execCommand("copy");}catch(x){}}
  toast(L.copied,false);};
$("loadData").onclick=function(){try{
    var o=JSON.parse($("dataBox").value),arr,cs=[];
    if(Array.isArray(o))arr=o;
    else if(o&&Array.isArray(o.words)){arr=o.words;cs=Array.isArray(o.cats)?o.cats:[];}
    else throw 0;
    var nc=[];
    cs.forEach(function(c,i){if(c&&c.name)nc.push({id:String(c.id||("c"+i)),name:String(c.name),
      ch:String(c.ch||""),hue:c.hue||HUES[i%HUES.length]});});
    var map={};nc.forEach(function(c,i){if(cs[i]&&cs[i].id)map[String(cs[i].id)]=c.id;});
    var nw=arr.filter(function(x){return x&&(typeof x==="string"||x.w);}).map(function(x){
      var w=typeof x==="string"?x:String(x.w);
      var cid=x&&x.cat?(map[String(x.cat)]||String(x.cat)):"";
      return {w:w.trim(),pos:(x&&x.pos)||posOf(w),cat:cid,n:0};}).filter(function(x){return x.w;});
    if(!nw.length)throw 0;
    cats=nc;words=nw;
    var ids={};cats.forEach(function(c){ids[c.id]=1;});
    words.forEach(function(w){if(w.cat&&!ids[w.cat])w.cat="";});
    if(S.pool!=="all"&&!isFixed(S.pool)&&!ids[S.pool])S.pool="all";
    saveCats();saveWords();saveSet();renderCats();renderWords();nextWord();toast(L.loaded,false);
  }catch(e){toast(L.badData,"bad");}};
function bindR(id,key,after){$(id).addEventListener("input",function(){S[key]=+this.value;saveSet();syncSet();if(after)after();});}
bindR("rIce","ice",function(){if(G.phase==="play"){G.iceMax=iceHP(G.level);G.ice=Math.min(G.ice,G.iceMax);G.melt=cl(1-G.ice/G.iceMax,0,1);}});
bindR("rDrain","drain",hint);bindR("rPower","power");bindR("rRefuel","refuel",hint);
bindR("rRun","run");bindR("rSens","sens");bindR("rHold","hold");
bindR("rVol","volume",function(){Snd.vol();});
bindR("rD","dscale",function(){measure();layout();bake();});
bindR("rI","iscale",function(){measure();layout();bake();});
$("selStrict").addEventListener("change",function(){S.strict=this.value;saveSet();});
$("selTrill").addEventListener("change",function(){S.trillMode=this.value;saveSet();Mic.gate=false;Mic.above=0;});
function bindSw(id,key,after){var el=$(id);
  function tg(){S[key]=!S[key];saveSet();syncSet();if(after)after();}
  el.onclick=tg;el.onkeydown=function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();tg();}};}
bindSw("swSyl","syl",function(){showWord();});
bindSw("swNeedR","needR");bindSw("swManual","manual");bindSw("swAssist","assist");
$("resetSet").onclick=function(){var pool=S.pool;S=JSON.parse(JSON.stringify(DEF));S.pool=pool;
  saveSet();syncSet();Snd.vol();measure();layout();bake();
  if(G.phase==="play"){G.iceMax=iceHP(G.level);G.ice=Math.min(G.ice,G.iceMax);G.melt=cl(1-G.ice/G.iceMax,0,1);}
  hint();toast(L.setReset,false);};
function syncSet(){
  $("rIce").value=S.ice;$("oIce").textContent=S.ice;
  $("rDrain").value=S.drain;$("oDrain").textContent=S.drain+"/s";
  $("rPower").value=S.power;$("oPower").textContent=S.power+"/s";
  $("rRefuel").value=S.refuel;$("oRefuel").textContent="+"+S.refuel+"%";
  $("rRun").value=S.run;$("oRun").textContent=S.run;
  $("rSens").value=S.sens;$("oSens").textContent=Math.round(Mic.th()*100)+"%";
  $("rHold").value=S.hold;$("oHold").textContent=S.hold+" ms";
  $("rVol").value=S.volume;$("oVol").textContent=S.volume+"%";
  $("rD").value=S.dscale;$("oD").textContent=S.dscale+"%";
  $("rI").value=S.iscale;$("oI").textContent=S.iscale+"%";
  $("selStrict").value=S.strict;$("selTrill").value=S.trillMode;
  $("swSyl").className="sw"+(S.syl?" on":"");
  $("swNeedR").className="sw"+(S.needR?" on":"");
  $("swManual").className="sw"+(S.manual?" on":"");
  $("swAssist").className="sw"+(S.assist?" on":"");
  $("soundBtn").innerHTML=S.sound?"&#128266;":"&#128263;";
  $("soundBtn").className="tb "+(S.sound?"on":"off");}
function isTextField(el){
  if(!el)return false;
  var t=el.tagName;
  if(t==="TEXTAREA")return true;
  if(el.isContentEditable)return true;
  if(t==="INPUT"){var ty=(el.type||"text").toLowerCase();
    return ["text","search","number","email","url","password","tel"].indexOf(ty)>=0;}
  return false;}
function dropFocus(){
  var el=document.activeElement;
  if(el&&el!==document.body&&(el.tagName==="SELECT"||el.tagName==="BUTTON")){try{el.blur();}catch(e){}}}
function spaceListen(){
  if(G.phase!=="play")return;
  if(Vosk.rec&&Listen.mode==="manual"&&Listen.tap){Listen.end();hint();return;}
  G.hold=false;Listen.downAt=performance.now();Listen.tap=false;
  Listen.begin("manual").then(function(){hint();});}
document.addEventListener("keydown",function(e){
  var el=document.activeElement,cab=$("cabVeil").classList.contains("show");
  if(e.code==="Escape"){closeCab();return;}
  if(isTextField(el))return;
  if(el&&el.tagName==="SELECT"&&cab)return;
  if(e.code==="Space"){
    e.preventDefault();
    if(e.repeat)return;
    dropFocus();spaceListen();return;}
  if(e.code==="KeyR"&&!e.repeat){e.preventDefault();dropFocus();fireOn();}});
document.addEventListener("keyup",function(e){
  if(e.code==="Space"){
    if(Listen.mode==="manual"){
      var d=performance.now()-Listen.downAt;
      if(d>400)Listen.end();else Listen.tap=true;
      hint();}}
  if(e.code==="KeyR")fireOff();});
window.addEventListener("blur",function(){G.hold=false;if(Listen.mode==="manual")Listen.end();});
window.addEventListener("resize",resize);
window.addEventListener("orientationchange",function(){setTimeout(resize,220);});
cvs.addEventListener("contextmenu",function(e){e.preventDefault();});

applyLocale();makeThumbs();resize();
if(window.ResizeObserver){var pend=false;
  new ResizeObserver(function(){if(pend)return;pend=true;
    requestAnimationFrame(function(){pend=false;measure();layout();bake();});}).observe($("bottom"));}
queueBuild();renderCats();nextWord();syncSet();renderWords();renderLog();hud();hint();
setLine("\u2014","",L.tagIdle);
Files.load();
requestAnimationFrame(frame);
</script>
</body>
</html>"""
T = [os.path.join(BASE,"index.html"), os.path.join(BASE,"web","index.html"),
     os.path.join(BASE,"dist","DragonRrr","web","index.html")]
for t in T:
    d = os.path.dirname(t)
    if not os.path.isdir(d): os.makedirs(d)
    io.open(t,"w",encoding="utf-8",newline="\n").write(HTML)
    print("[OK] %s (%d bytes)" % (t, os.path.getsize(t)))
sa = os.path.join(BASE,"assets")
for t in T[1:]:
    da = os.path.join(os.path.dirname(t),"assets")
    if os.path.isdir(sa):
        if not os.path.isdir(da): os.makedirs(da)
        n=0
        for fn in os.listdir(sa):
            if fn.lower().endswith((".mp3",".wav",".ogg",".m4a")):
                shutil.copyfile(os.path.join(sa,fn), os.path.join(da,fn)); n+=1
        print("[OK] assets -> %s (%d)" % (da,n))
print("[OK] non-ascii in source: %d" % len([c for c in HTML if ord(c)>127]))