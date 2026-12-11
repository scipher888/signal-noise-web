/* The drawing instruments, shared by the film and the interactive plates. */
(function(global){
'use strict';
const TAU=Math.PI*2,pi=Math.PI,{cos,sin,sqrt,floor,abs,pow}=Math;
const clamp=(x,l=0,h=1)=>Math.min(h,Math.max(l,x)),mix=(a,b,t)=>a+(b-a)*t,
 slide=(t,start,duration=1)=>clamp((t-start)/duration),ease=t=>t*t*(3-2*t),S=(t,start=0,d=1)=>ease(slide(t,start,d)),
 out=(t,start=0,d=1)=>1-pow(1-slide(t,start,d),3),E=(t,start=0,d=1)=>{t=slide(t,start,d);return t<.5?4*t*t*t:1-4*pow(1-t,3)},
 wave=t=>.5-.5*cos(TAU*t),per=(x,n)=>((x%n)+n)%n,
 rng=seed=>()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
function rgb(c){let n=parseInt(c.substring(1),16);return [n>>16,(n>>8)&255,n&255]}
const alpha=(c,a)=>c.length===7?c+Math.round(clamp(a)*255).toString(16).padStart(2,'0'):c;
function blend(a,b,u){let x=rgb(a),y=rgb(b);return '#'+x.map((v,i)=>Math.round(mix(v,y[i],u)).toString(16).padStart(2,'0')).join('')}
const FONTS={r:'GEBRoman',i:'GEBItalic',s:'GEBSans',b:'GEBSansB',m:'GEBMono'};
const COL={bg:'#0d1c26',ink:'#10242b',paper:'#f5edd7',white:'#fff6e1',silver:'#a2b5b3', muted:'#53635c',mint:'#64d5be',teal:'#087a72',red:'#f46b4e',rust:'#c44024',gold:'#ffca65',amber:'#a86008',honey:'#e9a237'};
const {bg,ink,paper,white,silver,muted,mint,teal,red,rust,gold,amber,honey}=COL;
function forContext(c){
 const font=(size,f='s',ls=0)=>{c.font=`${size}px ${FONTS[f]||f}`;if(c.letterSpacing!==undefined)c.letterSpacing=ls+'px'};
 function width(str,size,f='s',ls=0){font(size,f,ls);return c.measureText(String(str)).width}
 function txt(str,x,y,size,f='s',col=paper,align='left',ls=0,max=0){
   font(size,f,ls);c.fillStyle=col;c.textBaseline='alphabetic';c.textAlign=align;
   if(max)c.fillText(String(str),x,y,max);else c.fillText(String(str),x,y)
 }
 function multi(runs,x,y,size,f='r',col=paper,align='center',ls=0){
   const chunks=runs.map(n=>typeof n==='string'?[n]:n),w=chunks.map(([s,cl,f1,z])=>width(s,z||size,f1||f,ls));
   let X=x-w.reduce((a,b)=>a+b,0)*(align==='center'?.5:align==='right'?1:0);
   chunks.forEach(([s,hue,fn,z],i)=>{txt(s,X,y,z||size,fn||f,hue||col,'left',ls);X+=w[i]});return X
 }
 function mark(x,y,r,col,w=1){line(x-r,y,x+r,y,col,w);line(x,y-r,x,y+r,col,w)}
 function around(x,y,r,scale,draw){c.save();c.translate(x,y);if(r)c.rotate(r);if(scale!==1)c.scale(scale,scale);draw();c.restore()}
 function fade(a,fn){if(a<=.001)return;if(a>=.999)return fn();let tmp=c.globalAlpha;c.globalAlpha*=a;fn();c.globalAlpha=tmp}
 function clip(x,y,w,h,fn){if(w<=0||h<=0)return;c.save();c.beginPath();c.rect(x,y,w,h);c.clip();fn();c.restore()}
 function paint(fill,stroke,w=1){if(fill){c.fillStyle=fill;c.fill()} if(stroke&&w){c.strokeStyle=stroke;c.lineWidth=w;c.stroke()}}
 function path(d,fill,stroke,w=1){let p=typeof d==='string'?new Path2D(d):d;if(fill){c.fillStyle=fill;c.fill(p)}if(stroke){c.strokeStyle=stroke;c.lineWidth=w;c.stroke(p)}}
 function poly(arr,fill,stroke,w=1,closed=true){if(!arr.length)return;c.beginPath();c.moveTo(...arr[0]);for(let i=1;i<arr.length;i++)c.lineTo(...arr[i]);if(closed)c.closePath();paint(fill,stroke,w)}
 function trace(arr,stroke,w=1){poly(arr,null,stroke,w,false)}
 function line(x,y,X,Y,col,w=1){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);paint(null,col,w)}
 function box(x,y,W,H,fill,stroke,w=1,r=0){c.beginPath();if(r)c.roundRect(x,y,W,H,r);else c.rect(x,y,W,H);paint(fill,stroke,w)}
 function disc(x,y,r,fill,stroke,w=1){if(r<=0)return;c.beginPath();c.arc(x,y,r,0,TAU);paint(fill,stroke,w)}
 function oval(x,y,rx,ry,fill,stroke,w=1,rot=0){if(rx<=0||ry<=0)return;c.beginPath();c.ellipse(x,y,rx,ry,rot,0,TAU);paint(fill,stroke,w)}
 function arc(x,y,r,a,b,col,w=1){if(r<=0)return;c.beginPath();c.arc(x,y,r,a,b,b<a);paint(null,col,w)}
 function dash(p,fn){const prev=c.getLineDash();c.setLineDash(p);fn();c.setLineDash(prev)}
 function grad(x,y,X,Y,stops){const g=c.createLinearGradient(x,y,X,Y);stops.forEach((s,i)=>Array.isArray(s)?g.addColorStop(s[0],s[1]):g.addColorStop(i/(stops.length-1),s));return g}
 function glow(x,y,r,col,a=.26){if(r<=0||a<=0)return;let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,alpha(col,a));g.addColorStop(.39,alpha(col,a*.61));g.addColorStop(1,alpha(col,0));disc(x,y,r,g)}
 function star(x,y,r,col,n=4,rot=0){around(x,y,rot,1,()=>{c.beginPath();for(let j=0;j<n;j++){let a=TAU*j/n;let b=a+TAU/n;let ux=r*cos(a),uy=r*sin(a),vx=r*cos(b),vy=r*sin(b);if(!j)c.moveTo(ux,uy);c.bezierCurveTo(ux*.15,uy*.15,vx*.15,vy*.15,vx,vy)}paint(col)})}
 function tip(x,y,a,col,s=12){around(x,y,a,1,()=>{poly([[0,0],[-s*1.4,-s*.57],[-s*1.1,0],[-s*1.4,s*.57]],col)})}
 function arrow(x,y,X,Y,col,w=2,s=13){let a=Math.atan2(Y-y,X-x);line(x,y,X-cos(a)*s*.80,Y-sin(a)*s*.80,col,w);tip(X,Y,a,col,s)}
 function bead(x,y,r=12,col=gold,pulse=0,outline=ink){glow(x,y,r*5,col,.21+.18*pulse);disc(x,y,r+4+16*pulse,null,alpha(col,.63-pulse*.52),1.2);disc(x,y,r,col,outline,r*.14);disc(x-r*.25,y-r*.29,r*.35,alpha(white,.77))}
 function dial(x,y,r,count,major,col,len=11,start=-pi/2,end=3*pi/2,w=1){
   c.beginPath();for(let i=0;i<count;i++){
     let a=mix(start,end,i/count),p=i%major===0?1:.38;c.moveTo(x+cos(a)*r,y+sin(a)*r);c.lineTo(x+cos(a)*(r+len*p),y+sin(a)*(r+len*p))
   }paint(null,col,w)
 }
 function pathfn(f,count,start=0,end=1){let arr=[];for(let i=0;i<=count;i++)arr.push(f(mix(start,end,i/count)));return arr}
 function drawfn(f,col,w=1,a=0,b=1,n=120){trace(pathfn(f,n,a,b),col,w)}
 function flow(f,a,b,col,w=3,s=12){if(a===b)return;drawfn(f,col,w,a,b,72);let [X,Y]=f(b),[x,y]=f(mix(a,b,.995));tip(X,Y,Math.atan2(Y-y,X-x),col,s)}
 function bez(x0,y0,x1,y1,x2,y2,x3,y3){return t=>{let u=1-t;return [u*u*(u*x0+3*t*x1)+t*t*(3*u*x2+t*x3),u*u*(u*y0+3*t*y1)+t*t*(3*u*y2+t*y3)]}}
 function ribbon(x,y,size,t,opt={}){
   // A trefoil projected from space: sort fine bundles back-to-front.
   const {tints=[gold,mint,red],outline=bg,radius=.156,roll=.075,tumble=.19,rot=0,grain=7,loop=false}=opt;
   around(x,y,rot,size,()=>{
    const q=loop?2:3,n=q*32,tilt=tumble*cos(t*.53+.3),yaw=tumble*sin(t*.47),theta=t*roll;
    const point=(u)=>{
      let a=u*TAU;let X=loop?.86*sin(a):.335*(sin(a)+2*sin(2*a)),Y=loop?.49*sin(2*a):.335*(cos(a)-2*cos(2*a)),Z=loop?.37*cos(a):-.437*sin(3*a);
      let v=X*cos(yaw)-Z*sin(yaw),z=X*sin(yaw)+Z*cos(yaw),l=Y*cos(tilt)-z*sin(tilt),d=Y*sin(tilt)+z*cos(tilt);
      return [v*cos(theta)-l*sin(theta),v*sin(theta)+l*cos(theta),d]
    };
    const arr=[],sub=4;
    for(let i=0;i<n;i++){
      let part=floor(per(i-(loop?0:4),n)/(n/q)),d=point((i+.5)/n)[2],pts=[];
      for(let j=-1;j<=sub+1;j++){
        let v=(i+(j<0?-.48:j>sub?sub+.48:j)/sub)/n;let p=point(v),k=point(v+.0001);
        let a=Math.atan2(k[1]-p[1],k[0]-p[0]);const r=radius*(1+p[2]*.16)*(.77+.23*cos(v*TAU*q*2+t*.92));
        const xx=-sin(a)*r,yy=cos(a)*r;pts.push(h=>[p[0]+h*xx,p[1]+h*yy]);
      }
      let col=tints[part%tints.length],tint=blend(col,outline,clamp(.12-d*.46,0,.48));arr.push({pts,d,tint})
    }
    arr.sort((a,b)=>a.d-b.d);
    const saveJoin=c.lineJoin;c.lineJoin='round';
    for(let {pts,d,tint} of arr){
      let edge=pts.map(z=>z(-1)).concat(pts.slice().reverse().map(z=>z(1)));
      // The borders are strokes only on the two long edges, so a bundle has no seams.
      poly(edge,tint);trace(pts.map(z=>z(-1)),outline,.013);trace(pts.map(z=>z(1)),outline,.013);
      for(let j=1;j<=grain;j++){
        let amt=(j/(grain+1)-.5)*pi;let u=sin(amt);
        trace(pts.map(z=>z(u)),j===grain-1?blend(tint,white,.62):blend(tint,outline,.81),radius*.066*(1.02-.22*u));
      }
    }
    c.lineJoin=saveJoin;
    if(opt.light){let p=point(per(t*.08,1));if(p[2]>.10)star(p[0],p[1],.08,white)}
   })
 }
 // A mechanical iris built from radial facets; blink is a true moving aperture.
 function eye(x,y,r,t,{open=1,col=gold,outline=paper,inside=bg,look=0}={}){
   around(x,y,0,r/100,()=>{
     let h=104*open+.1,ix=look*55;
     for(let i=5;i>=1;i--){
       c.beginPath();c.moveTo(-183-i*6,0);c.bezierCurveTo(-65,-h-i*9,65,-h-i*9,183+i*6,0);paint(null,alpha(outline,.26-.022*i),.8)
     }
     c.beginPath();c.moveTo(-183,0);c.bezierCurveTo(-60,-h,60,-h,183,0);c.bezierCurveTo(60,h,-60,h,-183,0);c.closePath();
     c.save();c.clip();paint(inside);
     for(let j=-50;j<51;j++)line(j*6-35,-104,j*6+35,104,alpha(outline,.33),.7);
     disc(ix,0,82,inside,col,2.1);disc(ix,0,75,null,col,1.25);
     c.beginPath();for(let i=0;i<144;i++){
       let a=TAU*i/144+t*.058,b=a+.1,r2=68+4*sin(i*179.3);let r1=32+5*sin(i*128.22+t*.73);
       c.moveTo(ix+cos(a)*r1,sin(a)*r1);c.lineTo(ix+cos(b)*r2,sin(b)*r2)
     }paint(null,col,1.47);
     let dil=32+3*sin(t*1.34);disc(ix,0,dil,inside,col,2);star(ix+2,-2,17,outline,4,t*.34);disc(ix+17,-16,3,outline);
     c.restore();c.beginPath();c.moveTo(-183,0);c.bezierCurveTo(-60,-h,60,-h,183,0);c.bezierCurveTo(60,h,-60,h,-183,0);c.closePath();paint(null,outline,2.6);
     disc(-184,0,3.2,col);disc(184,0,3.2,col)
   })
 }
 // Etched nib and pen barrel. The point is (0,0); the body extends to the left.
 function pen(x,y,theta,length,col=red,base=paper){
   around(x,y,theta,length/360,()=>{
     const hi=blend(col,base,.48),deep=ink;
     path('M-355 0Q-355 -17 -340 -21 Q-260 -26 -155 -23L-111 -20L-111 20L-155 23Q-260 26 -340 21 Q-355 17 -355 0Z',col,deep,2.6);
     for(let j=-7;j<8;j++){
       let a=sin(j/8*pi/2)*22;line(-344+abs(a)*.47,a*.88,-137,a,j===-3?hi:deep,j<0?1.08:1.28)
     }
     box(-330,-22,13,44,deep);line(-324,-21,-324,21,col,2);box(-161,-24,11,48,deep);box(-145,-23,33,46,base,deep,2);
     for(let j=0;j<6;j++)line(-141+j*5,-22,-141+j*5,22,deep,2);
     box(-117,-22,14,44,deep);box(-105,-17,14,34,hi,deep,3);
     path('M-95 -17 L-68 -28 Q-44 -17 0 0 Q-44 17 -68 28 L-95 17 Z',base,deep,2.6);
     path('M-92 -12L-68 -22L-13 0L-68 22L-92 12Z',hi,deep,1.5);
     for(let j=-3;j<=3;j++)line(-87,3.6*j,-69,5.9*j,deep,1);
     disc(-52,0,5,deep);line(-52,0,0,0,deep,2);star(-68,0,9,deep);disc(0,0,3,deep)
   })
 }
 // Anatomical shorthand for a worker ant. Walk phase is independent of position.
 function ant(x,y,a,r,t,col=ink,trim=paper){
   around(x,y,a,r,()=>{
    c.lineCap='round';c.lineJoin='round';
    c.beginPath();for(let j=-1;j<=1;j++)for(let k of [-1,1]){
       let h=sin(t*10+j*pi)*.11*k;
       c.moveTo(.13+.14*j,0);c.lineTo(.11+.38*j+h,.38*k);c.lineTo(.08+.56*j+1.7*h,(.69-.14*abs(j))*k)
    }paint(null,col,.063);
    for(let k of [-1,1])trace([[.59,.06*k],[.84,.13*k],[1.06,(.39+.05*sin(t*4))*k]],col,.044);
    oval(-.52,0,.43,.306,col);oval(.05,0,.239,.18,col);oval(.53,0,.235,.21,col);line(-.25,0,.5,0,col,.083);
    if(r>14){oval(-.6,-.15,.172,.032,alpha(trim,.69));for(let k of [-1,1])disc(.59,k*.142,.036,trim);for(let i=0;i<3;i++)arc(-.97,0,.44+i*.11,-.41,.41,alpha(trim,.52),.015)}
   })
 }
 // Clock of residues. Rotations may exceed one full turn or be reversed.
 function clock(x,y,r,hand,{isDark=false,count=null,blocked=0,pulse=0,labels=true}={}){
   const fg=isDark?paper:ink,face=isDark?bg:paper,accent=isDark?mint:teal,alert=isDark?red:rust,rule=alpha(fg,.32);
   around(x,y,0,r/300,()=>{
    disc(0,0,301,alpha(face,.74),fg,2);disc(0,0,291,null,rule,1);dial(0,0,254,90,5,fg,21,-pi/2,1.5*pi,1.6);disc(0,0,241,null,rule,1);
    let pt=i=>[sin(TAU*i/3)*159,-cos(TAU*i/3)*(i===0?151:159)];
    dash([5,6],()=>poly([pt(0),pt(1),pt(2)],null,rule,2));
    fade(blocked,()=>{for(let j=-1;j<=1;j++)arc(0,0,217+6*j,-pi*.10,pi*1.10,alpha(accent,.5),1.8);tip(...[218*cos(pi*1.1),218*sin(pi*1.1)],pi*1.6,accent,10);tip(...[218*cos(-pi*.1),218*sin(-pi*.1)],-pi*.6,accent,10)});
    for(let j=0;j<3;j++){
      let [X,Y]=pt(j),u=1-S(abs(per(hand-j+1.5,3)-1.5),.08,.36),col=j===0?blend(fg,alert,blocked):accent;
      disc(X,Y,54+u*4,blend(face,col,u),col,3);
      txt(j,X,Y+26,73,'m',blend(col,face,u),'center');
      if(labels){let msg=['0  3  6  9','1   4   7  10','2   5   8  11'][j];txt(msg,j===0?0:Math.sign(X)*100,j===0?-219:166,18,'m',col,'center')}
    }
    let a=TAU*hand/3-pi/2;
    around(0,0,a,1,()=>poly([[-24,-6],[43,-6],[43,-13],[89,0],[43,13],[43,6],[-24,6]],fg));
    disc(0,0,23,face,fg,3);disc(0,0,11,accent);if(count!==null)txt(count,0,92,32,'m',fg,'center');
    if(pulse>0)disc(...pt(hand),61+pulse*12,null,alpha(accent,1-pulse),2)
   })
 }
 function cog(x,y,r,tooth,theta,fill,edge){
   around(x,y,theta,r/100,()=>{
     let pts=[];for(let j=0;j<tooth;j++)for(let k=0;k<4;k++){
       let a=TAU*(j+k*.25)/tooth,q=(k===1||k===2)?100:88;pts.push([cos(a)*q,sin(a)*q])
     }poly(pts,fill,edge,2);disc(0,0,72,null,edge,2);disc(0,0,55,null,edge,1.2);dial(0,0,58,tooth*4,2,edge,10,-pi/2,pi*1.5,.87);disc(0,0,20,edge);disc(0,0,10,fill);for(let j=0;j<4;j++)disc(38*cos(j*pi/2),38*sin(j*pi/2),9,edge)
   })
 }
 return {c,txt,font,width,multi,mark,around,fade,clip,poly,trace,paint,path,box,line,disc,oval,arc,dash,grad,glow,star,tip,arrow,bead,dial,pathfn,drawfn,flow,bez,ribbon,eye,pen,ant,clock,cog}
}
const api={...COL,FONTS,TAU,pi,clamp,mix,slide,ease,S,E,out,wave,per,rng,alpha,blend,forContext};
if(typeof module!=='undefined'&&module.exports)module.exports=api;else global.Ink=api;
})(typeof window==='undefined'?globalThis:window);
