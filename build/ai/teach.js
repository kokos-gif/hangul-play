/* ══ v1.1 가르치는 로봇 — PopBots(2019) 처럼 아이가 직접 가르치고 시험한다 ══
   build_ai.py 가 engines.js 뒤에 이어 붙인다.
   카드 = 그림 종류(k) + 색(c). 로봇은 가르친 카드 중 가장 닮은 것의 상자를 고른다.
   색을 먼저 보는 로봇이라(색 다름 2점 · 종류 다름 1점) 한 가지 색만 가르치면 다른 색 카드를 틀린다.
   '로봇은 배운 만큼만 안다'를 아이가 직접 보게 하는 장치다. */
const T_COL = {red:'#ef4444', green:'#22a34a', yellow:'#f5b014', blue:'#3b82f6', purple:'#9b5de5'};
const T_PAIRS = [['apple','ball'], ['fish','bird'], ['flower','leaf']];
const T_NS = 'http://www.w3.org/2000/svg';
const tPick = a => a[Math.floor(Math.random()*a.length)];
const TV = () => D.teach;

function tEl(tag, attrs, parent){
  const e = document.createElementNS(T_NS, tag);
  for(const k in attrs) e.setAttribute(k, attrs[k]);
  if(parent) parent.appendChild(e);
  return e;
}
function thingSVG(kind, col){
  const s = tEl('svg', {viewBox:'0 0 60 60'}), c = T_COL[col];
  const ln = {stroke:'#4a3a2a', 'stroke-width':1.6};
  const add = (tag, a) => tEl(tag, Object.assign({}, ln, a), s);
  if(kind === 'apple'){
    tEl('rect', {x:28.5, y:8, width:3, height:9, rx:1.5, fill:'#7a4a2a'}, s);
    tEl('ellipse', {cx:38, cy:12, rx:7, ry:3.5, fill:'#3fae4f', transform:'rotate(-25 38 12)'}, s);
    add('path', {d:'M30 18 C18 10 6 22 10 36 C13 48 22 54 30 50 C38 54 47 48 50 36 C54 22 42 10 30 18 Z', fill:c});
  }else if(kind === 'ball'){
    add('circle', {cx:30, cy:31, r:22, fill:c});
    tEl('path', {d:'M10 24 Q30 38 50 24 M10 38 Q30 24 50 38', fill:'none', stroke:'#fff', 'stroke-width':3}, s);
  }else if(kind === 'fish'){
    add('path', {d:'M44 30 L58 18 L58 42 Z', fill:c});
    add('ellipse', {cx:26, cy:30, rx:20, ry:13, fill:c});
    tEl('circle', {cx:15, cy:27, r:3, fill:'#222'}, s);
  }else if(kind === 'bird'){
    tEl('path', {d:'M50 18 L58 21 L50 24 Z', fill:'#f59e0b'}, s);
    add('circle', {cx:28, cy:36, r:16, fill:c});
    add('circle', {cx:42, cy:21, r:9, fill:c});
    tEl('circle', {cx:44, cy:19, r:2, fill:'#222'}, s);
    tEl('path', {d:'M18 34 Q28 26 36 38', fill:'none', stroke:'#fff', 'stroke-width':2.5}, s);
  }else if(kind === 'flower'){
    tEl('rect', {x:28.5, y:34, width:3, height:22, fill:'#3fae4f'}, s);
    for(let i = 0; i < 5; i++){
      const a = i*72*Math.PI/180;
      add('circle', {cx:30 + 12*Math.sin(a), cy:24 - 12*Math.cos(a), r:9, fill:c});
    }
    tEl('circle', {cx:30, cy:24, r:6, fill:'#fde68a', stroke:'#4a3a2a', 'stroke-width':1.2}, s);
  }else{
    add('path', {d:'M10 50 C10 24 28 8 52 8 C52 34 36 50 10 50 Z', fill:c});
    tEl('path', {d:'M12 48 L46 14', stroke:'#fff', 'stroke-width':2.5}, s);
  }
  return s;
}
function tCard(card, cls){
  const d = document.createElement('div');
  d.className = 'tcard' + (cls ? ' ' + cls : '');
  d.appendChild(thingSVG(card.k, card.c));
  d._card = card;
  return d;
}
function robotGuess(train, card){
  let best = null, bd = 1e9;
  train.forEach(t => {
    const d = (t.c !== card.c ? 2 : 0) + (t.k !== card.k ? 1 : 0);
    if(d < bd){ bd = d; best = t; }
  });
  return best ? best.box : 0;
}
/* 끌어 놓기 — 수학 v3.0 과 같은 방식(포인터 잡기 → 놓은 자리의 상자를 찾는다) */
function tDrag(el, targets, drop){
  el.style.touchAction = 'none';
  let id = null, sx = 0, sy = 0, moved = false;
  el.addEventListener('pointerdown', e => {
    if(G.busy || id !== null) return;
    e.preventDefault();
    id = e.pointerId; sx = e.clientX; sy = e.clientY; moved = false;
    try{ el.setPointerCapture(id); }catch(_){}
    el.classList.add('lift');
  });
  el.addEventListener('pointermove', e => {
    if(e.pointerId !== id) return;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    if(Math.abs(dx) + Math.abs(dy) > 8) moved = true;
    el.style.transform = `translate(${dx}px,${dy}px)`;
  });
  const end = e => {
    if(e.pointerId !== id) return;
    id = null;
    el.classList.remove('lift'); el.style.transform = '';
    if(!moved || G.busy || e.type === 'pointercancel') return;
    const t = targets().find(t => {
      const r = t.getBoundingClientRect();
      return e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
    });
    if(t) drop(t);
  };
  el.addEventListener('pointerup', end);
  el.addEventListener('pointercancel', end);
}
function tMiss(el, say){
  if(el){ el.classList.remove('shk'); void el.offsetWidth; el.classList.add('shk'); }
  G.wrongs++;
  if(say){ buzz(); speak(say); } else retryVoice();
}

/* 판 만들기. test = 로봇이 맞힐 카드(T 상자 소속, 색 ct).
   wrong : T 상자 예시는 한 가지 다른 색만, ct 색 예시는 다른 상자에만 → 로봇이 틀린다.
   그 밖 : T 상자 예시에 ct 색이 있다 → 로봇이 맞힌다. fix = 고치기용 후보(첫 장이 정답). */
function tScenario(n, wrong){
  const pair = shuffle(tPick(T_PAIRS).slice()), cols = shuffle(Object.keys(T_COL));
  const tb = Math.random() < .5 ? 0 : 1, ct = cols[0];
  const test = {k:pair[tb], c:ct, box:tb};
  const nm = Math.ceil(n/2), no = n - nm, train = [];
  if(wrong){
    for(let i = 0; i < nm; i++) train.push({k:pair[tb], c:cols[1], box:tb});
    train.push({k:pair[1-tb], c:ct, box:1-tb});
    for(let i = 1; i < no; i++) train.push({k:pair[1-tb], c:cols[2 + i % 3], box:1-tb});
  }else{
    train.push({k:pair[tb], c:ct, box:tb});
    for(let i = 1; i < nm; i++) train.push({k:pair[tb], c:cols[1 + i % 2], box:tb});
    for(let i = 0; i < no; i++) train.push({k:pair[1-tb], c:cols[3 + i % 2], box:1-tb});
  }
  const fix = [{k:pair[tb], c:ct, box:tb}, {k:pair[1-tb], c:cols[3], box:1-tb}, {k:pair[tb], c:cols[1], box:tb}];
  return {pair, test, train, fix};
}

ENGINES.teach = function(r){
  const mode = r.easy ? 'sort' : r.mode, n = r.easy ? 2 : (r.n || 4);
  const cause = mode === 'why' ? (r.cause || tPick(['var','label','blur'])) : null;
  const S = tScenario(n, !r.easy && (r.wrong || cause === 'var'));
  const pa = $('parea');
  pa.innerHTML = '';
  const wrap = document.createElement('div'); wrap.className = 'teach';
  const top = document.createElement('div'); top.className = 'tboxes';
  const boxes = S.pair.map((k, i) => {
    const b = document.createElement('div'); b.className = 'tbox'; b.dataset.i = i;
    const h = document.createElement('div'); h.className = 'thead'; h.appendChild(thingSVG(k, 'yellow'));
    const body = document.createElement('div'); body.className = 'tbody';
    b.append(h, body);
    return b;
  });
  const robot = document.createElement('div'); robot.className = 'trobot';
  robot.innerHTML = '<div class="tbot">🤖</div><div class="tthink"></div>';
  top.append(boxes[0], robot, boxes[1]);
  const pool = document.createElement('div'); pool.className = 'tpool';
  const ctl = document.createElement('div'); ctl.className = 'tctl';
  wrap.append(top, pool, ctl);
  pa.appendChild(wrap);

  const trained = [];
  const put = (card, el, i) => {
    card.box = i;
    if(trained.indexOf(card) < 0) trained.push(card);
    el._card = card;
    boxes[i].querySelector('.tbody').appendChild(el);
    el.classList.add('in');
    tone(520 + trained.length*50, .1, .08, 'triangle');
  };
  const ask = q => { bubble(q); speak(q); };
  const done = fact => { chime(); speak(fact, roundDone); };

  /* 아이가 카드를 상자에 넣는다(종류가 다른 상자면 다시). 흐린 가짜 카드는 받지 않는다 */
  function trainPhase(cards, q, onDone, blurDecoys){
    ask(q);
    pool.innerHTML = '';
    let left = cards.length;
    const list = cards.map(c => ({c, blur:false})).concat((blurDecoys || []).map(c => ({c, blur:true})));
    shuffle(list).forEach(({c, blur}) => {
      const el = tCard(c, blur ? 'blur' : '');
      pool.appendChild(el);
      tDrag(el, () => boxes, b => {
        const i = +b.dataset.i;
        if(blur) return tMiss(el, TV().blurBad);
        if(c.k !== S.pair[i]) return tMiss(el);
        el.style.pointerEvents = 'none';
        put(Object.assign({}, c), el, i);
        if(--left === 0){
          G.busy = true;
          pool.querySelectorAll('.blur').forEach(x => x.classList.add('gone'));
          later(onDone, 500);
        }
      });
    });
  }
  /* 로봇이 시험 카드를 생각하고 상자 하나를 고른다. force 가 있으면 그 상자를 보여 준다(흐린 그림 판) */
  function robotTest(card, onShown, force){
    G.busy = true;
    bubble(TV().testGo);
    speak(TV().testGo, () => {
      const th = robot.querySelector('.tthink');
      th.innerHTML = ''; th.appendChild(tCard(card, 'small'));
      robot.classList.add('think');
      later(() => {
        robot.classList.remove('think');
        const g = force === undefined ? robotGuess(trained, card) : force;
        boxes.forEach(b => b.classList.remove('pick'));
        if(g >= 0) boxes[g].classList.add('pick');
        tone(660, .15, .08);
        later(() => onShown(g), 500);
      }, 1200);
    });
  }
  function judge(card, g, onRight, onWrong){
    ask(TV().judgeQ);
    ctl.innerHTML = '';
    const ok = g === card.box;
    [['⭕ 맞았어', true], ['❌ 틀렸어', false]].forEach(([t, v]) => {
      const b = document.createElement('button');
      b.className = 'aichoice'; b.textContent = t;
      b.onclick = () => {
        if(G.busy) return;
        if(v !== ok) return tMiss(b);
        G.busy = true; ctl.innerHTML = '';
        if(ok) onRight(); else onWrong();
      };
      ctl.appendChild(b);
    });
    G.busy = false;
  }
  /* 틀린 걸 본 뒤 : 새 예시를 넣을 때마다 다시 시험한다. 첫 후보(같은 색·같은 종류)를 넣으면 맞힌다 */
  function fixPhase(){
    ask(TV().fixQ);
    pool.innerHTML = '';
    shuffle(S.fix.slice()).forEach(c => {
      const el = tCard(c);
      pool.appendChild(el);
      tDrag(el, () => boxes, b => {
        const i = +b.dataset.i;
        if(c.k !== S.pair[i]) return tMiss(el);
        el.style.pointerEvents = 'none';
        put(Object.assign({}, c), el, i);
        robotTest(S.test, g => {
          if(g === S.test.box) return done(TV().fixed);
          G.busy = false;
          ask(TV().still);
        });
      });
    });
    G.busy = false;
  }
  const testThenJudge = () => robotTest(S.test, g => judge(S.test, g, () => done(TV().right), fixPhase));

  if(mode === 'sort') return trainPhase(S.train, TV().sortQ, testThenJudge);
  if(mode === 'blur'){
    const decoys = S.train.slice(0, Math.max(1, Math.floor(S.train.length/2))).map(c => Object.assign({}, c));
    return trainPhase(S.train, TV().blurQ, () => speak(TV().blurFact, testThenJudge), decoys);
  }
  if(mode === 'unknown'){
    /* 배우지 않은 종류를 보여 주면 로봇은 그래도 두 상자 중 하나를 고른다 */
    const other = T_PAIRS.find(p => p.indexOf(S.pair[0]) < 0);
    const stranger = {k:tPick(other), c:S.test.c, box:-1};
    return trainPhase(S.train, TV().sortQ, () => {
      bubble(TV().unknownQ);
      speak(TV().unknownQ, () => robotTest(stranger, g => judge(stranger, g, null, () => done(TV().unknownFact))));
    });
  }

  /* mislabel·why : 이미 가르친 상자로 시작한다. 시험 카드와 똑같은 예시(T 상자 소속)를 떼어 둔다 */
  const twin = S.train.find(c => c.box === S.test.box && c.c === S.test.c);
  S.train.filter(c => c !== twin).forEach(c => { const card = Object.assign({}, c); put(card, tCard(card), c.box); });
  boxes.forEach(b => b.querySelectorAll('.tcard').forEach(x => { x.style.pointerEvents = 'none'; }));

  if(mode === 'mislabel'){
    /* 쌍둥이 카드를 다른 상자에 잘못 넣어 둔다 — 아이가 찾아 옮기면 로봇이 맞힌다 */
    const bad = Object.assign({}, twin), badEl = tCard(bad);
    put(bad, badEl, 1 - S.test.box);
    ask(TV().mislabelQ);
    boxes.forEach(b => b.querySelectorAll('.tcard').forEach(x => {
      x.style.pointerEvents = '';
      tDrag(x, () => boxes, bx => {
        const i = +bx.dataset.i, from = +x.closest('.tbox').dataset.i;
        if(i === from) return;
        if(x !== badEl) return tMiss(x);
        put(bad, x, i);
        boxes.forEach(b2 => b2.querySelectorAll('.tcard').forEach(y => { y.style.pointerEvents = 'none'; }));
        G.busy = true; chime();
        speak(TV().mislabelFact, testThenJudge);
      });
    }));
    return;
  }

  /* why : 세 까닭 중 하나 때문에 로봇이 틀린다. 아이가 까닭을 고르면 고쳐서 다시 시험한다 */
  let bad = null;
  if(cause === 'label' && twin){ bad = Object.assign({}, twin); put(bad, tCard(bad), 1 - S.test.box); }
  if(cause === 'var' && twin){ const card = Object.assign({}, twin); put(card, tCard(card), twin.box); }  /* var 는 wrong 구성이라 twin 이 없다 */
  if(cause === 'blur'){ wrap.classList.add('blurred'); if(twin){ const card = Object.assign({}, twin); put(card, tCard(card), twin.box); } }
  robotTest(S.test, () => {
    ask(TV().whyQ);
    ctl.innerHTML = '';
    [['🌈 여러 색이 없어요', 'var'], ['🏷️ 이름표가 틀렸어요', 'label'], ['🌫️ 그림이 흐려요', 'blur']].forEach(([t, v]) => {
      const b = document.createElement('button');
      b.className = 'aichoice'; b.textContent = t;
      b.onclick = () => {
        if(G.busy) return;
        if(v !== cause) return tMiss(b);
        G.busy = true; ctl.innerHTML = '';
        speak({var:TV().whyVar, label:TV().whyLabel, blur:TV().whyBlur}[cause], () => {
          if(cause === 'blur') wrap.classList.remove('blurred');
          if(cause === 'label') put(bad, [...boxes[1 - S.test.box].querySelectorAll('.tcard')].find(x => x._card === bad), S.test.box);
          if(cause === 'var'){ const card = Object.assign({}, S.test); put(card, tCard(card), S.test.box); }
          later(() => robotTest(S.test, () => done(TV().fixed)), 400);
        });
      };
      ctl.appendChild(b);
    });
    G.busy = false;
  }, cause === 'blur' ? 1 - S.test.box : undefined);
};
