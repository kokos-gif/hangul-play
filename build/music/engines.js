/* 음악 놀이 전용 엔진. 공통 화면·진행·로컬 TTS 위에 Web Audio 연주를 얹는다. */
const MUSIC_NODES = new Set();
const INSTRUMENTS = {
  piano:{icon:'🎹',label:'피아노',type:'triangle',freq:392,dur:.62},
  guitar:{icon:'🎸',label:'기타',type:'sawtooth',freq:330,dur:.38},
  drum:{icon:'🥁',label:'북',type:'triangle',freq:118,dur:.22},
  bell:{icon:'🔔',label:'종',type:'sine',freq:784,dur:.78},
  flute:{icon:'🎵',label:'플루트',type:'sine',freq:587,dur:.72},
  bass:{icon:'🎻',label:'낮은 악기',type:'square',freq:131,dur:.48}
};
const FAMILY = {
  keyboard:{icon:'🎹',label:'건반 악기'}, strings:{icon:'🎸',label:'현악기'},
  percussion:{icon:'🥁',label:'타악기'}, wind:{icon:'🎵',label:'관악기'}
};
const METHOD = {
  press:{icon:'👆',label:'눌러요'}, pluck:{icon:'🤌',label:'튕겨요'},
  strike:{icon:'✋',label:'두드려요'}, blow:{icon:'💨',label:'불어요'}
};

function stopMusic(){
  MUSIC_NODES.forEach(node=>{ try{node.stop();}catch(e){} });
  MUSIC_NODES.clear();
}
function musicTone(freq,dur,volume,type){
  if(!soundOn) return;
  try{
    actx=actx||new (window.AudioContext||window.webkitAudioContext)();
    if(actx.state==='suspended') actx.resume();
    const o=actx.createOscillator(),g=actx.createGain(),now=actx.currentTime;
    o.type=type||'sine';o.frequency.value=freq;
    g.gain.setValueAtTime(.001,now);g.gain.exponentialRampToValueAtTime(volume||.12,now+.018);
    g.gain.exponentialRampToValueAtTime(.001,now+dur);
    o.connect(g);g.connect(actx.destination);o.start();o.stop(now+dur+.03);
    MUSIC_NODES.add(o);o.onended=()=>MUSIC_NODES.delete(o);
  }catch(e){}
}
function playInstrument(id,note,dur,volume){
  const cfg=INSTRUMENTS[id]||INSTRUMENTS.piano;
  const freq=Number.isInteger(note)&&note>=0&&note<D.noteFreqs.length?D.noteFreqs[note]:note||cfg.freq;
  musicTone(freq,dur||cfg.dur,volume||.12,cfg.type);
  if(id==='piano'||id==='bell') later(()=>musicTone(freq*2,.22,(volume||.12)*.18,'sine'),34);
}
function musicBox(){
  stopMusic();
  const pa=$('parea');pa.innerHTML='';
  const box=document.createElement('div');box.className='musicbox';pa.appendChild(box);return box;
}
function musicButton(text,cls){
  const b=document.createElement('button');b.className=cls||'musicbtn';b.textContent=text;return b;
}
function patternEl(pattern){
  const row=document.createElement('div');row.className='pattern';
  pattern.forEach(hit=>{const s=document.createElement('span');s.className=hit?'hit':'';s.textContent=hit?'●':'—';row.appendChild(s);});
  return row;
}
function patternKey(pattern){return pattern.join('');}
function playPattern(pattern,bpm,done,row,volume){
  const ms=60000/bpm;let i=0;
  const tick=()=>{
    if(row)[].forEach.call(row.children,(x,j)=>x.classList.toggle('now',j===i));
    if(pattern[i])musicTone(392,.16,volume||.14,'triangle');i++;
    if(i<pattern.length)later(tick,ms);else later(()=>{if(row)[].forEach.call(row.children,x=>x.classList.remove('now'));if(done)done();},ms);
  };tick();
}
function playNotes(notes,done,opts){
  opts=opts||{};let i=0;const ms=opts.ms||390;
  const tick=()=>{playInstrument(opts.instrument||'piano',notes[i],opts.dur||.32,opts.volume||.11);
    if(opts.row)[].forEach.call(opts.row.children,(x,j)=>x.classList.toggle('now',j===i));
    i++;if(i<notes.length)later(tick,ms);else later(()=>{if(opts.row)[].forEach.call(opts.row.children,x=>x.classList.remove('now'));if(done)done();},ms+.08*1000);};tick();
}
function musicChoices(items,answer,onOk){
  const row=document.createElement('div');row.className='musicchoices';
  items.forEach(item=>{const b=document.createElement('button');b.className='musicchoice';b.dataset.value=String(item.value);
    b.innerHTML=(item.icon?'<span class="mi">'+item.icon+'</span>':'')+'<span>'+item.label+'</span>';
    b.onclick=()=>{if(G.busy)return;if(String(item.value)===String(answer)){G.busy=true;row.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');onOk();}
      else{b.classList.add('bad','off');retryVoice();if(++G.wrongs>=2)row.querySelectorAll('button').forEach(x=>{if(x.dataset.value===String(answer))x.classList.add('hint');});}};
    row.appendChild(b);});return row;
}
function listenButton(box,play){
  const b=musicButton('🔊 '+D.phrase.listen,'listenbtn');
  b.onclick=()=>{if(G.busy)return;b.disabled=true;play(()=>{b.disabled=false;b.textContent='🔁 '+D.phrase.again;});};box.appendChild(b);return b;
}
function noteChips(notes,hidden){
  const row=document.createElement('div');row.className='notechips'+(hidden?' hiddenchips':'');
  notes.forEach((n,i)=>{const s=document.createElement('span');s.textContent=hidden?'♪':D.noteNames[n];s.style.setProperty('--note',n);s.dataset.i=i;row.appendChild(s);});return row;
}
function makePiano(box,onPress,allowed){
  const p=document.createElement('div');p.className='piano';const ok=allowed?new Set(allowed):null;
  D.noteNames.forEach((name,i)=>{const b=document.createElement('button');b.className='pkey n'+i;b.innerHTML='<span>'+name+'</span>';
    b.setAttribute('aria-label',name+' 건반');if(ok&&!ok.has(i))b.classList.add('muted');
    b.onpointerdown=e=>{e.preventDefault();if(G.busy||(ok&&!ok.has(i)))return;b.classList.add('down');playInstrument('piano',i);onPress(i,b);};
    b.onpointerup=b.onpointercancel=b.onpointerleave=()=>b.classList.remove('down');p.appendChild(b);});box.appendChild(p);return p;
}
function finishButton(box,label,onClick){const b=musicButton('✓ '+(label||D.phrase.finish),'musicbtn finishbtn');b.onclick=onClick;box.appendChild(b);return b;}
function sequencePiano(r,reveal){
  bubble(r.q);const box=musicBox(),chips=noteChips(r.notes,!reveal);box.appendChild(chips);let input=[],demo=false;
  listenButton(box,done=>{demo=true;playNotes(r.notes,done,{row:chips});});
  makePiano(box,(n)=>{if(!demo){bubble('먼저 소리를 들어 보자!');return;}input.push(n);const idx=input.length-1;
    [].forEach.call(chips.children,(x,j)=>x.classList.toggle('picked',j===idx));
    if(n!==r.notes[idx]){input=[];retryVoice();bubble('괜찮아! 다시 듣고 처음부터 눌러 보자!');if(++G.wrongs>=2)chips.classList.remove('hiddenchips');return;}
    if(input.length===r.notes.length){G.busy=true;correctVoice(r.fact,roundDone);}});
  speak(r.q);
}

ENGINES.tapbeat=function(r){
  bubble(r.q);const box=musicBox(),lights=document.createElement('div');lights.className='beatlights';
  for(let i=0;i<4;i++){const s=document.createElement('span');s.className='beatlight';lights.appendChild(s);}box.appendChild(lights);
  const tap=musicButton('🥁 '+D.phrase.tap,'tapbtn');tap.disabled=true;box.appendChild(tap);
  const start=musicButton('▶ 박자 시작','listenbtn');box.insertBefore(start,lights);let taps=[],attempts=0,started=false,startedAt=0;
  const begin=()=>{taps=[];started=true;tap.disabled=false;start.disabled=true;G.busy=false;[].forEach.call(lights.children,x=>x.classList.remove('on'));
    const ms=60000/r.bpm;let i=0;startedAt=performance.now();const tick=()=>{[].forEach.call(lights.children,(x,j)=>x.classList.toggle('on',j===i));playInstrument('drum',118,.14,.13);i++;
      if(i<4)later(tick,ms);else later(()=>{[].forEach.call(lights.children,x=>x.classList.remove('on'));start.disabled=false;start.textContent='🔁 다시 시작';},ms);};tick();};
  start.onclick=begin;tap.onclick=()=>{if(!started||G.busy)return;musicTone(520,.08,.1,'triangle');taps.push(performance.now());if(taps.length<4)return;tap.disabled=true;
    const target=60000/r.bpm,errors=taps.map((time,index)=>Math.abs(time-(startedAt+index*target))),avg=errors.reduce((a,b)=>a+b,0)/errors.length;
    if(avg<=target*(attempts?.50:.42)&&Math.max(...errors)<=target*.65){G.busy=true;correctVoice(r.fact,roundDone);}else{attempts++;started=false;retryVoice();bubble('조금 더 고르게! 다시 듣고 네 번 두드려 보자!');start.disabled=false;start.textContent='🔁 다시 도전';}};speak(r.q);
};
ENGINES.stopgo=function(r){
  bubble(r.q);const box=musicBox(),cue=document.createElement('div');cue.className='cue';cue.textContent='👂';box.appendChild(cue);
  const tap=musicButton('톡!','tapbtn');tap.disabled=true;box.appendChild(tap);const start=musicButton('▶ 소리 시작','listenbtn');box.insertBefore(start,cue);
  let current=null,tapped=false,score=0,i=0;const finish=()=>{tap.disabled=true;cue.className='cue';cue.textContent='🎵';start.disabled=false;
    if(score>=6){G.busy=true;correctVoice(r.fact,roundDone);}else{retryVoice();bubble('맑은 소리에만 톡! 쉼에서는 기다려 보자!');start.textContent='🔁 다시 도전';}};
  const next=()=>{if(i>=r.seq.length)return finish();current=!!r.seq[i];tapped=false;cue.className='cue '+(current?'go':'stop');cue.textContent=current?'♪':'✋';musicTone(current?620:170,.18,current?.13:.09,current?'triangle':'square');
    later(()=>{if((current&&tapped)||(!current&&!tapped))score++;i++;later(next,170);},630);};
  start.onclick=()=>{G.busy=false;score=0;i=0;current=null;tap.disabled=false;start.disabled=true;next();};tap.onclick=()=>{if(current===null||tapped)return;tapped=true;if(current)musicTone(820,.07,.08,'sine');else buzz();};speak(r.q);
};
ENGINES.echo=function(r){
  bubble(r.q);const box=musicBox(),demo=patternEl(r.p);demo.style.opacity='.28';box.appendChild(demo);listenButton(box,done=>playPattern(r.p,104,done,demo));
  const opts=shuffle(r.opts.slice()),row=document.createElement('div');row.className='musicchoices';opts.forEach(p=>{const b=document.createElement('button');b.className='musicchoice';b.dataset.value=patternKey(p);b.appendChild(patternEl(p));
    b.onclick=()=>{if(G.busy)return;if(patternKey(p)===patternKey(r.p)){G.busy=true;row.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');correctVoice(r.fact,roundDone);}
      else{b.classList.add('bad','off');retryVoice();if(++G.wrongs>=2)row.querySelectorAll('button').forEach(x=>{if(x.dataset.value===patternKey(r.p))x.classList.add('hint');});}};row.appendChild(b);});box.appendChild(row);speak(r.q);
};
ENGINES.piano_free=function(r){
  bubble(r.q);const box=musicBox();let taps=0;const count=document.createElement('div');count.className='explorecount';count.textContent='♪';box.appendChild(count);
  makePiano(box,()=>{taps++;count.textContent='♪ '.repeat(Math.min(taps,8));});finishButton(box,'연주했어요',()=>{if(taps<r.min_taps){retryVoice();bubble('건반을 조금 더 눌러 소리를 만나 보자!');return;}G.busy=true;correctVoice(r.fact,roundDone);});speak(r.q);
};
ENGINES.piano_path=r=>sequencePiano(r,true);
ENGINES.melody_echo=r=>sequencePiano(r,false);
ENGINES.strings=function(r){
  bubble(r.q);const box=musicBox(),guide=document.createElement('div');guide.className='stringguide';guide.textContent=r.strings.map(i=>i+1).join(' → ');box.appendChild(guide);
  const board=document.createElement('div');board.className='strings';let pos=0;
  [131,165,196,247,330].forEach((f,i)=>{const b=document.createElement('button');b.className='gstring s'+i;b.setAttribute('aria-label',(i+1)+'번 기타줄');
    b.onpointerdown=e=>{e.preventDefault();if(G.busy)return;playInstrument('guitar',f,.42,.13);b.classList.add('vibrate');later(()=>b.classList.remove('vibrate'),250);
      if(i===r.strings[pos]){pos++;if(pos===r.strings.length){G.busy=true;correctVoice(r.fact,roundDone);}}else{pos=0;retryVoice();bubble('줄의 굵기와 순서를 보고 처음부터 튕겨 보자!');}};board.appendChild(b);});box.appendChild(board);speak(r.q);
};
ENGINES.timbre=function(r){
  bubble(r.q);const box=musicBox();listenButton(box,done=>{playInstrument(r.instrument,null);later(done,900);});
  const items=shuffle(r.opts.map(id=>({value:id,icon:INSTRUMENTS[id].icon,label:INSTRUMENTS[id].label})));box.appendChild(musicChoices(items,r.instrument,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.expression=function(r){
  bubble(r.q);const box=musicBox();listenButton(box,done=>playPattern([1,1,1,1],r.bpm,done,null,r.volume));
  const items=r.kind==='tempo'?[{value:'slow',icon:'🐢',label:'느리게'},{value:'fast',icon:'🐰',label:'빠르게'}]:[{value:'soft',icon:'🤫',label:'작게'},{value:'loud',icon:'📣',label:'크게'}];
  box.appendChild(musicChoices(items,r.ans,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
function melodyMaker(r,box,onReady){
  let notes=[],played=false;const chips=document.createElement('div');chips.className='madechips';box.appendChild(chips);
  const draw=()=>{chips.textContent=notes.length?notes.map(n=>D.noteNames[n]).join(' · '):'♪  ♪  ♪';};draw();
  makePiano(box,n=>{if(notes.length>=r.max)return;notes.push(n);played=false;draw();if(onReady)onReady('change');},r.allowed);
  const actions=document.createElement('div');actions.className='musicchoices';
  const undo=musicButton('↶ 하나 지우기','musicbtn');undo.onclick=()=>{if(notes.length){notes.pop();played=false;draw();if(onReady)onReady('change');}};actions.appendChild(undo);
  const play=musicButton('▶ '+D.phrase.play,'musicbtn');play.onclick=()=>{if(notes.length<r.min){retryVoice();bubble('음을 조금 더 골라 보자!');return;}play.disabled=true;playNotes(notes,()=>{play.disabled=false;played=true;if(onReady)onReady('play');});};actions.appendChild(play);box.appendChild(actions);
  return {getNotes:()=>notes,isPlayed:()=>played,setPlayed:v=>{played=v;}};
}
ENGINES.melody_compose=function(r){
  bubble(r.q);const box=musicBox(),maker=melodyMaker(r,box);finishButton(box,null,()=>{if(!maker.isPlayed()){retryVoice();bubble('만든 멜로디를 먼저 들어 보자!');return;}G.busy=true;correctVoice(r.fact,roundDone);});speak(r.q);
};
ENGINES.piano_order=function(r){
  bubble(r.q);const box=musicBox(),target=document.createElement('div');target.className='targetnote';target.textContent=D.noteNames[r.target];box.appendChild(target);
  makePiano(box,n=>{if(n===r.target){G.busy=true;correctVoice(r.fact,roundDone);}else{retryVoice();if(++G.wrongs>=2)box.querySelector('.n'+r.target).classList.add('hintkey');}});speak(r.q);
};
ENGINES.contour_path=function(r){
  bubble(r.q);const box=musicBox();listenButton(box,done=>playNotes(r.notes,done));
  const items=[{value:'up',icon:'↗',label:'올라가요'},{value:'down',icon:'↘',label:'내려가요'},{value:'return',icon:'↗↘',label:'돌아와요'},{value:'same',icon:'→',label:'그대로'}];
  box.appendChild(musicChoices(items,r.ans,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.answer_phrase=function(r){
  bubble(r.q);const box=musicBox(),qchip=noteChips(r.question,true);box.appendChild(qchip);listenButton(box,done=>playNotes(r.question,done,{row:qchip}));
  const rr={allowed:r.allowed,min:r.length,max:r.length},maker=melodyMaker(rr,box);finishButton(box,'대답 완성',()=>{if(!maker.isPlayed()){retryVoice();bubble('대답 가락을 먼저 들어 보자!');return;}G.busy=true;correctVoice(r.fact,roundDone);});speak(r.q);
};
ENGINES.instrument_detective=function(r){
  bubble(r.q);const box=musicBox();listenButton(box,done=>{playInstrument(r.instrument,null);later(done,900);});
  const answer=r.mode==='family'?({piano:'keyboard',guitar:'strings',drum:'percussion',flute:'wind',bell:'percussion'}[r.instrument]):({piano:'press',guitar:'pluck',drum:'strike',flute:'blow',bell:'strike'}[r.instrument]);
  const meta=r.mode==='family'?FAMILY:METHOD,items=shuffle(r.opts.map(id=>({value:id,icon:meta[id].icon,label:meta[id].label})));box.appendChild(musicChoices(items,answer,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.ensemble=function(r){
  bubble(r.q);const box=musicBox(),role=document.createElement('div');role.className='rolecard';role.textContent={melody:'♪ 멜로디',rhythm:'● 박자',bass:'▁ 낮은 소리'}[r.role];box.appendChild(role);
  const items=shuffle(r.opts.map(id=>({value:id,icon:INSTRUMENTS[id].icon,label:INSTRUMENTS[id].label})));box.appendChild(musicChoices(items,r.ans,()=>{playInstrument(r.ans,null);correctVoice(r.fact,roundDone);}));speak(r.q);
};
ENGINES.meter=function(r){
  bubble(r.q);const box=musicBox(),lights=document.createElement('div');lights.className='meterlights';for(let i=0;i<r.beats;i++){const s=document.createElement('span');s.textContent=i===0?'쿵':'짝';lights.appendChild(s);}box.appendChild(lights);
  listenButton(box,done=>{let i=0,total=r.beats*2;const tick=()=>{[].forEach.call(lights.children,(x,j)=>x.classList.toggle('now',j===i%r.beats));playInstrument('drum',i%r.beats===0?110:180,.18,i%r.beats===0?.18:.08);i++;if(i<total)later(tick,480);else later(done,520);};tick();});
  box.appendChild(musicChoices([2,3,4].map(n=>({value:n,icon:'●'.repeat(n),label:n+'박'})),r.beats,()=>correctVoice(r.fact,roundDone)));speak(r.q);
};
ENGINES.ostinato=function(r){
  bubble(r.q);const box=musicBox();let started=false,taps=0;const play=musicButton('▶ 반주 시작','listenbtn');box.appendChild(play);
  play.onclick=()=>{if(G.busy)return;started=true;play.disabled=true;playNotes(r.base.concat(r.base),()=>{play.disabled=false;play.textContent='🔁 반주 다시';},{instrument:'bass',ms:470,volume:.07});};
  makePiano(box,()=>{if(!started){bubble('먼저 반복 반주를 시작해 보자!');return;}taps++;},r.allowed);
  finishButton(box,'합주했어요',()=>{if(!started||taps<r.min_taps){retryVoice();bubble('반주를 켜고 멜로디를 조금 더 연주해 봐!');return;}G.busy=true;correctVoice(r.fact,roundDone);});speak(r.q);
};
ENGINES.expression_lab=function(r){
  bubble(r.q);const box=musicBox();let choice=null,played=false;const row=document.createElement('div');row.className='musicchoices';
  const options=r.target==='fast'||r.target==='slow'?[['slow','🐢 느리게'],['fast','🐰 빠르게']]:[['soft','🤫 작게'],['loud','📣 크게']];
  options.forEach(([v,label])=>{const b=musicButton(label,'musicchoice');b.onclick=()=>{choice=v;played=false;row.querySelectorAll('button').forEach(x=>x.classList.remove('selected'));b.classList.add('selected');};row.appendChild(b);});box.appendChild(row);
  const play=musicButton('▶ 바꾼 표정 듣기','listenbtn');play.onclick=()=>{if(!choice){retryVoice();bubble('먼저 음악 표정을 하나 골라 보자!');return;}play.disabled=true;playNotes(r.notes,()=>{play.disabled=false;played=true;},{ms:choice==='fast'?260:choice==='slow'?620:390,volume:choice==='loud'?.19:choice==='soft'?.035:.11});};box.appendChild(play);
  finishButton(box,'표정 완성',()=>{if(choice!==r.target||!played){retryVoice();bubble('음성에서 말한 표정을 고르고 들어 보자!');return;}G.busy=true;correctVoice(r.fact,roundDone);});speak(r.q);
};
ENGINES.concert=function(r){
  bubble(r.q);const box=musicBox();let heard=false,revised=false,heardRevision=false;
  const maker=melodyMaker(r,box,event=>{if(event==='change'&&heard){revised=true;heardRevision=false;}if(event==='play'){if(revised)heardRevision=true;else heard=true;}});
  finishButton(box,'음악회 완성',()=>{if(!heard){retryVoice();bubble('만든 멜로디를 먼저 들어 보자!');return;}if(!revised){retryVoice();bubble('건반을 하나 더 누르거나 지우고 다시 들어 보자!');return;}if(!heardRevision){retryVoice();bubble('고친 멜로디를 한 번 더 들어 보자!');return;}G.busy=true;correctVoice(r.fact,roundDone);});speak(r.q);
};
