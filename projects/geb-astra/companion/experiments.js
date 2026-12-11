/* The six instruments. Coordinates in a figure are independent of the screen size. */
(()=>{
'use strict';
const {bg,ink,paper,white,silver,muted,mint,teal,red,rust,gold,amber,honey,TAU,pi,clamp,mix,slide,ease,S,E,out,wave,per,rng,alpha,blend}=Ink;
const {cos,sin,pow,floor,round,min,max,abs,sqrt}=Math;
function brush(el,W,H){
  let c=el.getContext('2d'),tools=Ink.forContext(c);
  function begin(){
    let z=min(2.3,window.devicePixelRatio||1)*el.clientWidth/W;
    if(z<=0)z=1;
    let w=round(W*z),h=round(H*z);
    if(el.width!==w||el.height!==h){el.width=w;el.height=h}
    c.setTransform(w/W,0,0,h/H,0,0);c.clearRect(0,0,W,H);c.lineJoin='round';c.lineCap='butt'
  }
  return {...tools,begin}
}
const reset=stroke=>`<button class="reset" id="reset" type="button">${stroke('M4 9a8 8 0 1 1 0 6M4 3v6h6')} Reset</button>`;
const toolbar=(name,stroke)=>`<div class="tools"><span class="micro">${name}</span>${reset(stroke)}</div>`;
const toggle=(id,text)=>`<button class="toggle" id="${id}" aria-pressed="false"><i aria-hidden="true"></i>${text}</button>`;
function setOn(button,on){button.setAttribute('aria-pressed',String(on))}
function state($,truth,msg){$('feedback').classList.toggle('bad',!truth);$('feedback').innerHTML=msg}
function cover({$,dirty,still}){
 const el=$('braid');let {begin,c,around,dial,disc,star,oval,arc,bead,ribbon,glow,mark,fade}=brush(el,820,820);
 let theta=0,active=null,rotation=0,stopped=0,tilt=0;
 function set(t){theta=per(t,TAU);el.setAttribute('aria-valuenow',round(theta*180/pi));dirty()}
 el.addEventListener('pointerdown',e=>{
   if(e.button!==0)return;active={id:e.pointerId,x:e.clientX,y:e.clientY,r:theta,v:tilt};el.classList.add('held');el.setPointerCapture(e.pointerId)
 });
 el.onpointermove=e=>{
   if(active&&e.pointerId===active.id){let change=e.clientY-active.y;tilt=clamp(active.v+.002*change,-.17,.34);set(active.r+(e.clientX-active.x)*5.8/el.clientWidth)}
 };
 el.onlostpointercapture=()=>{active=null;el.classList.remove('held')};
 el.onkeydown=e=>{if(['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End'].includes(e.key)){
   e.preventDefault();set(e.key==='Home'?0:e.key==='End'?TAU-.001:theta+(['ArrowUp','ArrowRight'].includes(e.key)?1:-1)*pi/12)
 }};
 return {draw(t){
    if(!active)rotation+=t-stopped;stopped=t;
    let a=theta+rotation*.073;begin();
    around(410,410,0,1,()=>{
     glow(0,0,398,mint,.039);
     disc(0,0,372,null,alpha(gold,.41),1.3);disc(0,0,357,null,alpha(silver,.31));
     dial(0,0,373,216,9,alpha(paper,.53),15,a*.37,TAU+a*.37,1.46);
     for(let j=0;j<15;j++)oval(0,0,350,231+38*sin(a+j*.52),null,alpha(paper,.115),1.12,j*pi/15-a*.64);
     for(let j=0;j<12;j++){
       let b=TAU*j/12+a*.37;
       if(j%4===0)disc(372*cos(b),372*sin(b),6.7,[gold,mint,red][j/4],bg,1.6);
       else if(j%2===0)star(372*cos(b),372*sin(b),9.8,paper,4,b)
     }
     for(let j=0;j<4;j++)mark(j%2?348:-348,j<2?350:-350,7,alpha(paper,.55),1.2);
     ribbon(0,0,293,rotation*.74+theta*1.32,{rot:.14+a,roll:0,radius:.176,tumble:.19+tilt,grain:8})
    })
 }}
}
function sentence({$,dirty,stroke}){
 const labels=['five','six','seven'];let added=[false,false],claim=0,look=0,last=-1;
 $('plate').innerHTML=toolbar('A counting sentence',stroke)+`
 <canvas width="840" height="254" id="eye" aria-hidden="true"></canvas>
 <div class="phrase" id="phrase" aria-live="polite"></div>
 <div class="feedback" id="feedback" role="status"></div>
 <div class="tools-row insert"><div class="field"><span class="micro">Insert words</span><div class="toggles">${toggle('english','English')}${toggle('exact','exactly')}</div></div>
 <div class="field"><span class="micro">Claim</span><div class="stepper"><button type="button" id="less" aria-label="Decrease word claim">−</button><output id="claim"></output><button type="button" id="more" aria-label="Increase word claim">+</button></div></div></div>`;
 const {begin,drawfn,eye,star,arc,disc}=brush($('eye'),840,254);
 function update(){
   let words=['This',added[0]&&'English','sentence','has',added[1]&&'exactly',labels[claim],'words.'].filter(Boolean),valid=claim+5===words.length;
   setOn($('english'),added[0]);setOn($('exact'),added[1]);$('less').disabled=claim===0;$('more').disabled=claim===2;
   $('claim').textContent=labels[claim];
   $('phrase').innerHTML=words.map((w,i)=>`<span class="${i===words.length-2?'numword':w==='English'||w==='exactly'?'inserted':''}" data-n="${i+1}">${w}</span>`).join(' ');
   state($,valid,`<b>${valid?'True':'False'}</b> · ${claim+5} claimed, ${words.length} counted.`);dirty()
 }
 ['english','exact'].forEach((id,i)=>$(id).onclick=()=>{added[i]=!added[i];look=i?1:-1;update()});
 $('less').onclick=()=>{claim--;look=.8;update()};$('more').onclick=()=>{claim++;look=.8;update()};
 $('reset').onclick=()=>{added=[false,false];claim=0;look=0;update()};update();
 return {draw(t){
   let valid=Number(added[0])+Number(added[1])===claim,col=valid?teal:rust;
   if(last>=0)look*=Math.exp(-(t-last)*1.56);last=t;begin();
   for(let side of [1,-1]){
     for(let i=-9;i<=9;i++)drawfn(u=>[420+side*(201+195*u),130+i*6.3*sin(pi*u)*(.75+.25*sin(i*.08+t*1.19))],alpha(col,.6),1.1,0,1,42);
     star(420+side*206,130,7.6,col)
   }
   eye(420,132,99,t,{col,outline:ink,inside:paper,look:.25*sin(t*.7)+look*.57,open:1-.95*wave(clamp((per(t,5.3)-4.35)/.31))});
 }}
}
// One shared audio context. Each note has a finite lifetime and a gain ramp to silence.
let ac=null;
function startAudio(){
 if(!ac){let Audio=window.AudioContext||window.webkitAudioContext;if(!Audio)return null;ac=new Audio()}
 if(ac.state==='suspended')ac.resume().catch(()=>{});return ac
}
function strike(dest,midi,when,accent=1){
  let env=ac.createGain(),g=env.gain,f=440*2**((midi-69)/12);
  g.setValueAtTime(.00001,when);g.linearRampToValueAtTime(.135*accent,when+.009);g.exponentialRampToValueAtTime(.027*accent,when+.26);g.exponentialRampToValueAtTime(.00004,when+1.13);env.connect(dest);
  for(let [h,amp] of [[1,1],[2,.42],[3,.18],[4,.09],[6,.08]]){
    let o=ac.createOscillator(),a=ac.createGain();o.frequency.value=f*h*(1+.000056*h*h);a.gain.value=amp;o.connect(a);a.connect(env);o.start(when);o.stop(when+1.16)
  }
}
function canon({$,stroke,play,dirty}){
  const names=['C','D','E♭','F','G','A♭','B♭','C'],scale=[0,2,3,5,7,8,10,12],beats=[0,1,2,3.5,4.5];
  let seq=[0,2,4,3,0],delay=2,mirror=false,bus=null,when=null,beat=.43,playing=false;
  $('plate').innerHTML=toolbar('Two voices',stroke)+`
   <div id="score"><canvas width="840" height="442" id="voices" aria-hidden="true"></canvas>${seq.map((v,i)=>`<button class="pitch" id="pitch${i}"></button>`).join('')}</div>
   <div class="tools-row sound"><button id="play" class="solid"></button>
   <label class="field delay"><span>Delay <output id="dlabel"></output></span><input type="range" min="0" max="4" value="2" step="0.5" id="delay"></label>${toggle('mirror','Mirror')}</div>
   <div class="feedback" id="feedback" role="status"></div>`;
  const {begin,c,txt,line,disc,dash,poly,trace,glow}=brush($('voices'),840,442);
  const toXY=(j,i)=>[108+(beats[i]+j*delay)*(680/(4.5+delay)),j?(mirror?282+scale[seq[i]]*8.42:381-scale[seq[i]]*8.42):167-scale[seq[i]]*8.42];
  const toMidi=(j,i)=>j?72+(mirror?-1:1)*scale[seq[i]]:60+scale[seq[i]];
  function update(){
   $('dlabel').textContent=delay+(delay===1?' beat':' beats');
   setOn($('mirror'),mirror);$('delay').value=delay;
   for(let i=0;i<seq.length;i++){
    let button=$('pitch'+i),[x,y]=toXY(0,i);button.style.left=x/8.4+'%';button.style.top=y/4.42+'%';button.textContent=names[seq[i]];
    button.setAttribute('aria-label',`Change note ${i+1}: ${names[seq[i]]}${seq[i]===7?5:4}`)
   }
   state($,true,mirror?'The same jumps, in the opposite direction.':'Same intervals. An octave apart.');dirty()
  }
  function stop(){
   if(bus&&ac){let g=bus.gain;g.cancelScheduledValues(ac.currentTime);g.setTargetAtTime(.000001,ac.currentTime,.011);let old=bus;setTimeout(()=>old.disconnect(),150);bus=null}
   $('play').innerHTML=play+' Play';when=null;playing=false;dirty()
  }
  function start(){
   let ctx=startAudio();if(!ctx){state($,false,'This browser does not support synthesized audio.');return}
   bus=ctx.createGain();bus.connect(ctx.destination);when=ctx.currentTime+.064;
   for(let i=0;i<5;i++)for(let j=0;j<2;j++)strike(bus,toMidi(j,i),when+(beats[i]+j*delay)*beat,j?.78:1);
   $('play').innerHTML='<span class="stop"></span> Stop';playing=true;dirty()
  }
  $('play').onclick=()=>playing?stop():start();
  seq.forEach((n,i)=>$('pitch'+i).onclick=()=>{
    stop();seq[i]=(seq[i]+1)%scale.length;update();let ctx=startAudio();if(ctx)strike(ctx.destination,toMidi(0,i),ctx.currentTime+.01)
  });
  $('mirror').onclick=()=>{stop();mirror=!mirror;update()};
  $('delay').oninput=e=>{stop();delay=+e.target.value;update()};
  $('reset').onclick=()=>{stop();delay=2;seq=[0,2,4,3,0];mirror=false;update()};stop();update();
  let silence=()=>{if(document.hidden)stop()};document.addEventListener('visibilitychange',silence);
  return {destroy(){stop();document.removeEventListener('visibilitychange',silence)},playing:()=>playing,draw(){
   let q=playing?(ac.currentTime-when)/beat:-10;if(q>4.5+delay+2.45)stop();begin();
   for(let j of [0,1]){
    let y=j*214+167;txt(j?'II':'I',37,y-38,39,'r',j?rust:teal,'center');
    for(let k=0;k<=4;k++)line(70,y-k*25.3,827,y-k*25.3,alpha(ink,k?.19:.34),1.41)
   }
   if(playing&&q>=0&&q<4.5+delay+.25){let x=108+q*680/(4.5+delay);line(x,18,x,419,honey,4);disc(x,18,6,honey)}
   for(let i=0;i<5;i++){
    let [x,y]=toXY(0,i),[X,Y]=toXY(1,i);dash([4,9],()=>line(x,y,X,Y,alpha(ink,.35),2.1))
   }
   for(let j of [0,1]){
    let col=j?rust:teal;
    trace(seq.map((_,i)=>toXY(j,i)),col,4.6);
    for(let i=0;i<5;i++){
      let [x,y]=toXY(j,i),u=q-beats[i]-delay*j,pulse=u>=0?1-S(u,0,1):0;
      if(pulse>0){glow(x,y,76,honey,pulse*.84);disc(x,y,40+12*(1-pulse),null,alpha(amber,pulse),4)}
      if(j){
       disc(x,y,15,col);disc(x,y,5,paper);
       let m=toMidi(j,i),name=['C','D♭','D','E♭','E','F','G♭','G','A♭','A','B♭','B'][m%12];txt(name,x,y+47,28,'s',col,'center')
      }
    }
   }
  }}
}
function drawing({$,stroke,dirty,still}){
 let a=true,b=false,outside=false;
 $('plate').innerHTML=toolbar('The two pens',stroke)+`
  <canvas width="840" height="448" id="pens" aria-hidden="true"></canvas>
  <div class="tools-row switches">${toggle('a','A draws B')}${toggle('b','B draws A')}${toggle('artist','Step outside')}</div>
  <div class="feedback" role="status" id="feedback"></div>`;
 const {begin,c,txt,around,fade,glow,pen,bead,flow,bez,box,line,disc,drawfn,mark,star,oval,arrow,arc}=brush($('pens'),840,448);
 function check(){
  setOn($('a'),a);setOn($('b'),b);setOn($('artist'),outside);
  let msg=outside?(a&&b?'The artist made the whole loop.':'The artist is outside both pens.'):(a&&b?'A draws B draws A. No first pen.':a?'One direction: A is the maker, B the mark.':b?'One direction: B is the maker, A the mark.':'Two pens, with no drawing relation.');
  state($,true,msg);dirty()
 }
 $('a').onclick=()=>{a=!a;check()};$('b').onclick=()=>{b=!b;check()};$('artist').onclick=()=>{outside=!outside;check()};$('reset').onclick=()=>{a=true;b=outside=false;check()};check();
 return {draw(t){begin();
    let x=outside?570:420;
    if(outside){
     box(337,21,476,402,ink);box(325,9,476,402,white,ink,2);box(337,21,452,378,null,muted,1.2);
     txt('Artist',139,169,64,'i',ink,'center');pen(257,290,.26,212,honey);flow(bez(256,290,307,298,264,211,321,209),0,1,ink,3,17)
    }
    around(x,outside?210:223,0,outside?.74:1,()=>{
     for(let j=0;j<5;j++)oval(0,0,216+j*20,169+j*9,null,alpha(ink,.16),1.46,.08*sin(t*.71+j));
     for(let i=0;i<2;i++){
       let enabled=!!(i?b:a),col=i?teal:rust;
       around(0,0,i*pi,1,()=>{
        pen(117,-66,.24,305,i?mint:red);
        let fn=bez(118,-66,299,-29,253,121,180,128);
        if(enabled){
         for(let k=1;k<=4;k++)around(0,0,0,1+.032*k,()=>drawfn(fn,alpha(col,.57),1.52,0,1,48));
         flow(fn,0,1,col,4.28,19);bead(...fn(per(t*.44+i*.42+.18,1)),9,honey,.2)
        }
       });
       let dir=i?-1:1;txt(i?'B':'A',-96*dir,-176*dir+14,42,'m',col,'center')
     }
     if(a&&b){star(0,0,32,ink,8,t*.32);disc(0,0,6,honey)}
     else if(a||b)txt('draws',0,15,49,'i',ink,'center')
    })
 }}
}
function mu({$,stroke,dirty,still}){
 const limit=48;let history=['MI'],word='MI',count=1,needle=1,from=1,started=-1,now=0,selected=null;
 const rules=[
   {name:'Append U',note:'Only after a final I',spots:w=>w.endsWith('I')?[w.length]:[],apply:w=>w+'U'},
   {name:'Double the tail',note:'Copy everything after M',spots:w=>[1],apply:w=>w+w.slice(1)},
   {name:'III to U',note:'Replace three adjacent I’s',find:'III',apply:(w,j)=>w.slice(0,j)+'U'+w.slice(j+3)},
   {name:'Erase UU',note:'Remove an adjacent pair',find:'UU',apply:(w,j)=>w.slice(0,j)+w.slice(j+2)}
 ];
 const at=(r,w)=>r.spots?r.spots(w):Array.from({length:w.length},(_,i)=>i).filter(i=>w.startsWith(r.find,i));
 $('plate').innerHTML=`<div class="tools"><span class="micro" id="turn">Move 00</span><div class="toggles"><button class="reset" id="undo">${stroke('M9 5l-6 6 6 6M3 11h13a5 5 0 0 1 0 10h-3')} Undo</button>${reset(stroke)}</div></div>
   <div class="board"><div class="string"><span class="micro">Current string</span><div id="miu" aria-live="polite"></div><div class="goal">Target <b>MU</b></div></div>
   <div class="dial"><canvas width="330" height="330" id="clock" aria-hidden="true"></canvas><div id="counter" aria-live="polite"></div></div></div>
   <div id="choices" hidden></div>
   <div class="rules">${rules.map((r,i)=>`<button id="rule${i}" class="move"><span class="num">${i+1}</span><span>${r.name}<small>${r.note}</small></span></button>`).join('')}</div>
   <div class="feedback" id="feedback" role="status"></div>`;
 const {begin,clock}=brush($('clock'),330,330);
 function tiles(j=-1,n=0){
   let el=$('miu');el.dataset.size=word.length<=5?'big':word.length<=12?'medium':'small';
   el.setAttribute('aria-label',word.split('').join(' '));el.innerHTML=Array.from(word,(w,i)=>`<span class="tile ${w} ${i>=j&&i<j+n?'hot':''}" aria-hidden="true">${w}</span>`).join('')
 }
 function update(){
   word=history[history.length-1];selected=null;$('choices').hidden=true;$('choices').innerHTML='';
   $('turn').textContent='Move '+String(history.length-1).padStart(2,'0');$('undo').disabled=history.length===1;
   tiles();count=Array.from(word).filter(x=>x==='I').length;
   $('counter').textContent=`${count} ${count===1?'I':'I’s'} · mod 3 = ${count%3}`;
   from=needle;started=now;
   let limitHit=false,valid=0;
   rules.forEach((r,i)=>{
     let options=at(r,word),tooLong=!!(options.length&&r.apply(word,options[0]).length>limit);limitHit=limitHit||tooLong;
     const b=$('rule'+i);b.disabled=!options.length||tooLong;if(!b.disabled)valid++;
     b.querySelector('small').textContent=tooLong?'Would exceed 48 letters':r.note
   });
   let text=word==='MI'?'Double the tail twice. Where does the count go?':word==='MIU'?'One I too many. Can that count reach zero?':limitHit?'48-letter workspace. Shrink the string or undo.':'MU needs zero I’s. Watch the remainders.';
   if(!valid)text='No moves fit on this board. Undo or reset.';
   state($,!!valid,text);dirty()
 }
 function apply(rule,j){
   if(!at(rule,word).includes(j))return;
   let next=rule.apply(word,j);if(next.length>limit)return;history.push(next);update()
 }
 function choose(i){
   const r=rules[i],pos=at(r,word);
   if(pos.length===1){apply(r,pos[0]);return}
   if(!pos.length)return;
   let el=$('choices');
   if(selected===i){update();return}
   selected=i;el.hidden=false;
   el.innerHTML=`<div><span>Start <b>${r.find}</b> at position… <small>(M counts as 1)</small></span><button id="cancel" type="button">Cancel</button></div><div class="locations">${pos.map(p=>`<button aria-label="Start at position ${p+1}">${p+1}</button>`).join('')}</div>`;
   $('cancel').onclick=()=>{update();$('rule'+i).focus()};
   el.querySelectorAll('.locations button').forEach((btn,k)=>{
     btn.onfocus=btn.onpointerenter=()=>tiles(pos[k],r.find.length);btn.onclick=()=>{apply(r,pos[k]);$('undo').focus({preventScroll:true})}
   });el.querySelector('.locations button').focus({preventScroll:true});
   state($,true,'Choose which group to replace.')
 }
 rules.forEach((r,i)=>$('rule'+i).onclick=()=>choose(i));
 $('undo').onclick=()=>{if(history.length>1)history.pop();update()};$('reset').onclick=()=>{history=['MI'];update()};update();
 return {draw(t){
   now=t;let u=still()?1:E(t,started,.49);needle=mix(from,count%3,u);
   begin();clock(165,165,152,needle,{isDark:false,labels:true,blocked:1})
 }}
}
// Prefix-free tokenization by fixed-width decimal pairs. No floating point conversion:
// even a forty-digit result is an exact string of digits throughout the substitution.
const TOKENS={'=':'31','□':'40','(':'41',')':'42',SELF:'51',NoProof:'61'};
function encode(tokens){return tokens.map(t=>TOKENS[t]||String(Number(t)+10)).join('')}
function code({$,stroke,right,dirty}){
 const templates=[['□','=','0'],['NoProof','(','SELF','(','□',')',')']];
 let form=0,step=0;
 $('plate').innerHTML=`<div class="tools"><span class="micro">The SELF machine</span>${reset(stroke)}</div>
   <div class="templates" role="group" aria-label="Choose a template"><button id="toy">Simple equation</button><button id="diagonal">Gödel template</button></div>
   <div class="machine"><canvas width="116" height="116" id="cog" aria-hidden="true"></canvas>
      <div class="code-screen" id="screen" aria-live="polite"></div></div>
   <div class="explain" id="interpret" role="status"></div>
   <div class="code-controls"><button class="plain" id="prev-step">Back</button><button class="solid" id="next-step"></button></div>
   <details><summary>Two-digit code key</summary><div class="key"><span>0–9 <b>10–19</b></span><span>= <b>31</b></span><span>□ <b>40</b></span><span>( <b>41</b></span><span>) <b>42</b></span><span>SELF <b>51</b></span><span>NoProof <b>61</b></span></div><p>Read each pair as one token. Numbers are spelled out digit by digit. NoProof(n) means the sentence with code n has no proof in the chosen system.</p></details>`;
 const {cog,begin}=brush($('cog'),116,116);
 function update(){
   const template=templates[form],k=encode(template),p=template.indexOf('□'),a=template.slice(0,p),b=template.slice(p+1),n=encode([...a,...Array.from(k),...b]);
   const inserted=step>0;
   setOn($('toy'),!form);setOn($('diagonal'),!!form);
   $('screen').innerHTML=`<div class="micro">${inserted?'Filled sentence':'Template'} · ${step+1} / 3</div>
    <div class="statement ${form&&inserted?'long':''}">${a.join('')}<b>${inserted?k:'□'}</b>${b.join('')}</div>
    <div class="readout"><span>Template code &nbsp; k</span><code>${k}</code></div>
    <div class="readout output"><span>Result &nbsp; SELF(k)</span><code class="${step===2?'recode':''}">${step===2?(n.length>20?n.slice(0,20)+'<wbr>'+n.slice(20):n):'—'}</code></div>`;
   const lines=[['Here □ means a blank. Its code, 40, is followed by 31 for “=” and 10 for zero.','The original code is now part of the equation. Recode it one digit at a time.','This is the new sentence’s number, not its truth value. That equation happens to be false.'],['Read: “The sentence numbered SELF(□) has no proof in this system.” Give the blank the template’s own code.','Inside the sentence is SELF(k). That names the number we’re about to compute.','The number it names is its own code. In other words: “I have no proof in this system.”']];
   $('interpret').textContent=lines[form][step];$('prev-step').disabled=step===0;
   $('next-step').innerHTML=[`Insert k`,`Recode`,form?'Start over':'Try Gödel’s move'][step]+right;dirty()
 }
 $('toy').onclick=()=>{form=0;step=0;update()};$('diagonal').onclick=()=>{form=1;step=0;update()};
 $('prev-step').onclick=()=>{step=max(0,step-1);update()};$('next-step').onclick=()=>{if(step===2){form=1;step=0}else step++;update()};
 $('reset').onclick=()=>{form=0;step=0;update()};update();
 return {draw(t){begin();cog(58,58,52,18,t*.22+step*.16,honey,ink)}}
}
function colony({$,stroke,dirty,still}){
 $('plate').innerHTML=toolbar('A collective signal',stroke)+`
   <canvas width="880" height="408" id="swarm" aria-label="Ants forming the typed message">The ants move together to spell your message.</canvas>
   <div class="tools-row colony-controls"><label class="field message"><span class="micro">Message</span><input id="message" type="text" spellcheck="false" autocomplete="off" maxlength="7" value="Hello." aria-label="Colony message, up to seven characters"></label>
   <label class="field"><span>Coordination <output id="strength">100%</output></span><input type="range" id="strength-slider" value="100" min="0" max="100"></label>
   <button class="solid" type="button" id="scatter">Scatter</button></div>
   <div role="status" class="feedback" id="feedback"></div>`;
 const el=$('swarm'),W=880,H=408;
 const {c,begin}=brush(el,W,H),r=rng(24);
 const mask=document.createElement('canvas');mask.width=W;mask.height=H;const g=mask.getContext('2d',{willReadFrequently:true});
 const agents=Array.from({length:1160},(_,i)=>({x:r()*W,y:r()*H,tx:0,ty:0,home:r()*TAU,seed:r(),k:r(),d:r(),phase:r()*TAU,damp:r(),vx:0,vy:0}));
 const glyphs=[ink,teal,rust].map(col=>{
  let tex=document.createElement('canvas');tex.width=44;tex.height=44;let b=Ink.forContext(tex.getContext('2d'));b.ant(22,22,0,18,.17,col,paper);return tex
 });
 let size=5.4,strength=1,first=true,pt=null,pointerTime=0,last=-1,visible=1160;
 function caption(){
   $('strength').textContent=round(strength*100)+'%';$('strength-slider').value=round(strength*100);$('scatter').textContent=strength<.5?'Regroup':'Scatter';
   state($,true,!$('message').value.trim()?'Enter a message to give the colony a shape.':strength>.94?'Drag through the crowd. Does the message survive?':strength>.53?'How much structure do you need to read it?':'Movement remains. The word is hard to see.');dirty()
 }
 function target(){
   let word=$('message').value.trim();g.clearRect(0,0,W,H);g.font='320px GEBSansB, sans-serif';
   let font=min(373,320*(W-80)/max(1,g.measureText(word).width));g.font=font+'px GEBSansB, sans-serif';g.textAlign='center';g.textBaseline='alphabetic';g.fillStyle='black';
   let m=g.measureText(word);g.fillText(word,W/2,(H+m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2);
   let maskData=g.getImageData(0,0,W,H).data,pts=[];
   for(let j=0;j<W*H;j++)if(maskData[j*4+3]>140)pts.push(j);
   size=clamp(sqrt(pts.length/agents.length)*.6,2.9,6.4);visible=pts.length?min(agents.length,max(270,floor(pts.length/33))):agents.length;
   // Stratified, then shuffled: every part of a letter gets its share of ants.
   let targets=Array.from({length:visible},(_,i)=>pts[floor((i+r())*pts.length/visible)]);
   for(let i=targets.length-1;i>0;i--){let j=floor(r()*(i+1));[targets[i],targets[j]]=[targets[j],targets[i]]}
   agents.forEach((a,i)=>{let p=targets[i];a.tx=p%W;a.ty=floor(p/W)});
   caption()
 }
 $('message').oninput=target;$('strength-slider').oninput=e=>{strength=Number(e.target.value)/100;caption()};
 $('scatter').onclick=()=>{strength=strength>=.5?0:1;caption()};
 $('reset').onclick=()=>{$('message').value='Hello.';strength=1;target()};
 function locate(e){let b=el.getBoundingClientRect();pt=[(e.clientX-b.left)/b.width*W,(e.clientY-b.top)/b.height*H];pointerTime=performance.now();dirty()}
 el.onpointerdown=e=>{if(e.button===0){el.setPointerCapture(e.pointerId);locate(e)}};el.onpointermove=locate;
 el.onpointerleave=el.onpointercancel=()=>{pt=null;dirty()};el.onlostpointercapture=e=>{if(e.pointerType!=='mouse'||still()){pt=null;dirty()}};
 target();
 return {fonts(){target()},period:28,draw(t){
   begin();let dt=min(.067,t-last);last=t;
   if(performance.now()-pointerTime>790)pt=null;
   for(let i=0;i<visible;i++){
    let a=agents[i];let order=isFinite(a.tx)?strength:0;
    let angle=a.home+(t*.36+.52*sin(t*.83+a.phase))*(1+a.k*.7);
    let tx=440+cos(angle)*408*sqrt(a.seed),ty=204+sin(angle)*183*sqrt(a.seed);
    if(order>0){tx=mix(tx,a.tx,order);ty=mix(ty,a.ty,order)}
    tx+=cos(t*5.8+a.phase)*1.84;ty+=sin(t*6.8+a.phase)*1.84;
    if(first||still()){a.x=tx;a.y=ty}
    let d=1-Math.exp(-dt*(3+a.damp*2.8));a.x+=(tx-a.x)*d;a.y+=(ty-a.y)*d;
    if(pt){let difX=a.x-pt[0],difY=a.y-pt[1],r=Math.hypot(difX,difY)+.01;if(r<93){let p=(1-r/93)*(still()?80:26);a.x+=p*difX/r;a.y+=p*difY/r}}
    let s=size*(1+a.d*.29);
    c.save();c.translate(a.x,a.y);c.rotate(a.phase+t*.64+.33*sin(t*5+a.k*TAU));c.drawImage(glyphs[a.k<.22?1:a.k>.94?2:0],-s,-s,2*s,2*s);c.restore()
   }
   first=false
 }}
}
window.Plates={cover,sentence,canon,drawing,mu,code,colony};
})();
