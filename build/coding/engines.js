/* 코딩 놀이터 전용 상호작용 엔진 */
function codeBox(){const pa=$('parea');pa.innerHTML='';const box=document.createElement('div');box.className='codebox';pa.appendChild(box);return box;}
function codeTag(text,cls){const d=document.createElement('div');d.className=cls||'codetag';d.textContent=text;return d;}
function codeChoices(box,items,answer,done){
  const row=document.createElement('div');row.className='codechoices';
  items.forEach((label,index)=>{const b=document.createElement('button');b.className='codechoice';b.textContent=label;b.dataset.v=String(label);
    b.onclick=()=>{if(G.busy)return;const ok=typeof answer==='number'?index===answer:String(label)===String(answer);
      if(ok){G.busy=true;row.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');b.classList.add('good');done();}
      else{b.classList.add('bad','off');retryVoice();if(++G.wrongs>=2)row.querySelectorAll('button').forEach((x,i)=>{if(typeof answer==='number'?i===answer:x.dataset.v===String(answer))x.classList.add('hint');});}};row.appendChild(b);});
  box.appendChild(row);return row;
}
function codeQ(r){bubble(r.q);speak(r.q);}function codeDone(r){correctVoice(r.fact,roundDone);}

ENGINES.pick=function(r){const box=codeBox();box.appendChild(codeTag(r.qe,'codefocus'));codeChoices(box,r.opts,r.a,()=>codeDone(r));codeQ(r);};

ENGINES.sequence=function(r){
  const box=codeBox(),out=document.createElement('div');out.className='seqout';out.textContent='1번부터 차례로!';box.appendChild(out);
  const row=document.createElement('div');row.className='seqcards';box.appendChild(row);let next=0;
  shuffle(r.cards.map((text,i)=>({text,icon:r.icons[i],i}))).forEach(item=>{const b=document.createElement('button');b.className='seqcard';b.dataset.i=item.i;b.innerHTML='<span>'+item.icon+'</span><b>'+item.text+'</b>';
    b.onclick=()=>{if(G.busy||b.classList.contains('used'))return;if(item.i===next){b.classList.add('used');next++;out.textContent=Array.from({length:next},(_,i)=>(i+1)+' '+r.cards[i]).join('  →  ');if(next===r.cards.length){G.busy=true;codeDone(r);}}
      else{b.classList.add('bad');later(()=>b.classList.remove('bad'),450);retryVoice();if(++G.wrongs>=2)row.querySelectorAll('button').forEach(x=>x.classList.toggle('hint',Number(x.dataset.i)===next));}};row.appendChild(b);});codeQ(r);
};

ENGINES.path=function(r){
  const box=codeBox(),wrap=document.createElement('div');wrap.className='pathwrap';box.appendChild(wrap);
  const grid=document.createElement('div');grid.className='codegrid';grid.style.gridTemplateColumns='repeat('+r.size[0]+',1fr)';wrap.appendChild(grid);
  let pos=r.start.slice(),moves=0,cells=[];
  for(let y=0;y<r.size[1];y++)for(let x=0;x<r.size[0];x++){const c=document.createElement('div');c.className='gridcell';c.dataset.x=x;c.dataset.y=y;grid.appendChild(c);cells.push(c);}
  const isBlock=(x,y)=>r.blocks.some(p=>p[0]===x&&p[1]===y);
  const paint=()=>{cells.forEach(c=>{const x=+c.dataset.x,y=+c.dataset.y;c.className='gridcell';c.textContent='';if(isBlock(x,y)){c.classList.add('rock');c.textContent='⛰️';}if(x===r.goal[0]&&y===r.goal[1]){c.classList.add('goal');c.textContent='⭐';}if(x===pos[0]&&y===pos[1]){c.classList.add('robot');c.textContent='🤖';}});count.textContent='명령 '+moves+' / '+r.limit;};
  const panel=document.createElement('div');panel.className='pathpanel';wrap.appendChild(panel);const count=codeTag('','movecount');panel.appendChild(count);
  const arrows=document.createElement('div');arrows.className='arrows';panel.appendChild(arrows);
  [['⬆️',0,-1],['⬅️',-1,0],['➡️',1,0],['⬇️',0,1]].forEach(([icon,dx,dy])=>{const b=document.createElement('button');b.className='arrowbtn';b.textContent=icon;b.onclick=()=>{
    if(G.busy)return;const nx=pos[0]+dx,ny=pos[1]+dy;moves++;if(nx<0||ny<0||nx>=r.size[0]||ny>=r.size[1]||isBlock(nx,ny)){retryVoice();G.wrongs++;pos=r.start.slice();moves=0;paint();return;}
    pos=[nx,ny];paint();if(nx===r.goal[0]&&ny===r.goal[1]){G.busy=true;codeDone(r);}else if(moves>=r.limit){retryVoice();pos=r.start.slice();moves=0;paint();}};arrows.appendChild(b);});
  const reset=document.createElement('button');reset.className='resetbtn';reset.textContent='↻ 처음부터';reset.onclick=()=>{if(G.busy)return;pos=r.start.slice();moves=0;paint();};panel.appendChild(reset);paint();codeQ(r);
};

ENGINES.loop=function(r){const box=codeBox();box.appendChild(codeTag('긴 코드','codetag'));box.appendChild(codeTag(r.code,'codefocus compact'));codeChoices(box,r.opts,r.a,()=>codeDone(r));codeQ(r);};
ENGINES.condition=function(r){const box=codeBox();box.appendChild(codeTag(r.rule,'rulecard'));box.appendChild(codeTag(r.qe,'codefocus compact'));codeChoices(box,r.opts,r.a,()=>codeDone(r));codeQ(r);};

ENGINES.debug=function(r){
  const box=codeBox();box.appendChild(codeTag('목표: '+r.goal,'goalstrip'));
  if(r.bad<0){const line=document.createElement('div');line.className='programline';r.program.forEach((x,i)=>{const s=codeTag((i+1)+'. '+x,'programstep');line.appendChild(s);});box.appendChild(line);codeChoices(box,r.opts,r.a,()=>codeDone(r));}
  else{const line=document.createElement('div');line.className='programline';box.appendChild(line);r.program.forEach((text,i)=>{const b=document.createElement('button');b.className='programstep button';b.textContent=(i+1)+'. '+text;b.dataset.i=i;b.onclick=()=>{if(G.busy)return;if(i===r.bad){G.busy=true;line.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');b.classList.add('found');codeDone(r);}else{b.classList.add('bad','off');retryVoice();if(++G.wrongs>=2)line.children[r.bad].classList.add('hint');}};line.appendChild(b);});}codeQ(r);
};

ENGINES.memory=function(r){
  const box=codeBox(),flow=document.createElement('div');flow.className='memoryflow';
  const start=codeTag(r.name+'\n'+r.start,'memorybox');start.style.whiteSpace='pre-line';flow.appendChild(start);flow.appendChild(codeTag(r.op||'바꾸기','opcard'));flow.appendChild(codeTag('?','memorybox result'));box.appendChild(flow);
  codeChoices(box,r.opts,r.a,()=>codeDone(r));codeQ(r);
};
ENGINES.event=function(r){const box=codeBox();box.appendChild(codeTag('시작 신호','codetag'));box.appendChild(codeTag(r.trigger,'trigger'));box.appendChild(codeTag('⬇ 어떤 행동?','flowlabel'));codeChoices(box,r.opts,r.a,()=>codeDone(r));codeQ(r);};
ENGINES.project=function(r){const box=codeBox();box.appendChild(codeTag(r.stage,'stagebadge'));codeChoices(box,r.opts,r.a,()=>codeDone(r));codeQ(r);};
