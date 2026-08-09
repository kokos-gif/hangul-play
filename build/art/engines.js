/* 퍼블릭 도메인 명화 감상 엔진. science/code.html 공통 화면과 TTS를 사용한다. */
function artData(key){ return D.artworks[key] || {}; }
function artMeta(key){
  const a=artData(key), wrap=document.createElement('span'); wrap.className='artmeta';
  const title=document.createElement('b');title.textContent=a.title||'명화';wrap.appendChild(title);
  wrap.appendChild(document.createElement('br'));
  wrap.appendChild(document.createTextNode((a.artist||'')+' · '+(a.year||'')));
  const credit=document.createElement('span');credit.className='artcredit';
  credit.textContent='AIC 소장 · 퍼블릭 도메인';wrap.appendChild(credit);
  return wrap;
}
function artQuestion(text,key,visual){
  $('simg').classList.remove('art-hidden'); setImg(key); const a=artData(key); $('simg').alt=a.title||'명화';
  bubble(visual||'보고 골라요 👀'); $('sbubble').appendChild(artMeta(key));
}
function artExplain(text,key){
  bubble(text); if(key) $('sbubble').appendChild(artMeta(key)); correctVoice(text,roundDone);
}
function artBox(){
  const pa=$('parea'); pa.innerHTML=''; const box=document.createElement('div'); box.className='artbox'; pa.appendChild(box); return box;
}
function artChoices(opts,answer,onOk){
  const row=document.createElement('div'); row.className='artchoices';
  shuffle(opts.slice()).forEach(item=>{
    const b=document.createElement('button'); b.className='artchoice'; b.dataset.value=String(item.value);
    b.setAttribute('aria-label',item.label||'선택');
    if(item.color){const sw=document.createElement('span');sw.className='swatch';sw.style.background=item.color;b.appendChild(sw);}
    else if(item.icon){const icon=document.createElement('span');icon.className='ai';icon.textContent=item.icon;b.appendChild(icon);}
    if(!item.icon || (item.label||'').length<=8){const label=document.createElement('span');label.textContent=item.label;b.appendChild(label);}
    b.onclick=()=>{
      if(G.busy)return;
      if(String(item.value)===String(answer)){
        G.busy=true;row.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');onOk();
      }else{
        b.classList.add('bad','off');retryVoice();
        if(++G.wrongs>=2)row.querySelectorAll('button').forEach(x=>{if(x.dataset.value===String(answer))x.classList.add('hint');});
      }
    };
    row.appendChild(b);
  });
  return row;
}
function secondArtwork(key){
  const a=artData(key), card=document.createElement('div');card.className='secondart';
  const im=document.createElement('img');im.src=IMG[key]||'';im.alt=a.title||'비교 작품';card.appendChild(im);
  const label=document.createElement('div');label.className='label';label.textContent='비교 작품\n'+a.title;card.appendChild(label);return card;
}

ENGINES.quiz=function(r){
  artQuestion(r.q,r.art,r.short||'그림을 보고 골라요 👀');const box=artBox();box.appendChild(artChoices(r.opts,r.ans,()=>artExplain(r.fact,r.art)));speak(r.q);
};
ENGINES.palette=function(r){
  artQuestion(r.q,r.art,'색을 골라요 🎨');const box=artBox(),hint=document.createElement('div');hint.className='artprompt';hint.textContent='그림과 색을 봐요';box.appendChild(hint);
  box.appendChild(artChoices(r.opts,r.ans,()=>artExplain(r.fact,r.art)));speak(r.q);
};
ENGINES.memory=function(r){
  artQuestion('먼저 그림을 조용히 살펴보자. 준비되면 보기 시작을 눌러!',r.art);const box=artBox();
  const count=document.createElement('div');count.className='lookcount';count.textContent='👀 천천히 보기';box.appendChild(count);
  const start=document.createElement('button');start.className='lookbtn';start.textContent='👁 5초 보고 퀴즈 시작';box.appendChild(start);
  start.onclick=()=>{
    if(G.busy)return;G.busy=true;start.disabled=true;let n=5;count.textContent=n+'초';
    const tick=()=>{n--;if(n>0){count.textContent=n+'초';later(tick,1000);return;}
      $('simg').classList.add('art-hidden');bubble(r.short||'무엇을 보았을까? 👀');count.textContent='무엇을 보았을까?';start.remove();G.busy=false;
      box.appendChild(artChoices(r.opts,r.ans,()=>{$('simg').classList.remove('art-hidden');artExplain(r.fact,r.art);}));speak(r.q);
    };later(tick,1000);
  };
};
ENGINES.compare=function(r){
  artQuestion(r.q,r.a,'두 그림을 봐요 👀👀');const box=artBox();box.appendChild(secondArtwork(r.b));
  box.appendChild(artChoices(r.opts,r.ans,()=>artExplain(r.fact,r.a)));speak(r.q);
};
ENGINES.curate=function(r){
  artQuestion(r.q,r.a,'마음에 드는 그림을 골라요 💜');const box=artBox(),hint=document.createElement('div');hint.className='curatorhint';hint.textContent='둘 다 좋은 답';box.appendChild(hint);
  const row=document.createElement('div');row.className='curatechoices';
  [r.a,r.b].forEach(key=>{const a=artData(key),b=document.createElement('button');b.className='curatebtn';
    const im=document.createElement('img');im.src=IMG[key]||'';im.alt=a.title;b.appendChild(im);b.appendChild(document.createTextNode(a.title));
    b.onclick=()=>{if(G.busy)return;G.busy=true;row.querySelectorAll('button').forEach(x=>x.disabled=true);b.style.outline='calc(.45*var(--u)) solid #8f5ec2';setImg(key);$('simg').alt=a.title;artExplain(r.fact,key);};row.appendChild(b);});
  box.appendChild(row);speak(r.q);
};

/* ── 손가락·펜 드로잉 스튜디오 ── */
function studioGuide(canvas,kind){
  const x=canvas.getContext('2d'),w=canvas.width,h=canvas.height;
  x.clearRect(0,0,w,h);x.save();x.strokeStyle='rgba(109,59,40,.28)';x.fillStyle='rgba(241,221,194,.24)';
  x.lineWidth=6;x.lineCap='round';x.lineJoin='round';x.setLineDash([14,12]);
  const line=(a,b,c,d)=>{x.beginPath();x.moveTo(a,b);x.lineTo(c,d);x.stroke();};
  const ell=(a,b,c,d)=>{x.beginPath();x.ellipse(a,b,c,d,0,0,Math.PI*2);x.stroke();};
  const arc=(a,b,c,d,e)=>{x.beginPath();x.arc(a,b,c,d,e,Math.PI-e);x.stroke();};
  const petal=(cx,cy,rx,ry,rot)=>{x.beginPath();x.ellipse(cx,cy,rx,ry,rot,0,Math.PI*2);x.stroke();};
  if(kind==='rectangles'){x.strokeRect(105,95,210,185);x.strokeRect(420,110,170,125);}
  else if(kind==='circles'){ell(180,210,90,48);ell(360,145,70,38);ell(545,235,105,58);}
  else if(kind==='diagonal'){line(110,345,330,85);line(610,345,390,85);line(330,85,390,85);}
  else if(kind==='spiral'){x.beginPath();for(let t=0;t<Math.PI*5;t+=.08){let r=9*t,a=360+Math.cos(t)*r,b=205+Math.sin(t)*r*.58;if(t===0)x.moveTo(a,b);else x.lineTo(a,b);}x.stroke();}
  else if(kind==='arches'){arc(220,310,145,Math.PI,0);arc(505,310,115,Math.PI,0);}
  else if(kind==='vertical'){line(230,335,230,75);line(480,335,480,100);for(let i=0;i<5;i++){line(230,110+i*45,170,80+i*45);line(230,125+i*43,292,95+i*43);}}
  else if(kind==='threeCircles'){ell(190,220,75,75);ell(360,180,82,82);ell(535,230,70,70);}
  else if(kind==='roomShapes'){x.strokeRect(90,80,540,265);x.strokeRect(145,185,230,125);x.strokeRect(455,115,105,80);}
  else if(kind==='umbrellas'){arc(180,220,95,Math.PI,0);line(180,220,180,335);arc(500,195,110,Math.PI,0);line(500,195,500,330);}
  else if(kind==='oval'){ell(360,215,205,100);}
  else if(kind==='flower'){ell(360,210,44,44);for(let i=0;i<8;i++){let a=i*Math.PI/4;petal(360+Math.cos(a)*92,210+Math.sin(a)*92,52,27,a);}}
  else if(kind==='people'){ell(245,115,42,42);line(245,158,245,275);line(245,190,170,235);line(245,190,320,235);line(245,275,190,345);line(245,275,300,345);ell(500,115,42,42);}
  else if(kind==='waves'){for(let j=0;j<3;j++){x.beginPath();for(let i=0;i<=600;i+=12){let px=60+i,py=135+j*80+Math.sin(i/45)*18;if(i===0)x.moveTo(px,py);else x.lineTo(px,py);}x.stroke();}}
  else if(kind==='rain'){for(let i=0;i<9;i++)line(120+i*62,75,80+i*62,300);}
  else if(kind==='mirrorFlower'){line(360,45,360,365);ell(360,205,38,38);petal(290,205,52,28,0);petal(315,135,52,28,-Math.PI/3);petal(315,275,52,28,Math.PI/3);}
  else if(kind==='mirrorApple'){line(360,45,360,365);x.beginPath();x.moveTo(360,115);x.bezierCurveTo(230,65,190,205,240,310);x.bezierCurveTo(285,350,335,315,360,300);x.stroke();line(360,115,330,65);}
  else if(kind==='mirrorBowl'){line(360,45,360,365);x.beginPath();x.moveTo(360,115);x.bezierCurveTo(235,115,180,155,205,245);x.bezierCurveTo(230,320,300,335,360,330);x.stroke();}
  else if(kind==='mirrorChair'){line(360,45,360,365);line(360,100,255,100);line(255,100,255,245);line(255,245,360,245);line(285,245,270,350);}
  else if(kind==='mirrorPerson'){line(360,45,360,365);x.beginPath();x.arc(360,105,52,Math.PI/2,Math.PI*1.5);x.stroke();line(360,157,360,270);line(360,185,265,235);line(360,270,285,350);}
  else if(kind==='mirrorLeaf'){line(360,45,360,365);x.beginPath();x.moveTo(360,105);x.bezierCurveTo(205,110,160,225,360,320);x.stroke();}
  else if(kind==='nearFar'){line(70,210,650,210);ell(210,285,95,65);ell(505,155,35,25);}
  else if(kind==='nearFarPeople'){line(70,225,650,225);ell(205,135,42,42);line(205,178,205,320);ell(520,175,22,22);line(520,197,520,270);}
  else if(kind==='nearFarLeaves'){line(70,225,650,225);petal(210,275,125,55,-.3);petal(520,175,45,20,.25);}
  else if(kind==='nearFarHills'){line(70,225,650,225);arc(230,335,150,Math.PI,0);arc(520,210,55,Math.PI,0);}
  else if(kind==='face'){ell(360,205,145,160);ell(310,165,18,12);ell(410,165,18,12);}
  else if(kind==='light'){ell(135,105,45,45);for(let i=0;i<8;i++){let a=i*Math.PI/4;line(135+Math.cos(a)*65,105+Math.sin(a)*65,135+Math.cos(a)*95,105+Math.sin(a)*95);}x.fillRect(390,190,95,115);line(438,305,610,350);}
  else if(kind==='reflection'){line(90,125,630,125);for(let i=0;i<7;i++)line(150+i*70,150,125+i*70,345);}
  else if(kind==='sunRays'){ell(125,90,42,42);for(let i=0;i<7;i++)line(175,105+i*8,580,145+i*27);}
  else if(kind==='lightObject'){ell(360,185,90,90);ell(400,305,145,34);}
  else if(kind==='dots'){for(let i=0;i<8;i++)for(let j=0;j<4;j++)ell(145+i*62,115+j*62,6,6);}
  else if(kind==='texture'){for(let i=0;i<10;i++)for(let j=0;j<4;j++)line(100+i*58,130+j*58,120+i*58,95+j*58);}
  else if(kind==='pattern'){for(let i=0;i<7;i++){ell(120+i*80,160,25,25);x.strokeRect(95+i*80,235,50,50);}}
  else {x.setLineDash([]);x.strokeStyle='rgba(109,59,40,.14)';x.lineWidth=4;x.strokeRect(24,24,w-48,h-48);}
  x.restore();
}

ENGINES.studio=function(r){
  artQuestion(r.q,r.art,'손가락이나 펜으로 그려요 ✍️');const box=artBox();box.classList.add('studio');
  const wrap=document.createElement('div');wrap.className='studioCanvas';
  const guide=document.createElement('canvas'),ink=document.createElement('canvas');guide.width=ink.width=720;guide.height=ink.height=400;
  guide.className='guideCanvas';ink.className='inkCanvas';wrap.appendChild(guide);wrap.appendChild(ink);box.appendChild(wrap);studioGuide(guide,r.guide);
  const colors=r.palette||['#29252a','#d44e45','#e49731','#e1c93d','#3e8c57','#3475b9','#7858a6'];
  let color=colors[0],size=r.brush||18,erase=false,drawing=false,marks=0,last=null;
  const tools=document.createElement('div');tools.className='studioTools';
  const palette=document.createElement('div');palette.className='studioPalette';
  colors.forEach((c,i)=>{const b=document.createElement('button');b.className='colorDot'+(i===0?' selected':'');b.style.background=c;b.setAttribute('aria-label','색 고르기');b.onclick=()=>{color=c;erase=false;palette.querySelectorAll('button').forEach(v=>v.classList.remove('selected'));b.classList.add('selected');};palette.appendChild(b);});tools.appendChild(palette);
  const actions=document.createElement('div');actions.className='studioActions';
  [[12,'얇은 펜','●'],[24,'보통 펜','●'],[40,'굵은 펜','●']].forEach(([n,label,icon])=>{const b=document.createElement('button');b.className='toolBtn brush'+n;b.textContent=icon;b.setAttribute('aria-label',label);b.onclick=()=>{size=n;erase=false;};actions.appendChild(b);});
  const er=document.createElement('button');er.className='toolBtn';er.textContent='⌫';er.setAttribute('aria-label','지우개');er.onclick=()=>{erase=true;};actions.appendChild(er);
  const clear=document.createElement('button');clear.className='toolBtn';clear.textContent='↺';clear.setAttribute('aria-label','모두 지우기');clear.onclick=()=>{ink.getContext('2d').clearRect(0,0,ink.width,ink.height);marks=0;};actions.appendChild(clear);tools.appendChild(actions);
  const done=document.createElement('button');done.className='studioDone';done.textContent='⭐ 완성';done.onclick=()=>{if(G.busy)return;if(!marks){speak(D.phrase.drawFirst);return;}G.busy=true;tools.querySelectorAll('button').forEach(b=>b.disabled=true);done.disabled=true;artExplain(r.fact,r.art);};tools.appendChild(done);box.appendChild(tools);
  const point=e=>{const z=ink.getBoundingClientRect();return [(e.clientX-z.left)*ink.width/z.width,(e.clientY-z.top)*ink.height/z.height];};
  ink.onpointerdown=e=>{if(G.busy)return;drawing=true;last=point(e);ink.setPointerCapture(e.pointerId);e.preventDefault();};
  ink.onpointermove=e=>{if(!drawing||G.busy)return;const p=point(e),x=ink.getContext('2d');x.save();x.lineCap='round';x.lineJoin='round';x.lineWidth=erase?size*1.8:size;x.globalCompositeOperation=erase?'destination-out':'source-over';x.strokeStyle=color;x.beginPath();x.moveTo(last[0],last[1]);x.lineTo(p[0],p[1]);x.stroke();x.restore();last=p;marks++;e.preventDefault();};
  const stop=e=>{drawing=false;last=null;if(e)e.preventDefault();};ink.onpointerup=stop;ink.onpointercancel=stop;ink.onpointerleave=stop;
  speak(r.q);
};

/* ── 미술 전용 1·2단계 메뉴와 무작위 작품 순서 ── */
let ART_LEVEL=1;
try{ART_LEVEL=Math.max(1,Math.min(2,+(localStorage.getItem('artLevel')||1)));}catch(e){}
function artDoneLoad(){try{return JSON.parse(localStorage.getItem('artDone'+ART_LEVEL)||'{}');}catch(e){return {};}}
function artDoneSave(m){try{localStorage.setItem('artDone'+ART_LEVEL,JSON.stringify(m));}catch(e){}}
function roundArt(r){return r.art||r.a||r.b||'';}
function balancedArtRounds(rounds){
  const pool=shuffle(rounds.slice()),out=[];
  while(pool.length){
    const prev=out.length?roundArt(out[out.length-1]):'';
    let at=pool.findIndex(r=>roundArt(r)!==prev);if(at<0)at=0;
    out.push(pool.splice(at,1)[0]);
  }
  return out;
}
function visibleArtSectors(){return SECTORS.filter(s=>(s.level||1)===ART_LEVEL);}
function sectorArtKeys(s){
  const keys=[];(s.rounds||[]).forEach(r=>{['art','a','b'].forEach(k=>{if(r[k]&&!keys.includes(r[k]))keys.push(r[k]);});});
  return shuffle(keys);
}
function randomMenuArts(sectors){
  const choices=sectors.map(sectorArtKeys),owner={},picked=Array(sectors.length).fill('');
  function claim(i,seen){
    for(const key of choices[i]){if(seen.has(key))continue;seen.add(key);const prev=owner[key];
      if(prev===undefined||claim(prev,seen)){owner[key]=i;picked[i]=key;return true;}}
    return false;
  }
  sectors.forEach((s,i)=>{if(!claim(i,new Set()))picked[i]=choices[i][0]||s.img;});
  return picked;
}
function installArtLevels(){
  const menu=$('menu'),bar=document.createElement('div');bar.id='artLevels';
  [[1,'⭐ 1단계'],[2,'⭐⭐ 2단계']].forEach(([n,label])=>{const b=document.createElement('button');b.className='artLevelBtn';b.dataset.level=n;b.textContent=label;
    b.onclick=()=>{if(ART_LEVEL===n)return;ART_LEVEL=n;try{localStorage.setItem('artLevel',String(n));}catch(e){}DONE=artDoneLoad();renderMenu();speak(n===1?D.phrase.level1:D.phrase.level2);};bar.appendChild(b);});
  menu.insertBefore(bar,$('mgrid'));
}

renderMenu=function(){
  const g=$('mgrid');g.innerHTML='';
  document.querySelectorAll('.artLevelBtn').forEach(b=>b.classList.toggle('on',+b.dataset.level===ART_LEVEL));
  const sectors=visibleArtSectors(),menuArt=randomMenuArts(sectors);
  sectors.forEach((s,i)=>{
    const c=document.createElement('button');c.className='mcard';
    const im=document.createElement('img');const key=menuArt[i];im.src=IMG[key]||'';im.alt=s.title;
    const t=document.createElement('div');t.className='mt';t.textContent=(i+1)+'. '+s.title;c.appendChild(im);c.appendChild(t);
    if(DONE[s.key]){const d=document.createElement('div');d.className='done';d.textContent='⭐';c.appendChild(d);}
    c.onclick=()=>startSector(s);g.appendChild(c);
  });
};
showMenu=function(){
  G.epoch++;G.sec=null;$('stage').classList.remove('show');$('menu').classList.add('show');
  $('topTitle').textContent='🎨 미술 놀이';$('prog').innerHTML='';$('backBtn').style.visibility='hidden';renderMenu();
};
startSector=function(sec){
  G.epoch++;const ordered=balancedArtRounds(sec.rounds),last=sec._lastFirst||'';
  if(last&&roundArt(ordered[0])===last){const swap=ordered.findIndex((r,i)=>i>0&&roundArt(r)!==last);if(swap>0){const t=ordered[0];ordered[0]=ordered[swap];ordered[swap]=t;}}
  sec._lastFirst=roundArt(ordered[0]);const play={...sec,rounds:ordered};G.sec=play;G.round=0;
  $('menu').classList.remove('show');$('stage').classList.add('show');$('backBtn').style.visibility='visible';$('topTitle').textContent=sec.title;
  const first=roundArt(play.rounds[0])||sec.img;$('simg').dataset.k='';setImg(first);
  const p=$('prog');p.innerHTML='';for(let i=0;i<play.rounds.length;i++){const star=document.createElement('span');star.textContent='⭐';p.appendChild(star);}
  bubble(sec.intro);speak(sec.intro,()=>later(nextRound,350));
};
finishSector=function(){
  DONE[G.sec.key]=true;artDoneSave(DONE);$('ovlImg').src=IMG.fin||'';
  const all=visibleArtSectors().every(s=>DONE[s.key]),msg=all?D.phrase.allDone:D.phrase.done;
  $('ovlMsg').textContent=msg;$('ovl').classList.add('show');chime();speak(msg);
};

/* 미술은 내장형 시스템 TTS로 되돌아가지 않는다. 로컬 음성 실패 시 조용히 진행한다. */
sysSpeak=function(text,onEnd){if(onEnd)setTimeout(onEnd,0);};
installArtLevels();DONE=artDoneLoad();
