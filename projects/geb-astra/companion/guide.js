/* Strange loops — navigation, plates and marginalia. No network or storage. */
(()=>{
 'use strict';
 const $=id=>document.getElementById(id),main=$('main'),dialog=$('dialog');
 const stroke=(d,extra='')=>`<svg class="icon ${extra}" viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
 const right=stroke('M3 12h17M14 5l7 7-7 7'), left=stroke('M21 12H4M10 5l-7 7 7 7');
 const pause=stroke('M8 5v14M16 5v14'),play=stroke('M6 4l13 8L6 20z');
 const plus=stroke('M5 12h14M12 5v14');
 const models=[{
   id:'sentence',name:'The sentence',kicker:'Self-reference',accent:'gold',title:'Edit the <em>portrait.</em>',
   text:'The sentence describes the very thing you’re changing. Add a word. Can you make the sentence true again without removing it?',
   action:'What just changed?',
   note:`<p>You probably changed <i>five</i> to <i>six</i>. The new word describes the sentence’s length, but it also <em>contributes</em> to that length. It has two jobs: it’s ink inside the picture and part of what the picture is about.</p>
   <p>This is self-reference without paradox. The sentence can be true or false, depending on your edits. Compare “This sentence is false.” Under an ordinary two-valued reading, each answer to that one undermines itself.</p>
   <p>Gödel’s move is subtler. He replaces a claim about <i>truth</i> with a claim about <i>proof in a particular system</i>, and he does it without using the word “this.”</p>`,
   source:'See “On Formally Undecidable Propositions of TNT and Related Systems” — Chapter XIV.',
   shape:'<path d="M2 17Q22 -4 42 17Q22 38 2 17Z"/><circle cx="22" cy="17" r="8.4"/><circle cx="22" cy="17" r="2.6"/>'
 },{
   id:'canon',name:'The canon',kicker:'Bach · Isomorphism',accent:'mint',title:'Chase a <em>tune.</em>',
   text:'Tap any green note to rewrite the first voice. The second follows it an octave higher. Change the delay, then try turning the melody upside down.',
   action:'What survives the change?',
   note:`<p>Change a note in one voice and its partner changes in the other. In a simple echo, the pitches differ, but the directed intervals and rhythm correspond exactly. That one-to-one, structure-preserving match is an <em>isomorphism</em>.</p>
   <p>In the mirror setting an upward jump becomes a downward jump of the same size. This preserves interval <i>sizes</i> but not their direction. Which structure you choose to track matters.</p>
   <p>The five-note subject here is original. In Bach’s <i>Canon per tonos</i> from <i>The Musical Offering</i> (1747), the whole passage shifts up a tone with each repetition. Six turns bring you back to C minor, an octave higher: a return and an ascent.</p>`,
   source:'See the Introduction, “A Musico-Logical Offering.”',
   shape:'<path d="M4 22l9-10 8 5L30 6l9 5M4 29l9-10 8 5 9-11 9 5"/><circle cx="4" cy="22" r="2"/><circle cx="30" cy="13" r="2"/>'
 },{
   id:'drawing',name:'The drawing',kicker:'Escher · Hierarchy',accent:'coral',title:'Draw the <em>maker.</em>',
   text:'A maker sits one level above a mark. Turn on both arrows so that each pen draws the other. Can either one still go first?',
   action:'Where is the artist?',
   note:`<p>This diagram substitutes pens for the two hands in M. C. Escher’s lithograph <i>Drawing Hands</i> (1948). Each hand looks three-dimensional where it is drawing, but dissolves into the line drawing the other hand is making.</p>
   <p>From inside the image, neither maker can consistently outrank the other. From outside, Escher made the whole image. Stepping out reveals a level that was invisible to the two inhabitants.</p>
   <p>A strange loop is more specific than repetition. You traverse what looks like a hierarchy of levels and unexpectedly return to where you started.</p>`,
   source:'See “Strange Loops, Or Tangled Hierarchies” — Chapter XX.',
   shape:'<path d="M5 13Q9 2 22 3Q33 3 38 12M38 12l-1-7M38 12l-7-2M39 21Q35 32 22 31Q11 31 6 22M6 22l1 7M6 22l7 2M14 17h16"/>'
 },{
   id:'mu',name:'The MU puzzle',kicker:'Formal systems',accent:'gold',title:'Can you <em>reach MU?</em>',
   text:'Begin with MI. Only four moves are legal. Try doubling twice, then trading three I’s for a U. Watch the clock: it tracks the number of I’s modulo three.',
   action:'Reveal the invariant',
   note:`<p><strong>MU is unreachable.</strong> Start with one I. Appending or removing U’s doesn’t affect the count. Replacing III with U subtracts three, a full turn of the clock. Doubling takes remainder 1 to 2, and 2 to 1, since 4 leaves remainder 1.</p>
   <p>So the count is never divisible by three. That preserved property is an <em>invariant</em>. MU has zero I’s and zero is divisible by three. No amount of rule-following can produce it.</p>
   <p>You have just done two different things: made strings <i>within</i> a system, and proved a fact <i>about</i> every possible string it can make. Encoding is how Gödel brings the second activity into the first.</p>`,
   source:'See “The MU-puzzle” — Chapter I.',
   shape:'<circle cx="22" cy="17" r="15"/><path d="M22 2v4M9 24l4-2M35 24l-4-2M22 17l8-5"/><circle cx="22" cy="17" r="2.2"/>'
 },{
   id:'code',name:'The code',kicker:'Gödel · Diagonalization',accent:'mint',title:'Fill the <em>blank.</em>',
   text:'SELF takes the code of a template, writes that number in the blank, then codes the result. Try the simple equation first. Then switch to the Gödel template.',
   action:'Why can’t it be proved?',
   note:`<p>Our notation compresses a lot of work. <i>NoProof(n)</i> says that no number encodes a valid proof in the chosen system whose conclusion has code n. Proof checking and the substitution in <i>SELF</i> can themselves be expressed in sufficiently strong arithmetic.</p>
   <p>Call the second template’s number k. Substituting k gives a sentence G with code SELF(k). So G says <em>of itself</em> that it has no proof in the system.</p>
   <p>If the system proved G, it could also verify that very proof by its number, proving a proof exists. Contradiction. If the system is consistent, effectively axiomatized and strong enough for this reasoning, G is therefore unprovable there. That makes its claim true in the standard natural numbers.</p>
   <p>This is the idea behind the first incompleteness theorem, not a formal derivation. The two-digit code here is a teaching device, not Gödel’s original numbering. Adding G as an axiom to a sound theory gives a stronger theory, with a fresh Gödel sentence.</p>`,
   source:'See the construction in Chapter XIV and “Jumping out of the System” — Chapter XV.',
   shape:'<path d="M13 5H7v24h6M31 5h6v24h-6M14 17h13M22 12l5 5-5 5"/>'
 },{
   id:'colony',name:'The colony',kicker:'Mind · Emergence',accent:'coral',title:'Find a <em>voice.</em>',
   text:'Type a message for the colony. Drag through the ants to scatter them, or change their coordination. At what point do separate movements become a word?',
   action:'Who is speaking?',
   note:`<p>In Hofstadter’s dialogue <i>…Ant Fugue</i>, an anteater converses with an ant colony called Aunt Hillary. The conversation makes sense at the scale of the colony, not at the scale of any individual ant.</p>
   <p>The colony on this page is a typographic analogy, not a biological simulation. A program assigns the ants their targets. The point is the switch of description: a disturbance that changes many individuals need not change what you read.</p>
   <p>Hofstadter proposes that patterns of neural activity can serve as symbols, including a symbol for the whole person. A self-description like “I rush the last note” can change what the person does next, closing a feedback loop. This is a philosophical proposal, not a consequence of Gödel’s theorem.</p>`,
   source:'See “Brains and Thoughts” and “Minds and Thoughts” — Chapters XI and XII, with “…Ant Fugue” between them.',
   shape:'<ellipse cx="12" cy="17" rx="7" ry="5"/><ellipse cx="23" cy="17" rx="4" ry="3.5"/><circle cx="32" cy="17" r="3.8"/><path d="M19 15l-4-6-6-1M23 13l1-6 5-4M26 15l4-6 5-1M19 19l-4 6-6 1M23 21l1 6 5 4M26 19l4 6 5 1M35 15l6-5M35 19l6 4"/>' 
 }];
 const glyph=m=>`<svg aria-hidden="true" viewBox="0 0 44 34" class="glyph">${m.shape}</svg>`;
 const num=i=>String(i+1).padStart(2,'0');
 const index=()=>models.map((m,i)=>`<a href="#${m.id}" class="${m.accent}" ${i===current?'aria-current="page"':''}>${glyph(m)}<span><small class="micro">${num(i)}</small>${m.name}</span></a>`).join('');
 const cover=()=>`<section class="cover" aria-labelledby="cover-title">
     <div class="cover-copy"><p class="micro kicker">An interactive field guide</p>
       <h1 id="cover-title">Strange<br><em>loops.</em></h1>
       <p class="intro">Can a pattern recognize itself? Six experiments inspired by Douglas R. Hofstadter’s <i>Gödel, Escher, Bach.</i></p>
       <a class="begin" href="#sentence">Begin exploring ${right}</a>
     </div>
     <figure class="braid">
       <canvas id="braid" width="920" height="920" role="slider" aria-label="Turn the three-colored braid" aria-valuemin="0" aria-valuemax="360" aria-valuenow="0" tabindex="0"></canvas>
       <figcaption class="micro">${stroke('M2 12h20M6 8l-4 4 4 4M18 8l4 4-4 4')} Drag to turn</figcaption>
     </figure>
    </section><nav class="shelf" aria-label="The six experiments">${index()}</nav>`;
 function lab(m,i){
   const prev=models[i-1],next=models[(i+1)%models.length];
   return `<section class="lab ${m.accent} ${m.id}" aria-labelledby="experiment-title"><div class="brief">
        <p class="micro kicker"><span>${num(i)}</span> ${m.kicker}</p><h1 id="experiment-title">${m.title}</h1>
        <p class="intro">${m.text}</p>
        <button class="readmore" id="concept" aria-haspopup="dialog">${plus} ${m.action}</button>
      </div>
      <div class="plate" id="plate" aria-label="${m.name}"></div>
    </section>
    <nav class="sequence" aria-label="Navigate between experiments">
      <a href="#${prev?prev.id:'cover'}">${left}<span>${prev?prev.name:'Cover'}</span></a>
      <div class="positions">${models.map((m,k)=>`<a href="#${m.id}" title="${m.name}" aria-label="${num(k)} ${m.name}"${i===k?' aria-current="step"':''}>${num(k)}</a>`).join('')}</div>
      <a class="next" href="#${next.id}"><span>${i===5?'Back to the sentence':next.name}</span>${right}</a>
    </nav>`
 }
 function show(kind){
   const concept=kind==='concept'&&models[current];
   $('overline').textContent=kind==='contents'?'Contents':concept?`${num(current)}    /    ${concept.kicker}`:'Reading notes';
   $('inside').innerHTML=kind==='contents'?`<h2 id="dialogtitle">Six experiments</h2><nav class="bookmarks" aria-label="Contents"><a href="#cover">Cover ${right}</a>${index()}</nav>`:concept?
    `<h2 id="dialogtitle">${concept.action}</h2>${concept.note}<p class="reference">${concept.source}</p>`:
    `<h2 id="dialogtitle">A loop in the braid</h2>
    <p>Follow a hierarchy long enough and you may find yourself back at its beginning. Douglas R. Hofstadter calls this a <em>strange loop</em>. In his 1979 book, music, art and logic are three ways into a question about ourselves: how might a physical system come to represent the very thing doing the representing?</p>
    <p>The six experiments in this field guide work independently of the film. Follow them in order, or choose a thread from the contents. Each has a reading note of its own. The arrow keys also turn the pages when you’re not using a control.</p>
    <h3>Primary text</h3><p>Douglas R. Hofstadter, <i>Gödel, Escher, Bach: an Eternal Golden Braid</i>. Basic Books, 1979. The <a href="#mu">MU puzzle</a> and Aunt Hillary come from the book.</p>
    <h3>Three threads</h3>
    <p><a href="#canon">Music</a> · J. S. Bach’s <i>The Musical Offering</i> (1747). The tune in this guide is a new five-note example.</p>
    <p><a href="#drawing">Art</a> · M. C. Escher’s <i>Drawing Hands</i> (1948). Two original pens stand in for his hands.</p>
    <p><a href="#code">Logic</a> · Kurt Gödel’s 1931 incompleteness paper. The substitution machine illustrates the idea rather than reproducing a formal proof.</p>
    <p class="reference">All drawings and sounds are made with code. Type: Newsreader, DM Sans and IBM Plex Mono. This guide runs locally; it doesn’t send or save your inputs.</p>`;
   dialog.showModal();dialog.scrollTop=0;
 }
 $('close').onclick=()=>dialog.close();
 dialog.addEventListener('click',e=>{
   if(e.target.closest('a'))dialog.close();
   if(e.target===dialog){let r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}
 });
 $('contents').onclick=()=>show('contents');$('notes').onclick=()=>show('notes');
 $('skip').onclick=e=>{e.preventDefault();main.focus()};
 let paused=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 function motion(){
   let btn=$('motion');btn.innerHTML=paused?play:pause;
   btn.title=paused?'Resume motion':'Pause motion';btn.setAttribute('aria-label',btn.title);
   document.documentElement.classList.toggle('still',paused)
 }
 $('motion').onclick=()=>{paused=!paused;motion();dirty=true};motion();
 let current=-1,clock=0,last=0,frame=null,dirty=true,timer=0;
 const helpers={$,stroke,right,left,play,pause,dirty(){dirty=true},still:()=>paused};
 function turn(){
   if(dialog.open)dialog.close();
   if(frame&&frame.destroy)frame.destroy();
   current=models.findIndex(m=>m.id===location.hash.slice(1));
   let m=models[current];main.innerHTML=m?lab(m,current):cover();
   document.title=(m?m.name+' · ':'')+'Strange loops · Gödel, Escher, Bach';
   if(m)$('concept').onclick=()=>show('concept');
   frame=window.Plates[m?m.id:'cover'](helpers)||{};
   clock=0;timer=0;dirty=true;
   window.scrollTo(0,0);main.focus({preventScroll:true})
 }
 function tick(now){
   let dt=Math.min(.06,(now-last)*.001);last=now;
   if(!paused&&!dialog.open)clock+=dt;
   if(frame&&frame.draw&&(dirty||frame.playing?.()||(!paused&&!dialog.open&&now-timer>=(frame.period||31)))){
     dirty=false;timer=now;frame.draw(clock,paused||dialog.open?0:dt)
   }
   requestAnimationFrame(tick)
 }
 // A small repeatable field of grain is shared by the stock and the dark ground.
 function stock(){
   let b=document.createElement('canvas');b.width=190;b.height=190;
   let g=b.getContext('2d'),data=g.createImageData(190,190),r=Ink.rng(3271);
   for(let i=0;i<data.data.length;i+=4){let lum=r()>.5?217:28;data.data.set([lum,lum,lum,Math.round(r()*13)],i)}
   g.putImageData(data,0,0);document.documentElement.style.setProperty('--grain',`url("${b.toDataURL()}")`)
 }
 window.addEventListener('keydown',e=>{
  if(dialog.open||e.ctrlKey||e.metaKey||e.altKey||e.shiftKey||!['ArrowLeft','ArrowRight'].includes(e.key)||e.target.closest('input,button,select,textarea,a,[role=slider],summary'))return;
  let target=current+(e.key==='ArrowLeft'?-1:1);if(target< -1)return;e.preventDefault();location.hash=target<0?'cover':models[target%models.length].id
 });
 window.addEventListener('hashchange',turn);window.addEventListener('resize',()=>{dirty=true});
 stock();turn();requestAnimationFrame(tick);
 if(document.fonts)document.fonts.ready.then(()=>{frame?.fonts?.();dirty=true})
})();
