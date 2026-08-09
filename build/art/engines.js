/* 퍼블릭 도메인 명화 감상 엔진. science/code.html 공통 화면과 TTS를 사용한다. */
function artData(key){ return D.artworks[key] || {}; }
function artMeta(key){
  const a=artData(key), wrap=document.createElement('span'); wrap.className='artmeta';
  wrap.innerHTML='<b>'+a.title+'</b><br>'+a.artist+' · '+a.year+
    '<span class="artcredit">AIC 소장 · 퍼블릭 도메인 · Wikimedia Commons</span>';
  return wrap;
}
function artQuestion(text,key){
  $('simg').classList.remove('art-hidden'); setImg(key); const a=artData(key); $('simg').alt=a.title||'명화';
  bubble(text); $('sbubble').appendChild(artMeta(key));
}
function artExplain(text,key){
  bubble(text); if(key) $('sbubble').appendChild(artMeta(key)); correctVoice(text,roundDone);
}
function artBox(){
  const pa=$('parea'); pa.innerHTML=''; const box=document.createElement('div'); box.className='artbox'; pa.appendChild(box); return box;
}
function artChoices(opts,answer,onOk){
  const row=document.createElement('div'); row.className='artchoices';
  opts.forEach(item=>{
    const b=document.createElement('button'); b.className='artchoice'; b.dataset.value=String(item.value);
    if(item.color){const sw=document.createElement('span');sw.className='swatch';sw.style.background=item.color;b.appendChild(sw);}
    else if(item.icon){const icon=document.createElement('span');icon.className='ai';icon.textContent=item.icon;b.appendChild(icon);}
    const label=document.createElement('span');label.textContent=item.label;b.appendChild(label);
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
  artQuestion(r.q,r.art);const box=artBox();box.appendChild(artChoices(r.opts,r.ans,()=>artExplain(r.fact,r.art)));speak(r.q);
};
ENGINES.palette=function(r){
  artQuestion(r.q,r.art);const box=artBox(),hint=document.createElement('div');hint.className='artprompt';hint.textContent='그림과 색 조각을 비교해 봐!';box.appendChild(hint);
  box.appendChild(artChoices(r.opts,r.ans,()=>artExplain(r.fact,r.art)));speak(r.q);
};
ENGINES.memory=function(r){
  artQuestion('먼저 그림을 조용히 살펴보자. 준비되면 보기 시작을 눌러!',r.art);const box=artBox();
  const count=document.createElement('div');count.className='lookcount';count.textContent='👀 천천히 보기';box.appendChild(count);
  const start=document.createElement('button');start.className='lookbtn';start.textContent='👁 5초 보고 퀴즈 시작';box.appendChild(start);
  start.onclick=()=>{
    if(G.busy)return;G.busy=true;start.disabled=true;let n=5;count.textContent=n+'초';
    const tick=()=>{n--;if(n>0){count.textContent=n+'초';later(tick,1000);return;}
      $('simg').classList.add('art-hidden');bubble(r.q);count.textContent='무엇을 보았을까?';start.remove();G.busy=false;
      box.appendChild(artChoices(r.opts,r.ans,()=>{$('simg').classList.remove('art-hidden');artExplain(r.fact,r.art);}));speak(r.q);
    };later(tick,1000);
  };
};
ENGINES.compare=function(r){
  artQuestion(r.q,r.a);const box=artBox();box.appendChild(secondArtwork(r.b));
  box.appendChild(artChoices(r.opts,r.ans,()=>artExplain(r.fact,r.a)));speak(r.q);
};
ENGINES.curate=function(r){
  artQuestion(r.q,r.a);const box=artBox(),hint=document.createElement('div');hint.className='curatorhint';hint.textContent='둘 다 좋은 답 · 눈에 보이는 이유를 말해 봐';box.appendChild(hint);
  const row=document.createElement('div');row.className='curatechoices';
  [r.a,r.b].forEach(key=>{const a=artData(key),b=document.createElement('button');b.className='curatebtn';
    const im=document.createElement('img');im.src=IMG[key]||'';im.alt=a.title;b.appendChild(im);b.appendChild(document.createTextNode(a.title));
    b.onclick=()=>{if(G.busy)return;G.busy=true;row.querySelectorAll('button').forEach(x=>x.disabled=true);b.style.outline='calc(.45*var(--u)) solid #8f5ec2';setImg(key);$('simg').alt=a.title;artExplain(r.fact,key);};row.appendChild(b);});
  box.appendChild(row);speak(r.q);
};
