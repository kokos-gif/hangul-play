/* AI 탐험대 전용 엔진. science/code.html의 공통 진행·TTS·오류회복 위에 추가한다. */
function aiBox(){
  const pa=$('parea'); pa.innerHTML='';
  const box=document.createElement('div'); box.className='aibox'; pa.appendChild(box); return box;
}
function aiCard(text, cls){
  const d=document.createElement('div'); d.className=cls||'aicard'; d.textContent=text; return d;
}
function aiChoices(box, items, answer, done){
  const row=document.createElement('div'); row.className='aichoices';
  items.forEach((label,index)=>{
    const b=document.createElement('button'); b.className='aichoice'; b.textContent=label;
    b.dataset.value=String(label); b.dataset.index=String(index);
    b.onclick=()=>{
      if(G.busy) return;
      const ok=typeof answer==='number' ? index===answer : String(label)===String(answer);
      if(ok){
        G.busy=true; row.querySelectorAll('button').forEach(x=>x.classList.add('off'));
        b.classList.remove('off','hint'); b.classList.add('good'); done();
      }else{
        b.classList.add('bad','off'); retryVoice();
        if(++G.wrongs>=2) row.querySelectorAll('button').forEach((x,i)=>{
          if((typeof answer==='number' ? i===answer : x.dataset.value===String(answer))) x.classList.add('hint');
        });
      }
    };
    row.appendChild(b);
  });
  box.appendChild(row); return row;
}
function aiQuestion(r){ bubble(r.q); speak(r.q); }
function finishAI(r){ correctVoice(r.fact,roundDone); }

ENGINES.pick=function(r){
  const box=aiBox(); box.appendChild(aiCard(r.qe,'aifocus'));
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.match=function(r){
  const box=aiBox();
  const cap=aiCard('무엇을 받을까?','aitag'); box.appendChild(cap);
  box.appendChild(aiCard(r.qe,'aifocus'));
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.label=function(r){
  const box=aiBox(); box.appendChild(aiCard('이름표 붙이기','aitag'));
  const card=aiCard(r.qe,'traincard'); card.innerHTML='<span>'+r.qe+'</span><small>?</small>'; box.appendChild(card);
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.rule=function(r){
  const box=aiBox(); box.appendChild(aiCard('학습 예시','aitag'));
  box.appendChild(aiCard(r.train,'trainstrip'));
  const arrow=aiCard('↓ 새 자료','aiarrow'); box.appendChild(arrow);
  box.appendChild(aiCard(r.qe,'aifocus small'));
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.test=function(r){
  const box=aiBox();
  const row=document.createElement('div'); row.className='testflow';
  const a=aiCard(r.train,'flowcard'); const ar=aiCard('➜','flowarrow'); const q=aiCard(r.qe,'flowcard new');
  row.appendChild(a); row.appendChild(ar); row.appendChild(q); box.appendChild(row);
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.layers=function(r){
  const box=aiBox(), path=document.createElement('div'); path.className='layers';
  r.path.forEach((label,i)=>{
    const layer=document.createElement('div'); layer.className='layer';
    layer.innerHTML='<span>● ● ●</span><b>'+label+'</b>'; path.appendChild(layer);
    if(i<r.path.length-1){const ar=document.createElement('div');ar.className='layerarrow';ar.textContent='➜';path.appendChild(ar);}
  });
  box.appendChild(path); box.appendChild(aiCard(r.qe,'aitag feature'));
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.nextword=function(r){
  const box=aiBox(); box.appendChild(aiCard('많이 본 글의 예','aitag'));
  const examples=document.createElement('div'); examples.className='examples';
  r.examples.forEach(x=>{const s=document.createElement('span');s.textContent=x;examples.appendChild(s);});box.appendChild(examples);
  const stem=document.createElement('div');stem.className='stem';stem.innerHTML='<b>'+r.stem+'</b><i>다음 말은?</i>';box.appendChild(stem);
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.dataset=function(r){
  const box=aiBox(); box.appendChild(aiCard(r.qe,'aifocus tiny'));
  box.appendChild(aiCard('더 골고루 배울 수 있는 자료를 골라요','aitag'));
  const row=document.createElement('div'); row.className='datasets';
  r.sets.forEach((value,index)=>{
    const b=document.createElement('button');b.className='dataset';b.innerHTML='<small>자료 '+(index+1)+'</small><strong>'+value+'</strong>';
    b.onclick=()=>{
      if(G.busy)return;
      if(index===r.a){G.busy=true;row.querySelectorAll('button').forEach(x=>x.classList.add('off'));b.classList.remove('off','hint');b.classList.add('good');finishAI(r);}
      else{b.classList.add('bad','off');retryVoice();if(++G.wrongs>=2)row.children[r.a].classList.add('hint');}
    };row.appendChild(b);
  });box.appendChild(row);aiQuestion(r);
};
ENGINES.verify=function(r){
  const box=aiBox(); box.appendChild(aiCard('AI가 말했어요','aitag warn'));
  box.appendChild(aiCard(r.qe,'aifocus tiny'));
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};
ENGINES.safe=function(r){
  const box=aiBox(); box.appendChild(aiCard(r.qe,'aifocus tiny'));
  box.appendChild(aiCard('안전한 행동을 골라요','aitag safe'));
  aiChoices(box,r.opts,r.a,()=>finishAI(r)); aiQuestion(r);
};

