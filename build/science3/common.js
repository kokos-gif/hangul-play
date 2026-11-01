/* ══ 과학 v3.0 공용 엔진 — 분야별 앱 6개가 함께 쓴다 ══
   science/code.html 셸(진행·음성·재출제) 위에 science/engines.js(v2 실험) 다음으로 붙는다.
   모든 엔진은 r.easy(재출제 판)일 때 더 쉬운 판을 만든다. 정답 뒤에는 정의·원인을 말하는 r.fact 를 읽는다. */
function sDrag(el, targets, drop){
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
      const b = t.getBoundingClientRect();
      return e.clientX >= b.left && e.clientX <= b.right && e.clientY >= b.top && e.clientY <= b.bottom;
    });
    if(t) drop(t);
  };
  el.addEventListener('pointerup', end);
  el.addEventListener('pointercancel', end);
}
function sMiss(el, say){
  if(el){ el.classList.remove('shk'); void el.offsetWidth; el.classList.add('shk'); }
  G.wrongs++;
  if(say){ buzz(); speak(say); } else retryVoice();
}
function sAsk(r){ bubble(r.q); speak(r.q); }
function sDone(fact){ G.busy = true; later(() => correctVoice(fact, roundDone), 300); }
function sEl(tag, cls, text){
  const e = document.createElement(tag);
  if(cls) e.className = cls;
  if(text !== undefined) e.textContent = text;
  return e;
}
/* 그림 + 짧은 이름 카드. 아이는 그림을, 보호자는 이름을 본다 */
function sCard(em, label, cls){
  const c = sEl('div', 'scard' + (cls ? ' ' + cls : ''));
  c.appendChild(sEl('span', 'sem', em));
  if(label) c.appendChild(sEl('small', '', label));
  return c;
}
function sBox(){ const pa = $('parea'); pa.innerHTML = ''; const b = sEl('div', 's3'); pa.appendChild(b); return b; }

/* ── 분류 : 그림을 알맞은 바구니에 끌어 넣는다 (2-PS1-1, K-LS1-1, 2-ESS1-1 등) ── */
ENGINES.bins = function(r){
  const box = sBox();
  const bins = r.bins.map((b, i) => {
    const d = sEl('div', 'sbin'); d.dataset.i = i;
    d.appendChild(sCard(b[0], b[1], 'head'));
    d.appendChild(sEl('div', 'sbody'));
    return d;
  });
  const row = sEl('div', 'sbins'); bins.forEach(b => row.appendChild(b)); box.appendChild(row);
  const items = r.easy ? r.items.filter((it, i) => i < 3) : r.items;
  const pool = sEl('div', 'spool'); box.appendChild(pool);
  let left = items.length;
  shuffle(items.slice()).forEach(it => {
    const c = sCard(it[0]);
    sDrag(c, () => bins, b => {
      if(+b.dataset.i !== it[1]) return sMiss(c);
      c.style.pointerEvents = 'none'; c.classList.add('in');
      b.querySelector('.sbody').appendChild(c);
      tone(520 + (items.length - left)*60, .1, .08, 'triangle');
      if(--left === 0) sDone(r.fact);
    });
    pool.appendChild(c);
  });
  sAsk(r);
};

/* ── 순서 : 섞인 카드를 시간 순서 칸에 놓는다 (달 모양, 자라는 차례, 설계 과정) ── */
ENGINES.seq = function(r){
  const box = sBox();
  const cards = r.easy ? r.cards.slice(0, 3) : r.cards;
  const slots = cards.map((c, i) => { const s = sEl('div', 'sslot'); s.dataset.i = i; s.appendChild(sEl('b', '', i + 1)); return s; });
  const row = sEl('div', 'sslots'); slots.forEach(s => row.appendChild(s)); box.appendChild(row);
  const pool = sEl('div', 'spool'); box.appendChild(pool);
  let left = cards.length;
  shuffle(cards.map((c, i) => [c, i])).forEach(([c, i]) => {
    const el = sCard(c);
    sDrag(el, () => slots, s => {
      if(+s.dataset.i !== i || s.dataset.f) return sMiss(el);
      s.dataset.f = '1'; s.innerHTML = ''; el.style.pointerEvents = 'none'; el.classList.add('in'); s.appendChild(el);
      tone(500 + i*80, .12, .08, 'triangle');
      if(--left === 0) sDone(r.fact);
    });
    pool.appendChild(el);
  });
  sAsk(r);
};

/* ── 보고 고르기 : 장면을 보고 증거가 되는 그림을 고른다 ── */
ENGINES.pick = function(r){
  const box = sBox();
  box.appendChild(sEl('div', 'sscene', r.scene));
  let opts = r.opts.map((o, i) => [o, i]);
  if(r.easy) opts = opts.filter(([o, i]) => i === r.a || i === (r.a + 1) % r.opts.length);
  const row = sEl('div', 'schoices');
  shuffle(opts).forEach(([o, i]) => {
    const b = sCard(o[0], o[1], 'btn');
    b.onclick = () => {
      if(G.busy) return;
      if(i !== r.a) return sMiss(b);
      b.classList.add('good'); sDone(r.fact);
    };
    row.appendChild(b);
  });
  box.appendChild(row);
  sAsk(r);
};

/* ── 짝짓기 : 오른쪽 카드를 끌어 알맞은 왼쪽 짝에 놓는다 (몸의 쓰임, 부모·새끼 행동) ── */
ENGINES.pair = function(r){
  const box = sBox();
  const pairs = r.easy ? r.pairs.slice(0, 2) : r.pairs;
  const lefts = pairs.map((p, i) => {
    const d = sEl('div', 'spairL'); d.dataset.i = i;
    d.appendChild(sCard(p[0])); d.appendChild(sEl('div', 'sdrop'));
    return d;
  });
  const col = sEl('div', 'spairs'); lefts.forEach(l => col.appendChild(l)); box.appendChild(col);
  const pool = sEl('div', 'spool'); box.appendChild(pool);
  let left = pairs.length;
  shuffle(pairs.map((p, i) => [p[1], i])).forEach(([em, i]) => {
    const c = sCard(em);
    sDrag(c, () => lefts, l => {
      if(+l.dataset.i !== i || l.dataset.f) return sMiss(c);
      l.dataset.f = '1'; c.style.pointerEvents = 'none'; c.classList.add('in');
      l.querySelector('.sdrop').appendChild(c);
      tone(560, .1, .08, 'triangle');
      if(--left === 0) sDone(r.fact);
    });
    pool.appendChild(c);
  });
  sAsk(r);
};

/* ── 두 설계·재료 시험 (K-2-ETS1-3, 2-PS1-2, K-PS3-2…) : 하나씩 시험해 막대로 결과를 본 뒤 고른다 ── */
ENGINES.test2 = function(r){
  if(r.predict) return predictTest(r);
  const box = sBox();
  const opts = r.easy ? r.opts.slice(0, 2) : r.opts;
  const row = sEl('div', 'stests');
  let tested = 0, asking = false;
  const best = r.more === false ? Math.min(...opts.map(o => o[2])) : Math.max(...opts.map(o => o[2]));
  opts.forEach(o => {
    const col = sEl('div', 'stest');
    const bar = sEl('div', 'sbar'), fill = sEl('div', 'sfill');
    bar.appendChild(fill);
    const card = sCard(o[0], o[1], 'btn');
    col.append(bar, card);
    card.onclick = () => {
      if(G.busy) return;
      if(asking){
        if(o[2] !== best) return sMiss(card);
        card.classList.add('good'); return sDone(r.fact);
      }
      if(col.dataset.t) return;
      col.dataset.t = '1'; G.busy = true;
      fill.style.height = (o[2]*20) + '%';
      tone(300 + o[2]*90, .5, .07, 'sine');
      later(() => {
        G.busy = false;
        if(++tested === opts.length){ asking = true; row.classList.add('asking'); bubble(r.ask); speak(r.ask); }
      }, 1300);
    };
    row.appendChild(col);
  });
  box.appendChild(row);
  sAsk(r);
};

/* ── 예상하고 확인 (SEP 3) : 먼저 예상을 고르고, 모두 시험한 결과로 확인한다.
   예상은 가설이라 틀려도 틀린 횟수로 세지 않는다 — 결과로 새로 알게 된 것을 말해 준다. ── */
function predictTest(r){
  const box = sBox();
  const opts = r.easy ? r.opts.slice(0, 2) : r.opts;
  const best = Math.max(...opts.map(o => o[2]));
  const row = sEl('div', 'stests asking');
  const cols = opts.map(o => {
    const col = sEl('div', 'stest'), bar = sEl('div', 'sbar'), fill = sEl('div', 'sfill');
    bar.appendChild(fill);
    const card = sCard(o[0], o[1], 'btn');
    col.append(bar, card);
    card.onclick = () => {
      if(G.busy || row.dataset.p) return;
      row.dataset.p = '1'; row.classList.remove('asking'); card.classList.add('good');
      G.busy = true;
      opts.forEach((p, i) => later(() => { cols[i].fill.style.height = (p[2]*20) + '%'; tone(300 + p[2]*90, .4, .07); }, 400 + i*900));
      later(() => {
        const right = o[2] === best;
        cols.forEach(c => { if(c.score === best) c.card.classList.add('good'); });
        speak(right ? D.phrase.predOk : D.phrase.predNo, () => correctVoice(r.fact, roundDone));
      }, 400 + opts.length*900 + 600);
    };
    row.appendChild(col);
    return {fill, card, score:o[2]};
  });
  box.appendChild(row);
  sAsk(r);
}

/* ── 데우기·식히기 변화 (2-PS1-4) : 바꿔 보고, 되돌릴 수 있는지 고른다 ── */
ENGINES.change = function(r){
  const box = sBox();
  const stage = sEl('div', 'schange');
  const obj = sEl('div', 'sobj', r.before);
  stage.appendChild(obj);
  box.appendChild(stage);
  const ctl = sEl('div', 'schoices');
  const act = sCard(r.action[0], r.action[1], 'btn');
  act.onclick = () => {
    if(G.busy) return;
    G.busy = true; act.classList.add('off');
    obj.classList.add('morph');
    tone(240, .6, .07, 'sine');
    later(() => {
      obj.textContent = r.after; obj.classList.remove('morph');
      ctl.innerHTML = '';
      const q2 = D.phrase.backQ;
      [['🔄', D.phrase.backYes, true], ['🚫', D.phrase.backNo, false]].forEach(([em, label, v]) => {
        const b = sCard(em, label, 'btn');
        b.onclick = () => { if(G.busy) return; if(v !== r.back) return sMiss(b); b.classList.add('good'); sDone(r.fact); };
        ctl.appendChild(b);
      });
      G.busy = false; bubble(q2); speak(q2);
    }, 1100);
  };
  ctl.appendChild(act);
  box.appendChild(ctl);
  sAsk(r);
};

/* ── 재기 (SEP 5) : 단위 블록을 물체 옆에 끝까지 이어 놓고 개수를 센다 ── */
ENGINES.measure = function(r){
  const box = sBox();
  const n = r.easy ? Math.min(r.n, 3) : r.n;
  const lane = sEl('div', 'slane');
  const obj = sEl('div', 'sobjbar', r.obj);
  obj.style.width = `calc(${n*5.6}*var(--u))`;
  const track = sEl('div', 'strack');
  track.style.width = `calc(${n*5.6}*var(--u))`;
  lane.append(obj, track);
  box.appendChild(lane);
  const src = sCard(r.unit, '', 'unit');
  box.appendChild(src);
  let placed = 0;
  sDrag(src, () => [track], () => {
    if(placed >= n) return;
    track.appendChild(sEl('div', 'sunit', r.unit));
    placed++;
    tone(440 + placed*40, .08, .07);
    if(placed === n){
      G.busy = true;
      later(() => {
        src.remove();
        bubble(D.phrase.countQ);
        box.appendChild(numPick(n, () => sDone(r.fact)));
        G.busy = false;
        speak(D.phrase.countQ);
      }, 400);
    }
  });
  sAsk(r);
};
function numPick(ans, ok){
  const row = sEl('div', 'schoices');
  shuffle([ans, ans + 1, Math.max(1, ans - 1) === ans ? ans + 2 : ans - 1]).forEach(v => {
    const b = sEl('button', 'snum', v);
    b.onclick = () => { if(G.busy) return; if(v !== ans) return sMiss(b); b.classList.add('good'); ok(); };
    row.appendChild(b);
  });
  return row;
}

/* ── 기록표 (SEP 4, K-ESS2-1) : 하나씩 나오는 관찰을 알맞은 칸에 표시하고 가장 많은 칸을 고른다 ── */
ENGINES.tally = function(r){
  const box = sBox();
  const events = r.easy ? r.events.slice(0, 4) : r.events;
  const show = sEl('div', 'sscene');
  box.appendChild(show);
  const cols = r.cats.map((c, i) => {
    const d = sEl('div', 'scol'); d.dataset.i = i;
    d.appendChild(sCard(c[0], c[1], 'head'));
    d.appendChild(sEl('div', 'smarks'));
    return d;
  });
  const row = sEl('div', 'scols'); cols.forEach(c => row.appendChild(c)); box.appendChild(row);
  let k = 0;
  const next = () => {
    if(k < events.length){ show.textContent = events[k]; show.classList.remove('pop'); void show.offsetWidth; show.classList.add('pop'); return; }
    show.textContent = '📊';
    const counts = cols.map(c => c.querySelector('.smarks').children.length), mx = Math.max(...counts);
    bubble(D.phrase.mostQ); speak(D.phrase.mostQ);
    cols.forEach((c, i) => { c.classList.add('ask'); c.onclick = () => {
      if(G.busy) return;
      if(counts[i] !== mx) return sMiss(c);
      c.classList.add('good'); sDone(r.fact);
    }; });
  };
  cols.forEach((c, i) => c.addEventListener('click', () => {
    if(G.busy || k >= events.length || c.classList.contains('ask')) return;
    const want = r.cats.findIndex(x => x[0] === events[k]);
    if(want !== i) return sMiss(c);
    c.querySelector('.smarks').appendChild(sEl('span', '', '✔'));
    tone(600, .08, .07); k++;
    later(next, 250);
  }));
  next();
  sAsk(r);
};

/* ── 찾기 (SEP 3 관찰, CCC 1 규칙) : 장면에서 목표 그림을 모두 누른다 ── */
ENGINES.spot = function(r){
  const box = sBox();
  const grid = sEl('div', 'sgrid');
  const cells = r.easy ? r.grid.slice(0, 6) : r.grid;
  let left = cells.filter(g => r.targets.indexOf(g) >= 0).length;
  shuffle(cells.slice()).forEach(g => {
    const b = sEl('button', 'scell', g);
    b.onclick = () => {
      if(G.busy || b.classList.contains('good')) return;
      if(r.targets.indexOf(g) < 0) return sMiss(b);
      b.classList.add('good'); tone(620, .1, .08, 'triangle');
      if(--left === 0) sDone(r.fact);
    };
    grid.appendChild(b);
  });
  box.appendChild(grid);
  sAsk(r);
};

/* ── 밀기 (K-PS2-1·2) : 세기를 골라 공을 목표 칸에, 또는 방향을 골라 공을 목표로 보낸다 ── */
ENGINES.push = function(r){
  const box = sBox();
  const field = sEl('div', 'sfield' + (r.mode === 'direction' ? ' dir' : ''));
  const ball = sEl('div', 'sball', '⚽');
  field.appendChild(ball);
  const ctl = sEl('div', 'schoices');
  if(r.mode === 'strength'){
    /* 칸 0~3. goal 칸에 ⭐. 세기 1·2·3 = 1·2·3칸 */
    for(let i = 0; i <= 3; i++){ const z = sEl('div', 'szone' + (i === r.goal ? ' goal' : ''), i === r.goal ? '⭐' : ''); z.style.left = `${i*24 + 4}%`; field.appendChild(z); }
    [['👆', 1], ['✋', 2], ['💪', 3]].forEach(([em, s]) => {
      const b = sCard(em, '', 'btn');
      b.onclick = () => {
        if(G.busy) return;
        G.busy = true; ball.style.left = `${s*24 + 8}%`; tone(200 + s*80, .3, .08, 'triangle');
        later(() => {
          if(s === r.goal) return sDone(r.fact);
          G.wrongs++;                                   /* 공이 출발점에 돌아온 뒤에야 다시 누를 수 있다 */
          later(() => { ball.style.transition = 'none'; ball.style.left = '8%'; void ball.offsetWidth; ball.style.transition = ''; G.busy = false; }, 300);
          speak(s < r.goal ? D.phrase.pushMore : D.phrase.pushLess);
        }, 900);
      };
      ctl.appendChild(b);
    });
  }else{
    /* goal = '⬆️','➡️','⬇️' 중 목표 방향 */
    const dirs = {'⬆️':[0,-1], '➡️':[1,0], '⬇️':[0,1]};
    const g = dirs[r.goal];
    const star = sEl('div', 'starget', '🥅');
    star.style.left = `${50 + g[0]*38}%`; star.style.top = `${50 + g[1]*36}%`;
    field.appendChild(star);
    Object.keys(dirs).forEach(k => {
      const b = sCard(k, '', 'btn');
      b.onclick = () => {
        if(G.busy) return;
        G.busy = true;
        const d = dirs[k];
        ball.style.left = `${50 + d[0]*38}%`; ball.style.top = `${50 + d[1]*36}%`;
        tone(330, .3, .08, 'triangle');
        later(() => {
          if(k === r.goal) return sDone(r.fact);
          G.wrongs++; retryVoice();
          later(() => { ball.style.left = '50%'; ball.style.top = '50%'; later(() => { G.busy = false; }, 800); }, 300);
        }, 800);
      };
      ctl.appendChild(b);
    });
  }
  box.append(field, ctl);
  sAsk(r);
};

/* ── 빛이 있어야 보여요 (1-PS4-2) : 깜깜한 상자에 손전등을 켜야 안의 물체가 보인다 ── */
ENGINES.dark = function(r){
  const box = sBox();
  const room = sEl('div', 'sdark');
  const thing = sEl('div', 'sobj', r.hidden);
  room.appendChild(thing);
  box.appendChild(room);
  const ctl = sEl('div', 'schoices');
  const lamp = sCard('🔦', '', 'btn');
  lamp.onclick = () => {
    if(G.busy) return;
    room.classList.add('lit'); tone(880, .15, .07);
    ctl.innerHTML = '';
    let opts = r.opts.map((o, i) => [o, i]);
    if(r.easy) opts = opts.filter(([o, i]) => i === r.a || i === (r.a + 1) % r.opts.length);
    shuffle(opts).forEach(([o, i]) => {
      const b = sCard(o[0], o[1], 'btn');
      b.onclick = () => { if(G.busy) return; if(i !== r.a) return sMiss(b); b.classList.add('good'); sDone(r.fact); };
      ctl.appendChild(b);
    });
    bubble(D.phrase.darkQ); speak(D.phrase.darkQ);
  };
  ctl.appendChild(lamp);
  box.appendChild(ctl);
  sAsk(r);
};
