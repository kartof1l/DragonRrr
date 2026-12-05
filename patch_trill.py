import io, os, sys
BASE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(BASE, "game_source.py")
s = io.open(p, "r", encoding="utf-8").read()
fails = []

NEW_CORE = r'''function makeCore(){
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
'''

i = s.find("function makeCore(){")
j = s.find("\nvar Mic={", i)
if i < 0 or j < 0 or j <= i:
    fails.append("makeCore anchors")
else:
    s = s[:i] + NEW_CORE + s[j+1:]
    print("[OK] trill analyser rebuilt: band 12-45 Hz, soft scoring, peak-to-mean evidence")

old_th = "th:function(){return .58-S.sens/100*.42;},"
new_th = "th:function(){return .46-S.sens/100*.38;},"
if s.count(old_th) == 1:
    s = s.replace(old_th, new_th, 1); print("[OK] gate threshold lowered (max sens ~0.10)")
else:
    fails.append("th anchor x%d" % s.count(old_th))

old_push = "self.core.push(Math.sqrt(s/(n||1)));"
new_push = "self.core.push(Math.sqrt(s/(n||1))*2.2);"
if s.count(old_push) == 1:
    s = s.replace(old_push, new_push, 1); print("[OK] mic envelope gain x2.2")
else:
    fails.append("push anchor x%d" % s.count(old_push))

if fails:
    print("[FATAL] " + "; ".join(fails)); sys.exit(2)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("[OK] game_source.py patched")