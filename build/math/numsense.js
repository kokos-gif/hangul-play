/* ============================================================
   레벨 4 엔진 3종 — 수 감각 (만 5~6세, ③은 1학년 도전)
   근거 : Siegler & Ramani 2008·2009(일자 숫자판), Siegler & Booth 2004(수직선 어림),
          CGI·CCSS 1.OA.1(문제 유형). PLAN.md 레벨 4 참조.
   build_math.py 가 engines.js 뒤에 이어 붙인다 — engines.js 의 pick·miss3·fallbackArt 와
   code.html 의 speak·praise·bubble·numRow·choices·roundDone·later·G·D 를 그대로 쓴다.
   ============================================================ */
fallbackArt({s31:['🎲🔢', '#fff1c9'], s32:['📏🚩', '#e6f2ff'], s33:['📖➕', '#e9f7ee']});

function nel(tag, cls, text, parent){
  const e = document.createElement(tag);
  if(cls) e.className = cls;
  if(text !== undefined) e.textContent = text;
  if(parent) parent.appendChild(e);
  return e;
}
/* 음성 끝에 이어서 할 일. 화면이 바뀐 뒤(뒤로 가기)에는 실행하지 않는다 */
const thenL = fn => () => later(fn, 0);

/* ── 31. 숫자길 보드게임 ──
   1~10(뒤에는 1~20) 칸이 한 줄로 놓인 판. 아이가 칸을 하나씩 누르면 그 칸의 수를 읽어 준다.
   연구에서 효과가 난 조건(일자판·칸마다 수 말하기)을 그대로 따른다. 원형·뱀 모양 판은 쓰지 않는다. */
const DIE_DOTS = {1:[[50,50]], 2:[[27,27],[73,73]], 3:[[24,24],[50,50],[76,76]]};
function dieFace(box, v){
  box.innerHTML = '';
  if(!v) return nel('span', 'dicon', '🎲', box);       /* 굴리기 전 : 주사위 그림 */
  (DIE_DOTS[v] || []).forEach(p => {
    const d = nel('i', 'ddot', undefined, box);
    d.style.left = p[0] + '%'; d.style.top = p[1] + '%';
  });
}
ENGINES.board = function(r, easy){
  const B = easy ? D.boardEasy : D.board[r], L = D.l4;
  const pa = $('parea');
  pa.innerHTML = '';
  const board = nel('div', 'bboard', undefined, pa);
  const cw = Math.min(7, 92/(B.n + 1) - .35);
  board.style.setProperty('--cw', `calc(${cw.toFixed(2)}*var(--u))`);
  const cells = [nel('div', 'bcell bhome', '🏠', board)];
  for(let i = 1; i <= B.n; i++) cells.push(nel('button', 'bcell', String(i), board));
  const me = nel('span', 'btok me', '🐻'), rb = B.race ? nel('span', 'btok rb', '🐰') : null;
  let pos = B.start, rpos = B.start, steps = 0, phase = 'intro', turns = 0, preds = 0, rolled = 0;
  const put = () => {
    cells[pos].appendChild(me);
    if(rb) cells[rpos].appendChild(rb);
    for(let i = 1; i <= B.n; i++) cells[i].classList.toggle('past', i <= pos);
  };
  put();
  const ctl = nel('div', 'bctl', undefined, pa);
  const die = nel('button', 'bdie', undefined, ctl);
  dieFace(die, 0);

  cells.forEach((c, i) => {
    if(!i) return;
    c.onclick = () => {
      if(phase !== 'step' || G.busy || i === pos) return;
      /* 1~20 판은 칸이 손가락보다 작다 : 앞쪽 칸 어디를 눌러도 한 칸만 간다(칸마다 수를 듣는 것은 그대로).
         칸을 잘못 누른 것은 손이 미끄러진 것일 수 있어 다시 하는 판에 세지 않는다 */
      const ok = i === pos + 1 || (B.n > 10 && i > pos);
      if(!ok){
        cells[pos + 1].classList.add('hintc');
        c.classList.remove('shk'); void c.offsetWidth; c.classList.add('shk');
        buzz();
        return speak(L.oneByOne);
      }
      const to = pos + 1;
      cells[to].classList.remove('hintc');
      pos = to; steps--; put();
      beep(520 + to*12, .08);
      if(steps > 0) return speak(nativeSay(to));
      phase = 'wait'; G.busy = true;
      speak(nativeSay(to), thenL(afterMe));
    };
  });
  die.onclick = () => {
    if(phase !== 'roll' || G.busy) return;
    G.busy = true; phase = 'rolling'; die.classList.remove('ask');
    const d = Math.min(pick(B.die), B.n - pos);
    let k = 0;
    const spin = () => {
      if(k++ < 6){ dieFace(die, 1 + (k % 3)); beep(300 + k*40, .04); return later(spin, 90); }
      dieFace(die, d);
      speak(L.go[d], thenL(() => afterRoll(d)));
    };
    spin();
  };

  function waitRoll(){
    phase = 'roll'; G.busy = false;
    die.classList.add('ask');
    bubble(L.roll);
    if(rolled++ < 1) speak(L.roll);
  }
  function afterRoll(d){
    if(B.pred && preds < 2){
      preds++;
      bubble(L.predQ);
      const slot = nel('div', 'bpred', undefined, ctl);
      slot.appendChild(numRow(choices(pos + d, Math.max(1, pos), B.n), pos + d, () => {
        speak(L.predOk, thenL(() => { slot.remove(); startStep(d); }));
      }));
      G.busy = false;
      return speak(L.predQ);
    }
    startStep(d);
  }
  let stepSaid = false;
  function startStep(d){
    steps = d; phase = 'step'; G.busy = false;
    bubble(L.step);
    if(!stepSaid){ stepSaid = true; speak(L.step); }
  }
  function afterMe(){
    turns++;
    if(B.race) return later(rabbitTurn, 300);           /* 끝낼지는 토끼 차례 뒤에 정한다 */
    if(pos === B.n){ chime(); return speak(L.goal, roundDone); }
    waitRoll();
  }
  function rabbitTurn(){
    const d = Math.min(pick(B.die), B.n - rpos);
    bubble(L.rabbit);
    const hop = k => {
      if(k >= d) return later(() => (turns >= 3 || pos === B.n || rpos === B.n) ? raceAsk() : waitRoll(), 400);
      rpos++; put(); beep(700, .06);
      later(() => hop(k + 1), 380);
    };
    if(turns === 1) speak(L.rabbit, thenL(() => hop(0)));
    else hop(0);
  }
  function raceAsk(){
    if(rpos === pos){ rpos += rpos < B.n ? 1 : -1; put(); }   /* 같은 칸이면 비교할 수 없으니 토끼를 한 칸 옮긴다 */
    bubble(L.raceQ);
    die.style.display = 'none';
    const row = nel('div', 'wbtns', undefined, ctl);
    [['me', '🐻', pos], ['rb', '🐰', rpos]].forEach(([k, em, p]) => {
      const b = nel('button', 'wbtn bwho', em, row);
      b.onclick = () => {
        if(G.busy) return;
        if(p < Math.max(pos, rpos)) return miss3(b);
        G.busy = true; chime();
        speak(L.raceFact, roundDone);
      };
    });
    G.busy = false;
    speak(L.raceQ);
  }

  /* 시작 : 토끼와 번갈아 가는 판 안내 → 중간 출발이면 그 칸의 수 → 주사위 */
  G.busy = true;
  const intro = [];
  if(B.race) intro.push(L.race);
  if(B.start > 0){ cells[B.start].classList.add('hintc'); intro.push(nativeSay(B.start), L.startHere); }
  const go = k => {
    if(k >= intro.length){ cells[B.start].classList.remove('hintc'); return waitRoll(); }
    speak(intro[k], thenL(() => go(k + 1)));
  };
  go(0);
};

/* ── 32. 수직선 어디쯤? ──
   양 끝(0, 10 또는 20)만 적힌 줄에서 수가 있을 곳을 한 번 누른다. 틀리면 방향만 알려 준다.
   맞히면 눈금과 수가 모두 드러나 '같은 간격'을 보여 준다. 마지막 판은 거꾸로(깃발 → 수). */
ENGINES.line = function(r, easy){
  const S = easy ? D.lineEasy : D.line[r], L = D.l4, max = S.max;
  const t = pick(S.t), tol = max === 10 ? .75 : 1.5;
  const pa = $('parea');
  pa.innerHTML = '';
  const card = nel('div', 'lcard', S.flag ? '?' : String(t), pa);
  const box = nel('div', 'lbox', undefined, pa);
  const bar = nel('div', 'lbar', undefined, box);
  nel('b', '', '0', nel('span', 'lend l', undefined, bar));
  nel('b', '', String(max), nel('span', 'lend r', undefined, bar));
  const at = v => (v/max*100).toFixed(2) + '%';
  const tick = (v, label, cls) => {
    const k = nel('span', 'ltick' + (cls ? ' ' + cls : ''), undefined, bar);
    k.style.left = at(v);
    if(label) nel('b', '', label, k);
    return k;
  };
  if(S.ticks) for(let v = 1; v < max; v++) tick(v, '', 'faint');
  let midShown = !!S.mid, faintShown = !!S.ticks;
  if(S.mid) tick(max/2, String(max/2), 'mid');
  const reveal = () => {
    bar.querySelectorAll('.ltick').forEach(k => k.remove());
    for(let v = 1; v < max; v++) tick(v, String(v), v === t ? 'hit' : 'all');
  };
  const flag = v => {
    const f = nel('span', 'lflag', '🚩', bar);
    f.style.left = at(v);
    return f;
  };

  if(S.flag){
    card.classList.add('q');
    flag(t);
    const opts = [t];
    [4, -4, 8, -8, 3, -3].forEach(d => { if(opts.length < 3 && t + d >= 0 && t + d <= max) opts.push(t + d); });
    pa.appendChild(numRow(shuffle(opts), t, () => {
      card.textContent = String(t); card.classList.remove('q');
      reveal(); chime();
      speak(digitSay(t), () => speak(L.lineFact, roundDone));
    }));
    bubble(L.flagQ);
    return speak(L.flagQ);
  }

  let last = null;
  box.addEventListener('pointerdown', e => {
    if(G.busy) return;
    e.preventDefault();
    const rc = bar.getBoundingClientRect();
    const v = Math.max(0, Math.min(max, (e.clientX - rc.left)/rc.width*max));
    if(last) last.classList.add('old');
    last = flag(v);
    if(Math.abs(v - t) <= tol){
      G.busy = true;
      last.style.left = at(t);
      reveal(); chime();
      const fact = t*2 === max ? L.mid[max] : (r === 3 || r === 6) ? L.lineFact : null;
      return speak(digitSay(t), () => fact ? speak(fact, roundDone) : praise(roundDone));
    }
    miss3(last, v < t ? L.right : L.left);
    if(G.wrongs >= 2 && !midShown){ midShown = true; tick(max/2, String(max/2), 'mid'); }
    if(G.wrongs >= 3 && !faintShown){                     /* 희미한 눈금은 한 번만 그린다 */
      faintShown = true;
      for(let k = 1; k < max; k++) if(k*2 !== max) tick(k, '', 'faint');
    }
  });
  bubble(L.lineQ);
  G.busy = true;
  speak(digitSay(t), thenL(() => { G.busy = false; speak(L.lineQ); }));
};

/* ── 33. 이야기 문제 여러 모양 ──
   이야기대로 물건을 직접 만들어 본다(CGI 의 직접 모델링). 앱은 셈을 대신하지 않는다:
   더하기형은 '지금 모두 몇'(이어 세기), 빼기형은 '남은 수'(거꾸로 세기)만 읽어 주고,
   답이 되는 수는 아이가 반짝이는 것을 세어 고른다. 답하면 ▢ 가 들어간 식이 채워진다. */
ENGINES.story4 = function(r, easy){
  const S = easy ? D.story4Easy[D.story4[r].t] : D.story4[r], L = D.l4;
  const pa = $('parea');
  pa.innerHTML = '';
  bubble(S.text);
  const area = nel('div', 'sarea', undefined, pa);
  const bottom = nel('div', 'sbottom', undefined, pa);
  let done = false;
  const finish = () => {
    if(done) return;
    done = true; G.busy = true;
    later(ask, 500);
  };
  const item = (em, cls, parent) => nel('span', 'sitem' + (cls ? ' ' + cls : ''), em, parent);
  const build = {
    add(){
      const box = nel('div', 'sbox', undefined, area);
      for(let i = 0; i < S.start; i++) item(S.item, '', box);
      const src = nel('button', 'ssrc', S.item, area);
      nel('b', '', '➕', src);
      let n = S.start;
      src.onclick = () => {
        if(G.busy || done) return;
        n++; item(S.item, 'new pop', box); beep(600, .06);
        if(n >= S.total){ src.classList.add('off'); speak(nativeSay(n), thenL(finish)); }
        else speak(nativeSay(n));
      };
    },
    sep(){
      const box = nel('div', 'sbox', undefined, area);
      let n = S.start;
      for(let i = 0; i < S.start; i++){
        const it = item(S.item, 'tap', box);
        it.onclick = () => {
          if(G.busy || done || it.classList.contains('gone')) return;
          it.classList.add('gone', 'new'); n--; beep(400, .06);
          if(n <= S.left){ speak(nativeSay(n), thenL(finish)); }
          else speak(nativeSay(n));
        };
      }
    },
    cmp(){
      /* 위아래로 짝을 지어 세로줄로 잇는다. 줄이 없는 위쪽 것이 '더 많은 만큼' */
      const grid = nel('div', 'cgrid', undefined, area);
      const lab = nel('div', 'ccol', undefined, grid);
      nel('span', 'clab', S.who[0], lab); nel('span', 'clink', '', lab); nel('span', 'clab', S.who[1], lab);
      let k = 0;
      for(let i = 0; i < S.big; i++){
        const col = nel('div', 'ccol' + (i < S.small ? ' paired' : ''), undefined, grid);
        const a = item(S.item, i < S.small ? '' : 'tap', col);
        nel('span', 'clink', '', col);
        if(i < S.small) item(S.item, '', col);
        else nel('span', 'sitem empty', '', col);
        a.onclick = () => {
          if(G.busy || done || a.classList.contains('new')) return;
          if(i < S.small) return miss3(a, L.pairWrong);
          a.classList.add('new'); k++; beep(600, .06);
          if(k >= S.big - S.small) finish();
        };
      }
    },
    part(){
      const box = nel('div', 'sbox', undefined, area);
      for(let i = 0; i < S.red; i++) item(S.item, '', box);
      let n = S.red;
      for(let i = S.red; i < S.whole; i++){
        const q = item('❓', 'tap qm', box);
        q.onclick = () => {
          if(G.busy || done || !q.classList.contains('qm')) return;
          q.classList.remove('qm', 'tap'); q.classList.add('new', 'pop'); q.textContent = S.item2;
          n++; beep(600, .06);
          if(n >= S.whole){ speak(nativeSay(n), thenL(finish)); }
          else speak(nativeSay(n));
        };
      }
    },
    start(){
      area.classList.add('side');          /* 주머니와 꺼낸 자리를 나란히 */
      const bag = nel('div', 'sbox bag', undefined, area);
      const out = nel('div', 'sbox out', undefined, area);
      let k = 0;
      for(let i = 0; i < S.total; i++){
        const isNew = i >= S.total - S.added;
        const it = item(S.item, isNew ? 'tap spark' : '', bag);
        it.onclick = () => {
          if(G.busy || done || it.parentNode === out) return;
          if(!isNew) return miss3(it, L.startWrong);
          it.classList.remove('spark'); it.classList.add('new');
          out.appendChild(it); k++; beep(400, .06);
          if(k >= S.added){
            bag.querySelectorAll('.sitem').forEach(x => x.classList.add('new'));
            out.querySelectorAll('.sitem').forEach(x => x.classList.remove('new'));
            finish();
          }
        };
      }
    },
  };
  build[S.t]();

  function ask(){
    bubble(S.q);
    area.classList.add('asking');
    bottom.appendChild(numRow(choices(S.ans, 1, 10), S.ans, () => {
      const eq = nel('div', 'seqn', undefined, bottom);
      S.eq.split('▢').forEach((part, i) => {
        if(i) nel('b', 'pop', String(S.ans), eq);
        eq.appendChild(document.createTextNode(part));
      });
      bottom.querySelector('.numrow').remove();
      chime();
      speak(S.fact, roundDone);
    }));
    G.busy = false;
    speak(S.q);
  }

  /* 시작 : 이야기 → 할 일 안내. 안내가 끝나기 전에는 누르지 않게 한다 */
  G.busy = true;
  speak(S.text, thenL(() => {
    bubble(S.text + '\n\n' + S.do);
    G.busy = false;
    speak(S.do);
  }));
};
