import io, os, sys
BASE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(BASE, "game_source.py")
s = io.open(p, "r", encoding="utf-8").read()
fails = []

old_sel = '$("poolSel").onchange=function(){S.pool=this.value;saveSet();updatePoolCnt();nextWord();hint();};'
new_sel = ('$("poolSel").onchange=function(){S.pool=this.value;saveSet();updatePoolCnt();nextWord();hint();this.blur();};\n'
           '$("poolSel").addEventListener("keydown",function(e){if(e.code==="Space"){e.preventDefault();e.stopPropagation();this.blur();spaceListen();}});\n'
           '$("poolSel").addEventListener("pointerup",function(){var el=this;setTimeout(function(){if(document.activeElement===el)el.blur();},0);});')
if s.count(old_sel) == 1:
    s = s.replace(old_sel, new_sel, 1); print("[OK] poolSel releases focus")
else:
    fails.append("poolSel x%d" % s.count(old_sel))

i = s.find('document.addEventListener("keydown",function(e){')
j = s.find('window.addEventListener("blur",', i)
if i < 0 or j < 0 or j <= i:
    fails.append("key handlers anchors")
else:
    NEW = r'''function isTextField(el){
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
'''
    s = s[:i] + NEW + s[j:]
    print("[OK] Space is always listen; selects/buttons lose focus")

if fails:
    print("[FATAL] " + "; ".join(fails)); sys.exit(2)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("[OK] DragonRrr game_source.py patched")