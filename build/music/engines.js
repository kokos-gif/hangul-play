/* 음악 놀이 전용 엔진. science/code.html의 공통 화면·진행·TTS 기능 위에 추가된다. */
function musicTone(freq, dur, volume, type){
  if(!soundOn) return;
  try{
    actx = actx || new (window.AudioContext||window.webkitAudioContext)();
    if(actx.state === 'suspended') actx.resume();
    const o = actx.createOscillator(), g = actx.createGain();
    o.type = type || 'sine'; o.frequency.value = freq;
    g.gain.setValueAtTime(.001, actx.currentTime);
    g.gain.exponentialRampToValueAtTime(volume || .12, actx.currentTime + .015);
    g.gain.exponentialRampToValueAtTime(.001, actx.currentTime + dur);
    o.connect(g); g.connect(actx.destination); o.start(); o.stop(actx.currentTime + dur + .02);
  }catch(e){}
}
function musicBox(){
  const pa = $('parea'); pa.innerHTML = '';
  const box = document.createElement('div'); box.className = 'musicbox'; pa.appendChild(box); return box;
}
function musicButton(text, cls){
  const b = document.createElement('button'); b.className = cls || 'musicbtn'; b.textContent = text; return b;
}
function patternEl(pattern){
  const row = document.createElement('div'); row.className = 'pattern';
  pattern.forEach(hit => { const s=document.createElement('span'); s.className=hit?'hit':''; s.textContent=hit?'●':'—'; row.appendChild(s); });
  return row;
}
function patternKey(pattern){ return pattern.join(''); }
function playPattern(pattern, bpm, done, row){
  const ms = 60000 / bpm; let i = 0;
  const tick = () => {
    if(row) [].forEach.call(row.children, (x,j) => x.classList.toggle('now',j===i));
    if(pattern[i]) musicTone(392,.16,.14,'triangle');
    i++;
    if(i < pattern.length) later(tick, ms);
    else later(() => { if(row) [].forEach.call(row.children,x=>x.classList.remove('now')); if(done) done(); }, ms);
  };
  tick();
}
function playNotes(notes, done, volume){
  let i=0;
  const tick=()=>{ musicTone(notes[i],.32,volume||.11,'sine'); i++; if(i<notes.length) later(tick,420); else later(done||(()=>{}),500); };
  tick();
}
function musicChoices(items, answer, onOk){
  const row=document.createElement('div'); row.className='musicchoices';
  items.forEach(item=>{
    const b=document.createElement('button'); b.className='musicchoice'; b.dataset.value=String(item.value);
    b.innerHTML=(item.icon?'<span class="mi">'+item.icon+'</span>':'')+item.label;
    b.onclick=()=>{
      if(G.busy) return;
      if(String(item.value)===String(answer)){
        G.busy=true; row.querySelectorAll('button').forEach(x=>x.classList.add('off')); b.classList.remove('off','hint'); onOk();
      }else{
        b.classList.add('bad','off'); retryVoice();
        if(++G.wrongs>=2) row.querySelectorAll('button').forEach(x=>{ if(x.dataset.value===String(answer)) x.classList.add('hint'); });
      }
    };
    row.appendChild(b);
  });
  return row;
}
function listenButton(box, play){
  const b=musicButton('🔊 '+D.phrase.listen,'listenbtn');
  b.onclick=()=>{ if(G.busy) return; b.disabled=true; play(()=>{b.disabled=false; b.textContent='🔁 '+D.phrase.again;}); };
  box.appendChild(b); return b;
}

ENGINES.tapbeat=function(r){
  bubble(r.q); const box=musicBox(), lights=document.createElement('div'); lights.className='beatlights';
  for(let i=0;i<4;i++){const s=document.createElement('span');s.className='beatlight';lights.appendChild(s);} box.appendChild(lights);
  const tap=musicButton('🥁 '+D.phrase.tap,'tapbtn'); tap.disabled=true; box.appendChild(tap);
  const start=musicButton('▶ 박자 시작','listenbtn'); box.insertBefore(start,lights);
  let taps=[], attempts=0, started=false, startedAt=0;
  const begin=()=>{
    taps=[]; started=true; tap.disabled=false; start.disabled=true; G.busy=false;
    [].forEach.call(lights.children,x=>x.classList.remove('on'));
    const ms=60000/r.bpm; let i=0; startedAt=performance.now();
    const tick=()=>{ [].forEach.call(lights.children,(x,j)=>x.classList.toggle('on',j===i)); musicTone(330,.12,.13,'triangle'); i++; if(i<4) later(tick,ms); else later(()=>{[].forEach.call(lights.children,x=>x.classList.remove('on'));start.disabled=false;start.textContent='🔁 다시 시작';},ms); };
    tick();
  };
  start.onclick=begin;
  tap.onclick=()=>{
    if(!started||G.busy) return; musicTone(520,.08,.1,'triangle'); taps.push(performance.now());
    if(taps.length<4) return;
    tap.disabled=true; const target=60000/r.bpm;
    const errors=taps.map((time,index)=>Math.abs(time-(startedAt+index*target)));
    const average=errors.reduce((sum,value)=>sum+value,0)/errors.length;
    const tolerance=target*(attempts?0.50:0.42);
    if(average<=tolerance&&Math.max(...errors)<=target*0.65){G.busy=true;correctVoice(r.fact,roundDone);}
    else{attempts++;started=false;retryVoice();bubble('조금만 더 고르게! 박자 소리를 다시 듣고 네 번 두드려 보자!');start.disabled=false;start.textContent='🔁 다시 도전';}
  };
  speak(r.q);
};

ENGINES.stopgo=function(r){
  bubble(r.q); const box=musicBox(), cue=document.createElement('div'); cue.className='cue'; cue.textContent='👂'; box.appendChild(cue);
  const tap=musicButton('톡!','tapbtn'); tap.disabled=true; box.appendChild(tap);
  const start=musicButton('▶ 소리 시작','listenbtn'); box.insertBefore(start,cue); let current=null,tapped=false,score=0,i=0,attempts=0;
  const finish=()=>{tap.disabled=true;cue.className='cue';cue.textContent='🎵';start.disabled=false;
    if(score>=6){G.busy=true;correctVoice(r.fact,roundDone);}else{attempts++;retryVoice();bubble('맑은 소리에만 톡! 멈춤 소리에서는 기다렸다가 다시 해 보자!');start.textContent='🔁 다시 도전';}};
  const next=()=>{
    if(i>=r.seq.length)return finish(); current=!!r.seq[i];tapped=false;cue.className='cue '+(current?'go':'stop');cue.textContent=current?'♪':'✋';
    musicTone(current?620:170,.18,current?.13:.09,current?'triangle':'square');
    later(()=>{if((current&&tapped)||(!current&&!tapped))score++;i++;later(next,180);},650);
  };
  start.onclick=()=>{G.busy=false;score=0;i=0;current=null;tap.disabled=false;start.disabled=true;next();};
  tap.onclick=()=>{if(current===null||tapped)return;tapped=true;if(current)musicTone(820,.07,.08,'sine');else buzz();};
  speak(r.q);
};

ENGINES.echo=function(r){
  bubble(r.q); const box=musicBox(), demo=patternEl(r.p); demo.style.opacity='.28'; box.appendChild(demo);
  listenButton(box,done=>playPattern(r.p,104,done,demo));
  const opts=shuffle(r.opts.map(p=>({value:patternKey(p),label:'',icon:'',p:p})).slice());
  const row=document.createElement('div');row.className='musicchoices';
  opts.forEach(item=>{const b=document.createElement('button');b.className='musicchoice';b.dataset.value=item.value;b.appendChild(patternEl(item.p));b.onclick=()=>{
    if(G.busy)return;if(item.value===patternKey(r.p)){G.busy=true;row.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');correctVoice(r.fact,roundDone);}else{b.classList.add('bad','off');retryVoice();if(++G.wrongs>=2)row.querySelectorAll('button').forEach(x=>{if(x.dataset.value===patternKey(r.p))x.classList.add('hint');});}};row.appendChild(b);});
  box.appendChild(row); speak(r.q);
};

ENGINES.tempo=function(r){
  bubble(r.q);const box=musicBox();listenButton(box,done=>playPattern([1,1,1,1],r.bpm,done));
  box.appendChild(musicChoices([{value:'slow',label:'느리게',icon:'🐢'},{value:'fast',label:'빠르게',icon:'🐰'}],r.ans,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.dynamics=function(r){
  bubble(r.q);const box=musicBox();listenButton(box,done=>{musicTone(294,.75,r.level==='loud'?.2:.035,'triangle');later(done,900);});
  box.appendChild(musicChoices([{value:'soft',label:'작게',icon:'🤫'},{value:'loud',label:'크게',icon:'📣'}],r.level,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.pitch=function(r){
  bubble(r.q);const box=musicBox();const note=document.createElement('div');note.className='musicnote';note.textContent='♪';box.appendChild(note);
  listenButton(box,done=>{musicTone(r.freq,.7,.1,'sine');later(done,850);});
  box.appendChild(musicChoices([{value:'high',label:'높은 소리',icon:'🐦'},{value:'low',label:'낮은 소리',icon:'🐻'}],r.ans,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.contour=function(r){
  bubble(r.q);const box=musicBox(),tag=document.createElement('div');tag.className='comparetag';tag.textContent='♪  ♪  ♪';box.appendChild(tag);
  listenButton(box,done=>playNotes(r.notes,done));
  box.appendChild(musicChoices([{value:'up',label:'올라가요',icon:'↗️'},{value:'down',label:'내려가요',icon:'↘️'},{value:'same',label:'그대로예요',icon:'➡️'}],r.ans,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.same=function(r){
  bubble(r.q);const box=musicBox(),tag=document.createElement('div');tag.className='comparetag';tag.textContent='① 듣고 잠깐, ② 다시 듣기';box.appendChild(tag);
  listenButton(box,done=>playNotes(r.a,()=>later(()=>playNotes(r.b,done),450)));
  box.appendChild(musicChoices([{value:'true',label:'같아요',icon:'⭕'},{value:'false',label:'달라요',icon:'🔀'}],String(r.ans),()=>correctVoice(r.fact,roundDone)));speak(r.q);
};

ENGINES.syllable=function(r){
  bubble(r.q);const box=musicBox(),pic=document.createElement('div');pic.className='qemoji';pic.textContent=r.emoji;box.appendChild(pic);
  const count=document.createElement('div');count.className='tapcount';box.appendChild(count);let taps=0;
  const tap=musicButton('👏 박수','tapbtn');tap.onclick=()=>{if(G.busy)return;taps++;musicTone(430,.07,.11,'triangle');count.textContent='● '.repeat(taps);if(taps>=7)tap.disabled=true;};box.appendChild(tap);
  const actions=document.createElement('div');actions.className='musicchoices';
  const hear=musicButton('🔊 낱말 듣기','musicbtn');hear.onclick=()=>speak(r.word);actions.appendChild(hear);
  const ok=musicButton('확인 ✓','musicbtn');ok.onclick=()=>{if(G.busy||!taps)return;if(taps===r.n){G.busy=true;correctVoice(r.fact,roundDone);}else{retryVoice();taps=0;count.textContent='';tap.disabled=false;if(++G.wrongs>=2)bubble(r.word+'은 박수 '+r.n+'번! 천천히 한 글자씩 말해 보자!');}};actions.appendChild(ok);box.appendChild(actions);speak(r.q);
};

ENGINES.compose=function(r){
  bubble(r.q);const box=musicBox(),row=document.createElement('div');row.className='composer';let pattern=[0,0,0,0],played=false;
  pattern.forEach((_,i)=>{const b=document.createElement('button');b.className='stepbtn';b.textContent='쉼';b.onclick=()=>{if(G.busy)return;pattern[i]=pattern[i]?0:1;b.classList.toggle('on',!!pattern[i]);b.textContent=pattern[i]?'쿵':'쉼';if(pattern[i])musicTone(392,.1,.1,'triangle');played=false;};row.appendChild(b);});box.appendChild(row);
  const actions=document.createElement('div');actions.className='musicchoices';
  const play=musicButton('▶ '+D.phrase.play,'musicbtn');play.onclick=()=>{if(G.busy)return;played=true;play.disabled=true;playPattern(pattern,100,()=>{play.disabled=false;},row);};actions.appendChild(play);
  const done=musicButton('✓ '+D.phrase.finish,'musicbtn');done.onclick=()=>{if(G.busy)return;const hits=pattern.filter(Boolean).length;if(!played){retryVoice();bubble('만든 리듬을 먼저 들어 본 뒤 완성해 보자!');return;}if(hits<r.min||hits>r.max){retryVoice();bubble('이번에는 북소리 '+r.min+(r.min===r.max?'번':'번에서 '+r.max+'번')+'으로 만들어 보자!');return;}G.busy=true;correctVoice(r.fact,roundDone);};actions.appendChild(done);box.appendChild(actions);speak(r.q);
};
