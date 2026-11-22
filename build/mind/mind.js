/* ══ 마음과 생활 v1.0 엔진 — 과학 셸(science/code.html) + science3/common.js 도우미 위에 붙는다 ══
   아이는 글을 못 읽는다 : 보기는 하나씩 반짝이며 읽어 주고, 다 읽기 전에도 누를 수 있다.
   모든 엔진은 r.easy(두 번 틀린 판의 재출제)일 때 더 쉬운 판을 만든다. 설계는 build/mind/PLAN.md. */

const mPick = a => a[Math.floor(Math.random()*a.length)];

/* 보기 카드를 차례로 반짝이며 읽는다. 아이가 하나를 누르면(다른 소리가 나면) 읽기는 멈춘다 */
function mRead(cards, labels){
  const ep = G.epoch;
  let k = 0;
  const clear = () => cards.forEach(c => c.classList.remove('reading'));
  const step = () => {
    if(G.epoch !== ep) return;
    clear();
    if(k >= cards.length) return;
    const c = cards[k];
    c.classList.add('reading');
    speak(labels[k++], () => later(step, 180));
  };
  step();
  return clear;
}

/* 보기 고르기 공통 (vchoose · tom). multi 면 좋은 것을 모두 골라야 끝난다. why[번호] 는 틀린 까닭 */
function mChoose(box, r){
  let idx = r.opts.map((o, i) => i);
  let need = r.multi ? r.a.slice() : null;
  if(r.easy){                                            /* 쉬운 판 : 정답 하나 + 틀린 것 하나 */
    const good = r.a[0], bad = idx.find(i => r.a.indexOf(i) < 0);
    idx = bad === undefined ? [good] : [good, bad];
    if(need) need = [good];
  }
  idx = shuffle(idx);
  const row = sEl('div', 'schoices mopts');
  const got = new Set();
  let stopRead = () => {};
  const cards = idx.map(i => {
    const o = r.opts[i];
    const c = sCard(o[0], r.quiet ? '' : o[1], 'btn');   /* quiet : 이름표 없이 얼굴만 */
    c.onclick = () => {
      if(G.busy || c.classList.contains('good')) return;
      stopRead();
      if(r.a.indexOf(i) < 0 || (need && need.indexOf(i) < 0)) return sMiss(c, r.why && r.why[String(i)]);
      c.classList.add('good');
      if(!need) return sDone(r.fact);
      got.add(i);
      if(need.every(x => got.has(x))) return sDone(r.fact);
      tone(660, .12, .08, 'triangle');
      speak(D.phrase.more);
    };
    row.appendChild(c);
    return c;
  });
  box.appendChild(row);
  bubble(r.q);
  G.busy = true;
  /* 보기 이름이 곧 정답인 판(quiet)은 읽어 주지 않는다 — 읽으면 얼굴 대신 소리를 보고 고르게 된다 */
  speak(r.q, () => later(() => { G.busy = false; if(!r.quiet) stopRead = mRead(cards, idx.map(i => r.opts[i][1])); }, 250));
}

/* ── 보기 고르기 : 얼굴·상황·방법 ── */
ENGINES.vchoose = function(r){
  const box = sBox();
  if(r.scene) box.appendChild(sEl('div', 'sscene', r.scene));
  mChoose(box, r);
};

/* ── 그림 이야기 (마음 이론) : 장면을 한 줄씩 읽고 묻는다.
   그릇 안의 물건은 아이에게 보이게 그린다 — 아이는 알고, 이야기 속 친구는 모르는 상황을 만들려고. ── */
function tomScene(stage, f, withDoor){
  stage.innerHTML = '';
  if(withDoor){
    const door = sEl('div', 'tdoor');
    door.appendChild(sEl('span', 'tdi', '🚪'));
    f.away.forEach(a => door.appendChild(sEl('span', 'tch away', a)));
    stage.appendChild(door);
  }
  const main = sEl('div', 'tmain');
  const ch = sEl('div', 'tchars');
  f.chars.forEach(c => ch.appendChild(sEl('span', 'tch', c)));
  main.appendChild(ch);
  if(f.props.length){
    const pr = sEl('div', 'tprops');
    f.props.forEach(p => pr.appendChild(sEl('span', 'tp', p)));
    main.appendChild(pr);
  }
  if(f.conts.length){
    const ct = sEl('div', 'tconts');
    f.conts.forEach(([em, it]) => {
      const b = sEl('div', 'tcont');
      b.appendChild(sEl('span', 'tce', em));
      b.appendChild(sEl('span', 'tin', it || ''));
      ct.appendChild(b);
    });
    main.appendChild(ct);
  }
  stage.appendChild(main);
  stage.classList.remove('pop'); void stage.offsetWidth; stage.classList.add('pop');
}
ENGINES.tom = function(r){
  const box = sBox();
  const stage = sEl('div', 'tstage');
  box.appendChild(stage);
  const withDoor = r.frames.some(f => f.away.length);
  let k = 0;
  G.busy = true;
  const next = () => {
    if(k >= r.frames.length) return mChoose(box, r);
    const f = r.frames[k++];
    tomScene(stage, f, withDoor);
    bubble(f.say);
    speak(f.say, () => later(next, r.easy ? 900 : 600));   /* 다시 하는 판은 장면을 조금 더 오래 보여 준다 */
  };
  next();
};

/* 가만히 있어도 판이 끝나지 않게 : 눌러야 할 것의 절반도 못 맞히면 두 번 틀린 판처럼 끝에 느린 판으로 한 번 더 낸다.
   놓친 것 하나하나는 꾸짖지 않는다(소리도 내지 않는다) — 판이 끝날 때 한 번만 센다. */
function mEnough(hits, need, fact){
  if(hits*2 < need) G.wrongs = Math.max(G.wrongs, 2);
  sDone(fact);
}

/* ── 누르기·참기 (Go/No-Go) : 그림이 하나씩 나온다. 참아야 할 때 누른 것은 바로 알려 준다 ── */
function mLegend(box, go, nogo){
  const lg = sEl('div', 'glegend');
  const part = (sign, list, cls) => {
    const p = sEl('div', 'gl ' + cls);
    p.appendChild(sEl('b', '', sign));
    list.forEach(e => p.appendChild(sEl('span', '', e)));
    lg.appendChild(p);
  };
  part('👆', go, 'go');
  if(nogo.length) part('✋', nogo, 'no');
  box.appendChild(lg);
}
ENGINES.gonogo = function(r){
  const box = sBox();
  const n = r.easy ? Math.max(5, r.n - 3) : r.n, ms = r.easy ? Math.round(r.ms*1.5) : r.ms;
  mLegend(box, r.go, r.nogo);
  const pad = sEl('button', 'gpad');
  box.appendChild(pad);
  const nNo = r.nogo.length ? Math.max(2, Math.round(n*.3)) : 0;
  let seq = shuffle(Array.from({length:n}, (_, i) => i < nNo ? 'no' : 'go'));
  const first = seq.indexOf('go');                      /* 첫 그림은 누르는 그림으로 */
  if(first > 0){ seq[first] = seq[0]; seq[0] = 'go'; }
  for(let i = 2; i < seq.length; i++){                  /* 참기가 세 번 이어지지 않게 */
    if(seq[i] === 'no' && seq[i-1] === 'no' && seq[i-2] === 'no'){
      const j = seq.indexOf('go', i);
      if(j > 0){ seq[j] = 'no'; seq[i] = 'go'; }
    }
  }
  let i = -1, cur = null, tapped = false, hits = 0;
  pad.addEventListener('pointerdown', e => {
    e.preventDefault();
    if(!cur || tapped) return;
    tapped = true;
    if(cur === 'go'){ hits++; pad.classList.add('hit'); tone(880, .1, .08, 'triangle'); }
    else{ pad.classList.add('oops'); G.wrongs++; buzz(); }
  });
  const run = () => {
    if(++i >= n){ cur = null; return mEnough(hits, n - nNo, r.fact); }
    cur = seq[i]; tapped = false;
    pad.className = 'gpad show';
    pad.textContent = mPick(cur === 'go' ? r.go : r.nogo);
    later(() => {
      if(cur === 'no' && !tapped){ pad.classList.add('held'); tone(523, .1, .06, 'sine'); }
      later(() => { cur = null; pad.className = 'gpad'; pad.textContent = ''; later(run, 380); }, 220);
    }, ms);
  };
  bubble(r.q);
  G.busy = true;
  speak(r.q, () => later(() => speak(D.phrase.ready, () => later(run, 500)), 300));
};

/* ── 반대로 누르기 (낮-밤 과제) : 해가 나오면 달 단추를 누른다. 첫 누름만 센다 ── */
ENGINES.daynight = function(r){
  const box = sBox();
  const n = r.easy ? Math.max(4, r.n - 2) : r.n, ms = r.easy ? Math.round(r.ms*1.5) : r.ms;
  const pad = sEl('div', 'gpad dn');
  box.appendChild(pad);
  const row = sEl('div', 'dnbtns');
  const answers = r.pairs.map(p => p[1]);
  const btns = answers.map(a => {
    const b = sEl('button', 'dnbtn', a);
    b.dataset.a = a;
    row.appendChild(b);
    return b;
  });
  box.appendChild(row);
  const seq = shuffle(Array.from({length:n}, (_, i) => r.pairs[i % r.pairs.length]));
  let i = -1, cur = null, step = 0, hits = 0;
  btns.forEach(b => b.addEventListener('pointerdown', e => {
    e.preventDefault();
    if(!cur) return;
    const p = cur; cur = null;
    if(b.dataset.a === p[1]){ hits++; b.classList.add('hit'); tone(880, .1, .08, 'triangle'); }
    else{ b.classList.add('oops'); G.wrongs++; buzz(); }
    later(() => { btns.forEach(x => x.classList.remove('hit', 'oops')); nextOne(); }, 450);
  }));
  const nextOne = () => {
    pad.textContent = ''; pad.className = 'gpad dn';
    later(run, 350);
  };
  const run = () => {
    if(++i >= n) return mEnough(hits, n, r.fact);
    cur = seq[i];
    const mine = ++step;
    pad.textContent = cur[0]; pad.className = 'gpad dn show';
    later(() => { if(cur && step === mine){ cur = null; nextOne(); } }, ms);   /* 누르지 않으면 넘어간다 */
  };
  bubble(r.q);
  G.busy = true;
  speak(r.q, () => later(() => speak(D.phrase.ready, () => later(run, 500)), 300));
};
