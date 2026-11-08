/* ============================================================
   레벨 3 엔진 10종 — 모양·규칙 탐험 (만 5~6세)
   근거 : CCSS K.G·K.MD, Clements·Sarama 학습궤적, IES 실천 지침 (PLAN.md 참조)
   build_math.py 가 code.html 의 SHAPES_JS 자리에 그대로 끼워 넣는다. code.html 의 공용 함수
   (speak·praise·bubble·roundDone·later·shuffle·numRow 등)와 G·D 를 그대로 쓴다.
   문제는 판마다 새로 만든다 — 같은 그림을 외워서 맞히지 않게.
   ============================================================ */
const SVGNS = 'http://www.w3.org/2000/svg';
function svgEl(tag, attrs, parent){
  const e = document.createElementNS(SVGNS, tag);
  for(const k in attrs) e.setAttribute(k, attrs[k]);
  if(parent) parent.appendChild(e);
  return e;
}
/* 메뉴 그림(s21~s30)이 아직 없으면 그림문자 카드를 그려 대신 쓴다. ComfyUI 삽화가 생기면 그쪽이 우선이다. */
const L3_ART = {s21:['🔍🔺', '#fff1c9'], s22:['⭐📐', '#efe4ff'], s23:['📏🔺', '#e6f4dc'], s24:['🏠🚀', '#ffe3d6'],
                s25:['📦⚽', '#dff1ff'], s26:['🐻📦', '#ffe9ec'], s27:['🍎🍌🍎', '#fff0d8'], s28:['🥁🔔', '#e2e8ff'],
                s29:['🔴🔵', '#e9f7ee'], s30:['⚖️💧', '#e6f2ff']};
function fallbackArt(ART){
for(const k in ART){
  if(IMG[k]) continue;
  try{
    const c = document.createElement('canvas');
    c.width = 512; c.height = 384;
    const x = c.getContext('2d');
    x.fillStyle = ART[k][1]; x.fillRect(0, 0, 512, 384);
    x.font = '150px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
    const w = x.measureText(ART[k][0]).width;          /* 그림문자 셋이면 넘치므로 줄인다 */
    if(w > 450) x.font = Math.floor(150*450/w) + 'px sans-serif';
    x.fillText(ART[k][0], 256, 200);
    IMG[k] = c.toDataURL('image/png');
  }catch(e){}
}
}
fallbackArt(L3_ART);
const pick = a => a[Math.floor(Math.random()*a.length)];
const rnd = (a, b) => a + Math.random()*(b - a);
const PALETTE = ['#ff6b6b','#4a90e2','#f5b014','#3fb87f','#a77be0','#ff8f2e'];

/* 틀림 공통 : 흔들고 틀린 횟수를 센다(재출제 판단). 안내 문장이 있으면 그걸 말한다. */
function miss3(el, say){
  if(el){ el.classList.remove('shk'); void el.offsetWidth; el.classList.add('shk'); }
  G.wrongs++;
  if(say){ buzz(); speak(say); } else retryVoice();
}
function hitIn(el, x, y){
  const r = el.getBoundingClientRect();
  return x >= r.left && x <= r.right && y >= r.top && y <= r.bottom;
}
function svgPoint(svg, x, y){
  const p = svg.createSVGPoint(); p.x = x; p.y = y;
  return p.matrixTransform(svg.getScreenCTM().inverse());
}

/* 끌어 놓기 공통. 손을 뗀 자리의 대상(targets)을 찾아 drop(대상, x, y, el)을 부른다.
   clone:true 면 원본은 그 자리에 두고 복제본을 끈다(무한 조각 상자). 움직임 없이 떼면 tap. */
function makeDrag(el, o){
  el.style.touchAction = 'none';
  let id = null, sx = 0, sy = 0, moved = false, ghost = null;
  const reset = () => {
    id = null;
    if(!ghost) return;
    ghost.classList.remove('lift'); ghost.style.transform = '';
    if(ghost !== el) ghost.remove();
    ghost = null;
  };
  el.addEventListener('pointerdown', e => {
    if(G.busy || id !== null) return;
    e.preventDefault();
    id = e.pointerId; sx = e.clientX; sy = e.clientY; moved = false;
    try{ el.setPointerCapture(id); }catch(_){}
    if(o.clone){
      const r = el.getBoundingClientRect();
      ghost = el.cloneNode(true); ghost.classList.add('ghost');
      ghost.style.left = r.left + 'px'; ghost.style.top = r.top + 'px';
      ghost.style.width = r.width + 'px'; ghost.style.height = r.height + 'px';
      document.body.appendChild(ghost);
    }else ghost = el;
    ghost.classList.add('lift');
  });
  el.addEventListener('pointermove', e => {
    if(e.pointerId !== id || !ghost) return;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    if(Math.abs(dx) + Math.abs(dy) > 8) moved = true;
    ghost.style.transform = `translate(${dx}px,${dy}px)`;
  });
  el.addEventListener('pointerup', e => {
    if(e.pointerId !== id) return;
    const x = e.clientX, y = e.clientY, wasMoved = moved;
    reset();
    if(!wasMoved){ if(o.tap && !G.busy) o.tap(); return; }
    if(G.busy) return;
    const ts = typeof o.targets === 'function' ? o.targets() : o.targets;
    const t = ts.find(t => hitIn(t, x, y));
    if(t) o.drop(t, x, y, el);
  });
  el.addEventListener('pointercancel', e => { if(e.pointerId === id) reset(); });
}

/* ── 모양 그리기 (SVG 0~100 좌표) ──
   크기·방향·비율을 일부러 흔든다. 전형적인 모습만 보면 '비스듬한 세모는 세모가 아니다'라고
   배운다(Clements et al., 1999). 네모는 정사각형만이 아니라 곧은 선 넷인 모양 전체다. */
const TRI_FORMS = [
  [[50,8],[92,88],[8,88]],       // 바로 선 세모
  [[14,12],[14,88],[90,88]],     // 직각 세모
  [[8,78],[94,58],[34,12]],      // 비스듬한 세모
  [[6,72],[94,72],[64,28]],      // 납작한 세모
  [[42,4],[64,96],[30,96]],      // 길쭉한 세모
];
const QUAD_FORMS = [
  [[14,14],[86,14],[86,86],[14,86]],     // 정사각형
  [[4,30],[96,30],[96,70],[4,70]],       // 가로 직사각형
  [[30,4],[70,4],[70,96],[30,96]],       // 세로 직사각형
  [[26,22],[74,22],[96,80],[4,80]],      // 사다리꼴
  [[50,4],[92,50],[50,96],[8,50]],       // 마름모
];
function regular(n, r){
  const a = [];
  for(let i = 0; i < n; i++){
    const t = -Math.PI/2 + i*2*Math.PI/n;
    a.push([50 + r*Math.cos(t), 50 + r*Math.sin(t)]);
  }
  return a;
}
function shapePts(kind){
  if(kind === 'tri') return pick(TRI_FORMS);
  if(kind === 'sq') return pick(QUAD_FORMS);
  if(kind === 'pent') return regular(5, 44);
  if(kind === 'hex') return regular(6, 44);
  return [[50,6],[92,92],[50,64],[8,92]];   /* dart : 뾰족하지만 선이 넷 — '뾰족하면 세모' 오개념 확인용 */
}
const ptStr = p => p[0].toFixed(1) + ' ' + p[1].toFixed(1);
const lerp = (a, b, t) => [a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t];

/* 흠 있는 모양 : gap = 한 변 가운데가 끊김, curve = 한 변이 바깥으로 구부러짐 (Satlow & Newcombe, 1998) */
function polyPath(pts, flaw){
  const n = pts.length, k = Math.floor(Math.random()*n);
  if(flaw === 'gap'){
    const a = pts[k], b = pts[(k+1) % n];
    let d = 'M' + ptStr(lerp(a, b, .64)) + ' L' + ptStr(b);
    for(let i = 2; i <= n; i++) d += ' L' + ptStr(pts[(k+i) % n]);
    return d + ' L' + ptStr(lerp(a, b, .36));
  }
  const cx = pts.reduce((s, p) => s + p[0], 0)/n, cy = pts.reduce((s, p) => s + p[1], 0)/n;
  let d = 'M' + ptStr(pts[0]);
  for(let i = 0; i < n; i++){
    const a = pts[i], b = pts[(i+1) % n];
    if(flaw === 'curve' && i === k){
      const m = lerp(a, b, .5), nx = a[1] - b[1], ny = b[0] - a[0], len = Math.hypot(nx, ny) || 1;
      const sg = (m[0]-cx)*nx + (m[1]-cy)*ny > 0 ? 1 : -1;
      d += ' Q' + ptStr([m[0] + sg*nx/len*24, m[1] + sg*ny/len*24]) + ' ' + ptStr(b);
    }else d += ' L' + ptStr(b);
  }
  return d + ' Z';
}
const CIRC_GAP = 'M 88.2 61.8 A 40 40 0 1 1 88.2 38.2';          /* 끊긴 동그라미 */
const CIRC_POINT = 'M 50 6 L 79 47 A 34 34 0 1 1 21 47 Z';       /* 물방울 : 뾰족한 곳 하나 */

/* spec = {kind, pts?, rot, color, flaw, r} — 채움은 옅게, 테두리는 굵게(끊긴 곳이 보이도록) */
function shapeSVG(spec, cls){
  const s = svgEl('svg', {viewBox:'-14 -14 128 128', class: cls || 'shp'});
  const g = svgEl('g', {transform:`rotate(${(spec.rot || 0).toFixed(0)} 50 50)`}, s);
  const st = {fill:spec.color, 'fill-opacity':spec.fo || .28, stroke:spec.color, 'stroke-width':7,
              'stroke-linejoin':'round', 'stroke-linecap':'round'};
  if(spec.kind === 'circ'){
    if(spec.flaw) svgEl('path', Object.assign({d: spec.flaw === 'gap' ? CIRC_GAP : CIRC_POINT}, st), g);
    else svgEl('circle', Object.assign({cx:50, cy:50, r: spec.r || 40}, st), g);
  }else svgEl('path', Object.assign({d: polyPath(spec.pts || shapePts(spec.kind), spec.flaw)}, st), g);
  return s;
}

/* ── 21. 모양 탐정 (K.G.2) : 진짜 세모·네모·동그라미를 모두 찾는다.
   진짜 = 돌아가고 길쭉한 것까지, 가짜 = 끊기거나 구부러진 같은 계열, 그 밖 = 다른 모양 ── */
ENGINES.shapeFind = function(r, easy){
  const T = ['tri','sq','circ','tri','sq','circ','tri','sq'][r % 8];
  const pa = $('parea');
  pa.innerHTML = '';
  bubble(D.l3.findQ[T]);
  const total = easy ? 4 : 6, nTrue = easy ? 2 : 3, nFake = easy ? 0 : (r < 3 ? 1 : 2);
  const items = [];
  for(let i = 0; i < nTrue; i++) items.push({kind:T, ok:true, rot: i === 0 ? 0 : rnd(-70, 70)});
  for(let i = 0; i < nFake; i++)
    items.push({kind:T, ok:false, rot:rnd(-40, 40), flaw: T === 'circ' ? pick(['gap','point']) : pick(['gap','curve'])});
  const others = shuffle({tri:['sq','circ','dart','pent'], sq:['tri','circ','pent','hex'], circ:['tri','sq','hex','pent']}[T].slice());
  for(let i = 0; items.length < total; i++) items.push({kind:others[i], ok:false, rot:rnd(-50, 50)});
  const grid = document.createElement('div');
  grid.className = 'shgrid';
  let left = nTrue;
  shuffle(items).forEach(it => {
    const b = document.createElement('button');
    b.className = 'shbtn';
    const sv = shapeSVG({kind:it.kind, rot:it.rot, flaw:it.flaw, color:pick(PALETTE), r:rnd(30, 44)});
    sv.style.width = sv.style.height = (64 + Math.random()*36).toFixed(0) + '%';
    b.appendChild(sv);
    b.onclick = () => {
      if(G.busy || b.classList.contains('found')) return;
      if(!it.ok) return miss3(b, it.flaw ? D.l3[it.flaw] : D.l3.fact[T]);   /* 다른 모양 : 정의를 다시 들려준다 */
      b.classList.add('found');
      beep(620 + (nTrue - left)*140, .15, 'triangle');
      if(--left) return;
      G.busy = true;
      later(() => {
        chime();
        speak(D.l3.fact[T], (r === 3 || r === 6) ? () => speak(D.l3.turned, roundDone) : roundDone);
      }, 350);
    };
    grid.appendChild(b);
  });
  pa.appendChild(grid);
  speak(D.l3.findQ[T]);
};

/* ── 22. 뾰족한 곳·곧은 선 (K.G.4, 1.G.1) : 꼭짓점을 직접 눌러 세고, 변 수가 같다는 걸 본다 ── */
ENGINES.corners = function(r, easy){
  const kind = easy ? pick(['tri','sq']) : ['tri','sq','tri','sq','pent','tri','sq','hex'][r % 8];
  const pts = shapePts(kind), n = pts.length;
  const rot = (easy || r === 0) ? 0 : rnd(-35, 35), color = pick(PALETTE);
  const pa = $('parea');
  pa.innerHTML = '';
  bubble(D.l3.cornerQ);
  const sv = svgEl('svg', {viewBox:'-14 -14 128 128', class:'bigshp'});
  const g = svgEl('g', {transform:`rotate(${rot.toFixed(0)} 50 50)`}, sv);
  svgEl('path', {d:polyPath(pts, null), fill:color, 'fill-opacity':.25, stroke:color, 'stroke-width':5,
                 'stroke-linejoin':'round'}, g);
  const sides = svgEl('g', {}, g);
  let cnt = 0;
  pts.forEach(p => {
    /* 누를 자리는 보이지 않는다 — 고리가 보이면 개수를 그냥 셀 수 있다 */
    const hit = svgEl('circle', {cx:p[0], cy:p[1], r:13, class:'vhit'}, g);
    hit.addEventListener('pointerdown', e => {
      e.preventDefault();
      if(G.busy || hit.classList.contains('on')) return;
      hit.classList.add('on');
      speak(nativeSay(++cnt));
      if(cnt === n){ G.busy = true; later(ask, 800); }
    });
  });
  pa.appendChild(sv);
  speak(D.l3.cornerQ);
  function ask(){
    bubble(D.l3.cornerN);
    G.busy = false;
    pa.appendChild(numRow(choices(n, 3, 7), n, () => speak(D.l3.sideGo, () => later(() => side(0), 200))));
    speak(D.l3.cornerN);
  }
  function side(i){
    svgEl('line', {x1:pts[i][0], y1:pts[i][1], x2:pts[(i+1) % n][0], y2:pts[(i+1) % n][1],
                   stroke:'#ffb000', 'stroke-width':9, 'stroke-linecap':'round'}, sides);
    speak(nativeSay(i + 1), () => {
      if(i + 1 < n) later(() => side(i + 1), 150);
      else{ chime(); speak(D.l3.sideFact[n], roundDone); }
    });
  }
};

/* ── 23. 막대로 만들기 (K.G.5) : 빈 변에 길이가 맞는 곧은 막대를 끌어 놓는다.
   뒤 판은 점만 주고 모든 변을 아이가 만든다(부분으로 모양 만들기). ── */
const STICK_FORMS = [
  [[50,10],[90,80],[10,80]],          // 세모
  [[18,18],[82,18],[82,82],[18,82]],  // 네모
  [[16,12],[16,86],[84,86]],          // 직각 세모
  [[6,28],[94,28],[94,74],[6,74]],    // 긴 네모
  [[50,4],[78,92],[22,92]],           // 길쭉한 세모
  [[28,20],[72,20],[94,80],[6,80]],   // 사다리꼴
];
ENGINES.sticks = function(r, easy){
  const dots = !easy && r >= 6;
  const pts = dots ? STICK_FORMS[r === 6 ? 0 : 1] : STICK_FORMS[easy ? pick([0, 1]) : r % 6];
  const n = pts.length;
  const sides = pts.map((a, i) => { const b = pts[(i+1) % n]; return {a, b, len:Math.hypot(b[0]-a[0], b[1]-a[1]), done:true}; });
  const nMiss = dots ? n : (easy || r < 3 ? 1 : 2);
  shuffle(sides.slice()).slice(0, nMiss).forEach(s => { s.done = false; });
  const q = dots ? D.l3.stickDots : D.l3.stickQ;
  const pa = $('parea');
  pa.innerHTML = '';
  bubble(q);
  const sv = svgEl('svg', {viewBox:'-8 -8 116 116', class:'stickbd'});
  sides.forEach(s => {
    s.line = svgEl('line', {x1:s.a[0], y1:s.a[1], x2:s.b[0], y2:s.b[1], 'stroke-linecap':'round'}, sv);
    if(s.done) s.line.setAttribute('class', 'sside');
    else if(!dots) s.line.setAttribute('class', 'sgap');
  });
  pts.forEach(p => svgEl('circle', {cx:p[0], cy:p[1], r:4, fill:'#7a4a12'}, sv));
  pa.appendChild(sv);

  /* 막대 1단위 = 판 1단위 (판 30u / 116) — 막대와 빈 변의 길이를 눈으로 비교할 수 있다 */
  const K = 30/116;
  const miss = sides.filter(s => !s.done);
  const mx = Math.max(...miss.map(s => s.len)), mn = Math.min(...miss.map(s => s.len));
  const sticks = miss.map(s => ({len:s.len}));
  sticks.push({len:Math.min(mx*1.45, 135)}, {len:mn*.56});
  if(!easy && r >= 3) sticks.push({len:(mx + mn)/2, curve:true});
  const tray = document.createElement('div');
  tray.className = 'stray';
  shuffle(sticks).forEach(st => {
    const el = document.createElement('div');
    el.className = 'stick' + (st.curve ? ' curve' : '');
    el.style.width = `calc(${(st.len*K).toFixed(2)}*var(--u))`;
    if(st.curve){
      const c = svgEl('svg', {viewBox:'0 0 100 40', preserveAspectRatio:'none'}, el);
      svgEl('path', {d:'M4 34 Q50 -18 96 34', fill:'none', stroke:'#9a6a3a', 'stroke-width':9, 'stroke-linecap':'round'}, c);
    }
    makeDrag(el, {targets:[sv], drop:(t, x, y) => {
      if(st.curve) return miss3(el, D.l3.curve);
      const cand = sides.filter(s => !s.done && Math.abs(s.len - st.len)/s.len < .12);
      if(!cand.length) return miss3(el, D.l3.stickLen);
      const p = svgPoint(sv, x, y);
      const mid = s => Math.hypot((s.a[0]+s.b[0])/2 - p.x, (s.a[1]+s.b[1])/2 - p.y);
      const s = cand.sort((u, v) => mid(u) - mid(v))[0];
      s.done = true; s.line.setAttribute('class', 'sside');
      el.remove();
      beep(560, .12, 'triangle');
      if(sides.every(s => s.done)){
        G.busy = true;
        later(() => { chime(); speak(D.l3.sideFact[n], roundDone); }, 300);
      }
    }});
    tray.appendChild(el);
  });
  pa.appendChild(tray);
  speak(q);
};

/* ── 24. 모양 퍼즐 (K.G.6, 1.G.2) : 학습궤적의 그림 만들기 → 모양 합치기 → 바꿔 끼우기.
   판 글자 : '#' 네모 한 칸, '0'~'3' 직각 세모 반 칸(직각 모서리 0 왼아래 1 왼위 2 오른위 3 오른아래), '.' 빈칸.
   '#' 칸은 네모 하나 또는 짝이 맞는 세모 둘((o+2)%4)로 채울 수 있다. ── */
const PUZZLES = [
  {rows:['30','##']},                         // 집
  {rows:['.30.','2##1']},                     // 배
  {rows:['301','210']},                       // 물고기
  {rows:['.30.','3##0','.##.']},              // 나무
  {rows:['.30.','.##.','.##.','3##0']},       // 로켓
  {rows:['30.30','#####']},                   // 성
  {rows:['##'], tri:true},                    // 세모로 네모 둘
  {rows:['30','##'], tri:true},               // 세모만으로 집
];
const TRI_CORNERS = [[[0,1],[0,0],[1,1]], [[0,0],[1,0],[0,1]], [[1,0],[1,1],[0,0]], [[1,1],[0,1],[1,0]]];
const triPts = (o, x, y, s) => TRI_CORNERS[o].map(c => ptStr([(x + c[0])*s, (y + c[1])*s])).join(' ');
ENGINES.puzzle = function(r, easy){
  const P = PUZZLES[easy ? 0 : r % 8], rows = P.rows, H = rows.length, W = rows[0].length, S = 10;
  const outline = easy || r < 3;                     /* 앞 판은 조각 자리 선이 보인다 */
  const q = P.tri ? D.l3.puzTri : D.l3.puzQ;
  const pa = $('parea');
  pa.innerHTML = '';
  bubble(q);
  const cell = Math.min(40/W, 28/H);
  const sv = svgEl('svg', {viewBox:`-1 -1 ${W*S + 2} ${H*S + 2}`, class:'puzbd'});
  sv.style.width = `calc(${(W*cell).toFixed(2)}*var(--u))`;
  sv.style.height = `calc(${(H*cell).toFixed(2)}*var(--u))`;
  const sil = {fill:'#eadfc8'};
  if(outline) Object.assign(sil, {stroke:'#b49a6a', 'stroke-width':.6, 'stroke-dasharray':'1.5 1'});
  const state = rows.map(row => row.split('').map(() => ({sq:false, tris:[]})));
  rows.forEach((row, y) => row.split('').forEach((c, x) => {
    if(c === '#') svgEl('rect', Object.assign({x:x*S, y:y*S, width:S, height:S}, sil), sv);
    else if(c !== '.') svgEl('polygon', Object.assign({points:triPts(+c, x, y, S)}, sil), sv);
  }));
  const layer = svgEl('g', {}, sv);
  pa.appendChild(sv);

  const tray = document.createElement('div');
  tray.className = 'ptray';
  let triO = 0;
  const mkSrc = () => {
    const b = document.createElement('div');
    b.className = 'psrc';
    tray.appendChild(b);
    return b;
  };
  if(!P.tri){
    const sq = mkSrc();
    svgEl('rect', {x:0, y:0, width:10, height:10, fill:'#4a90e2'}, svgEl('svg', {viewBox:'-.5 -.5 11 11'}, sq));
    makeDrag(sq, {clone:true, targets:[sv], drop:(t, x, y) => place('sq', x, y)});
  }
  const tri = mkSrc();
  tri.classList.add('rot');
  const triSvg = svgEl('svg', {viewBox:'-.5 -.5 11 11'}, tri);
  const drawTri = () => { triSvg.innerHTML = ''; svgEl('polygon', {points:triPts(triO, 0, 0, 10), fill:'#ff8f2e'}, triSvg); };
  drawTri();
  makeDrag(tri, {clone:true, targets:[sv], drop:(t, x, y) => place(triO, x, y),
                 tap:() => { triO = (triO + 1) % 4; drawTri(); beep(520, .08); }});
  pa.appendChild(tray);
  speak(q);

  function place(kind, x, y){
    const p = svgPoint(sv, x, y), cx = Math.floor(p.x / S), cy = Math.floor(p.y / S);
    if(cy < 0 || cy >= H || cx < 0 || cx >= W) return;
    const c = rows[cy][cx], st = state[cy][cx];
    if(c === '.') return;
    if(kind === 'sq'){
      if(c !== '#') return miss3(null, D.l3.puzTurn);
      if(st.sq || st.tris.length) return;
      st.sq = true;
      svgEl('rect', {x:cx*S, y:cy*S, width:S, height:S, fill:'#4a90e2', stroke:'#fff', 'stroke-width':.6}, layer);
    }else{
      if(st.sq) return;
      if(c === '#'){
        if(st.tris.length >= 2) return;
        if(st.tris.length === 1 && st.tris[0] !== (kind + 2) % 4) return speak(D.l3.puzTurn);
      }else{
        if(st.tris.length) return;
        if(+c !== kind) return miss3(null, D.l3.puzTurn);
      }
      st.tris.push(kind);
      svgEl('polygon', {points:triPts(kind, cx, cy, S), fill:'#ff8f2e', stroke:'#fff', 'stroke-width':.6}, layer);
    }
    beep(600, .1, 'triangle');
    const full = rows.every((row, y) => row.split('').every((c, x) => {
      const s = state[y][x];
      return c === '.' || (c === '#' ? (s.sq || s.tris.length === 2) : s.tris.length === 1);
    }));
    if(full){
      G.busy = true;
      later(() => { chime(); speak(P.tri ? D.l3.puzTriFact : D.l3.puzFact, roundDone); }, 300);
    }
  }
};

/* ── 25. 상자·기둥·공 (K.G.3·K.G.4) : 굴려 보고 쌓아 보고 생활 물건을 나눈다 ── */
function solidSVG(kind, lying){
  const s = svgEl('svg', {viewBox:'0 0 60 60'});
  const ln = {stroke:'#6a4a2a', 'stroke-width':1.5, 'stroke-linejoin':'round'};
  if(kind === 'box'){
    svgEl('polygon', Object.assign({points:'8 20 20 10 54 10 42 20', fill:'#f0c080'}, ln), s);
    svgEl('polygon', Object.assign({points:'42 20 54 10 54 42 42 52', fill:'#c88440'}, ln), s);
    svgEl('rect', Object.assign({x:8, y:20, width:34, height:32, fill:'#e0a15a'}, ln), s);
  }else if(kind === 'cyl'){
    const g = svgEl('g', lying ? {transform:'rotate(90 30 30)'} : {}, s);
    svgEl('ellipse', Object.assign({cx:30, cy:48, rx:16, ry:6, fill:'#5aa6e0'}, ln), g);
    svgEl('rect', {x:14, y:12, width:32, height:36, fill:'#5aa6e0'}, g);
    svgEl('line', Object.assign({x1:14, y1:12, x2:14, y2:48}, ln), g);
    svgEl('line', Object.assign({x1:46, y1:12, x2:46, y2:48}, ln), g);
    svgEl('ellipse', Object.assign({cx:30, cy:12, rx:16, ry:6, fill:'#a9d4f5'}, ln), g);
  }else{
    svgEl('circle', Object.assign({cx:30, cy:31, r:23, fill:'#ff6b6b'}, ln), s);
    svgEl('path', {d:'M9 26 Q30 42 51 26', fill:'none', stroke:'#fff', 'stroke-width':3}, s);
    svgEl('circle', {cx:22, cy:21, r:5, fill:'#fff', 'fill-opacity':.6}, s);
  }
  return s;
}
const SOLID_EMOJI = {box:['📦','🎁','🎲','📘'], cyl:['🥫','🥁','🔋','🕯️'], ball:['⚽','🏀','🎾','⚾','🍊','🌍']};
ENGINES.solids = function(r, easy){
  const mode = easy ? 'sort' : ['roll','sort','stack','sort','roll','sort','stack','sort'][r % 8];
  const pa = $('parea');
  pa.innerHTML = '';
  if(mode === 'sort') return solidSort(pa, easy ? 3 : 5);
  const q = mode === 'roll' ? D.l3.rollGo : D.l3.stackGo;
  bubble(q);
  const area = document.createElement('div');
  if(mode === 'roll'){
    area.className = 'ramp';
    svgEl('polygon', {points:'0 8 100 40 100 44 0 44', fill:'#c9a26a'}, svgEl('svg', {viewBox:'0 0 100 44', preserveAspectRatio:'none'}, area));
  }else{
    area.className = 'tower';
    const base = document.createElement('div');
    base.className = 'base'; base.appendChild(solidSVG('box'));
    area.appendChild(base);
  }
  pa.appendChild(area);
  const tray = document.createElement('div');
  tray.className = 'soltray';
  let tested = 0, asking = false;
  shuffle(['box','cyl','ball']).forEach(k => {
    const b = document.createElement('button');
    b.className = 'solbtn';
    b.appendChild(solidSVG(k, mode === 'roll'));
    b.onclick = () => {
      if(G.busy) return;
      if(asking){
        if(k === (mode === 'roll' ? 'box' : 'ball')){
          G.busy = true; chime();
          speak(mode === 'roll' ? D.l3.rollFact : D.l3.stackFact, roundDone);
        }else miss3(b);
        return;
      }
      if(b.classList.contains('tested')) return;
      G.busy = true;
      area.querySelectorAll('.mover').forEach(m => m.remove());
      const m = document.createElement('div');
      m.className = 'mover';
      m.appendChild(solidSVG(k, mode === 'roll'));
      area.appendChild(m);
      /* 굴러가는 것 = 공·눕힌 기둥, 쌓이는 것 = 상자·세운 기둥 */
      if(mode === 'roll'){
        requestAnimationFrame(() => requestAnimationFrame(() => m.classList.add(k === 'box' ? 'stay' : 'roll')));
        if(k !== 'box') beep(220, .5, 'triangle');
      }else m.classList.add(k === 'ball' ? 'fallOff' : 'fallStay');
      later(() => {
        b.classList.add('tested');
        G.busy = false;
        if(++tested === 3){
          asking = true;
          const aq = mode === 'roll' ? D.l3.rollQ : D.l3.stackQ;
          bubble(aq); speak(aq);
        }
      }, 1700);
    };
    tray.appendChild(b);
  });
  pa.appendChild(tray);
  speak(q);
};
function solidSort(pa, n){
  bubble(D.l3.solidQ);
  const kinds = ['box','cyl','ball'];
  const pool = kinds.slice();
  while(pool.length < n) pool.push(pick(kinds));
  const used = {box:shuffle(SOLID_EMOJI.box.slice()), cyl:shuffle(SOLID_EMOJI.cyl.slice()), ball:shuffle(SOLID_EMOJI.ball.slice())};
  const row = document.createElement('div');
  row.className = 'baskrow';
  const baskets = kinds.map(k => {
    const b = document.createElement('div');
    b.className = 'bask'; b.dataset.v = k;
    const h = document.createElement('div');
    h.className = 'bhead'; h.appendChild(solidSVG(k));
    const col = document.createElement('div');
    col.className = 'bcol';
    b.appendChild(h); b.appendChild(col);
    row.appendChild(b);
    return b;
  });
  pa.appendChild(row);
  const items = document.createElement('div');
  items.className = 'spool';
  let left = pool.length;
  shuffle(pool).forEach(k => {
    const it = document.createElement('div');
    it.className = 'sitem'; it.textContent = used[k].pop();
    makeDrag(it, {targets:baskets, drop:t => {
      if(t.dataset.v !== k) return miss3(it);
      t.querySelector('.bcol').appendChild(it);
      it.style.touchAction = ''; it.style.pointerEvents = 'none';
      speak(D.l3.solid[k]);
      if(--left === 0){ G.busy = true; later(() => { chime(); speak(D.l3.solidFact, roundDone); }, 900); }
    }});
    items.appendChild(it);
  });
  pa.appendChild(items);
  speak(D.l3.solidQ);
}

/* ── 26. 어디에 있을까 (K.G.1 위치어) : 앞 판은 말 듣고 곰을 옮기고, 뒤 판은 그림을 고른다.
   앞·뒤는 평면 그림에서 겹침과 크기로만 보이므로 고르기 판에서 다룬다. ── */
ENGINES.where = function(r, easy){
  const pa = $('parea');
  pa.innerHTML = '';
  const plan = ['top','under','side','in','front','back','side','top'];
  if(easy || r < 4) return whereDrag(pa, easy ? pick(['top','in']) : plan[r]);
  wherePic(pa, plan[r]);
};
function whereDrag(pa, want){
  const q = D.l3.posDrag[want];
  bubble(q);
  const sc = document.createElement('div');
  sc.className = 'wscene';
  /* 책상 (왼쪽) · 바구니 (오른쪽). 영역 좌표는 u 단위 [left, bottom, width, height] */
  const table = svgEl('svg', {viewBox:'0 0 26 18', class:'prop', style:'left:calc(7*var(--u));bottom:calc(4*var(--u));width:calc(26*var(--u));height:calc(18*var(--u))'}, sc);
  svgEl('rect', {x:0, y:0, width:26, height:2.4, rx:.6, fill:'#b07a44'}, table);
  svgEl('rect', {x:2, y:2.4, width:2, height:15.6, fill:'#9a6838'}, table);
  svgEl('rect', {x:22, y:2.4, width:2, height:15.6, fill:'#9a6838'}, table);
  const zones = [['top',7,22,26,10],['under',10,4,20,13.5],['side',0,4,6.5,22],['side',33.5,4,4.5,22],['in',39,6,13,11]].map(z => {
    const d = document.createElement('div');
    d.className = 'wz'; d.dataset.z = z[0];
    d.style.cssText = `left:calc(${z[1]}*var(--u));bottom:calc(${z[2]}*var(--u));width:calc(${z[3]}*var(--u));height:calc(${z[4]}*var(--u))`;
    sc.appendChild(d);
    return d;
  });
  const bask = svgEl('svg', {viewBox:'0 0 13 9', class:'prop basket', style:'left:calc(39*var(--u));bottom:calc(4*var(--u));width:calc(13*var(--u));height:calc(9*var(--u))'}, sc);
  svgEl('path', {d:'M0 0 H13 L11.5 9 H1.5 Z', fill:'#d9a24e', stroke:'#8a5a20', 'stroke-width':.5}, bask);
  svgEl('path', {d:'M1 3 H12 M1.6 6 H11.4', stroke:'#b07a30', 'stroke-width':.5}, bask);
  const bear = document.createElement('div');
  bear.className = 'bear'; bear.textContent = '🐻';
  sc.appendChild(bear);
  makeDrag(bear, {targets:zones, drop:t => {
    if(t.dataset.z !== want) return miss3(bear);
    G.busy = true;
    t.appendChild(bear);
    bear.classList.add('placed');
    if(want === 'in') t.classList.add('inside');
    chime();
    speak(D.l3.posOk[want], roundDone);
  }});
  pa.appendChild(sc);
  speak(q);
}
/* 작은 그림 : 상자와 곰. 앞 = 상자 뒤에 그려 더 크고 낮게, 뒤 = 상자보다 먼저 그려 가려지게 */
function posScene(k){
  const s = svgEl('svg', {viewBox:'0 0 60 50'});
  svgEl('line', {x1:2, y1:44, x2:58, y2:44, stroke:'#d8c09a', 'stroke-width':1.5}, s);
  const bear = (x, y, size) => {
    const t = svgEl('text', {x, y, 'font-size':size, 'text-anchor':'middle'}, s);
    t.textContent = '🐻';
  };
  const top = () => svgEl('polygon', {points:'20 22 26 16 48 16 42 22', fill:'#f0c080', stroke:'#7a4a12', 'stroke-width':.8}, s);
  const body = () => {
    svgEl('polygon', {points:'42 22 48 16 48 38 42 44', fill:'#c88440', stroke:'#7a4a12', 'stroke-width':.8}, s);
    svgEl('rect', {x:20, y:22, width:22, height:22, fill:'#e0a15a', stroke:'#7a4a12', 'stroke-width':.8}, s);
  };
  if(k === 'back'){ bear(47, 21, 15); top(); body(); }     /* 머리와 옆이 상자 뒤로 비죽 보이게 */
  else if(k === 'in'){
    svgEl('polygon', {points:'20 22 26 16 48 16 42 22', fill:'#6a4a2a'}, s);
    bear(33, 30, 12); body();
  }else{
    top(); body();
    if(k === 'top') bear(34, 17, 13);
    else if(k === 'front') bear(29, 49, 17);
    else bear(10, 43, 14);
  }
  return s;
}
function wherePic(pa, want){
  const q = D.l3.posPic[want];
  bubble(q);
  const pool = ['top','front','back','side','in'].filter(k => k !== want);
  const pair = {front:'back', back:'front'}[want];          /* 앞·뒤는 서로를 꼭 함께 보여 준다 */
  const opts = [want];
  if(pair){ opts.push(pair); pool.splice(pool.indexOf(pair), 1); }
  shuffle(pool);
  while(opts.length < 3) opts.push(pool.pop());
  const row = document.createElement('div');
  row.className = 'pcards';
  shuffle(opts).forEach(k => {
    const b = document.createElement('button');
    b.className = 'pcard';
    b.appendChild(posScene(k));
    b.onclick = () => {
      if(G.busy) return;
      if(k !== want) return miss3(b);
      G.busy = true;
      b.classList.add('found');
      chime();
      speak(D.l3.posOk[want], roundDone);
    };
    row.appendChild(b);
  });
  pa.appendChild(row);
  speak(q);
}

/* ── 27·28. 무늬 (Rittle-Johnson 계열 연구 과제 : 고치기·똑같이·이어 가기·단위 찾기·다른 재료로 옮기기) ── */
const PAT_SETS = [['🍎','🍌','🍇'],['🔴','🔵','⚫'],['🐶','🐱','🐰'],['⭐','🌙','☀️'],['🌸','🍀','🍄'],['🚗','🚌','🚲']];
const UNITS = {AB:[0,1], AAB:[0,0,1], ABB:[0,1,1], ABC:[0,1,2], AABB:[0,0,1,1]};
const patSeq = (unit, len) => Array.from({length:len}, (_, i) => unit[i % unit.length]);
function tokEl(em, cls){
  const t = document.createElement('div');
  t.className = 'tok' + (cls ? ' ' + cls : '');
  t.textContent = em || '';
  return t;
}
function patRow(cls){
  const row = document.createElement('div');
  row.className = 'prow' + (cls ? ' ' + cls : '');
  return row;
}
const patDone = (fact) => { G.busy = true; later(() => { chime(); speak(fact, roundDone); }, 350); };

ENGINES.pattern = function(r, easy){
  const [task, uk] = easy ? ['ext','AB'] : [['fix','AB'],['dup','AB'],['ext','AB'],['dup','AAB'],['ext','AAB'],
                                           ['fix','ABB'],['ext','ABC'],['ext','AABB']][r % 8];
  const unit = UNITS[uk], set = shuffle(pick(PAT_SETS).slice()), kinds = Math.max(...unit) + 1;
  const pa = $('parea');
  pa.innerHTML = '';
  const q = {fix:D.l3.patFix, dup:D.l3.patDup, ext:D.l3.patExt}[task];
  bubble(q);
  if(task === 'fix'){
    const L = unit.length * (unit.length === 2 ? 4 : 3), seq = patSeq(unit, L);
    const w = unit.length + Math.floor(Math.random()*(L - unit.length));
    const wrongV = (seq[w] + 1 + Math.floor(Math.random()*(kinds - 1))) % kinds;
    const row = patRow();
    seq.forEach((v, i) => {
      const t = tokEl(set[i === w ? wrongV : v]);
      t.onclick = () => {
        if(G.busy) return;
        if(i !== w) return miss3(t);
        t.textContent = set[v]; t.classList.add('fixed');
        patDone(D.l3.patFact);
      };
      row.appendChild(t);
    });
    pa.appendChild(row);
    return speak(q);
  }
  /* dup : 위 본보기와 같은 줄 만들기 / ext : 본보기 뒤에 한 덩어리 더 (AABB 는 반 덩어리) */
  const shown = task === 'dup' ? (unit.length === 2 ? 6 : unit.length*2) : (unit.length === 2 ? 6 : unit.length*2);
  const add = task === 'dup' ? shown : Math.min(unit.length, uk === 'AABB' ? 2 : 3);
  const seq = patSeq(unit, task === 'dup' ? shown : shown + add);
  const model = patRow();
  for(let i = 0; i < shown; i++) model.appendChild(tokEl(set[seq[i]]));
  const slotRow = task === 'dup' ? patRow('copy') : model;
  const slots = [];
  for(let i = 0; i < add; i++){
    const idx = task === 'dup' ? i : shown + i;
    const s = tokEl('', 'slot');
    s.dataset.i = idx;
    slotRow.appendChild(s); slots.push(s);
  }
  pa.appendChild(model);
  if(task === 'dup') pa.appendChild(slotRow);
  let left = slots.length;
  const pal = document.createElement('div');
  pal.className = 'palette';
  for(let v = 0; v < kinds; v++){
    const src = tokEl(set[v], 'src');
    makeDrag(src, {clone:true, targets:slots, drop:t => {
      if(t.dataset.f) return;
      if(seq[+t.dataset.i] !== v) return miss3(t);
      t.textContent = set[v]; t.dataset.f = '1'; t.classList.remove('slot');
      beep(560 + (slots.length - left)*90, .1, 'triangle');
      if(--left === 0) patDone(D.l3.patFact);
    }});
    pal.appendChild(src);
  }
  pa.appendChild(pal);
  speak(q);
};

ENGINES.unit = function(r, easy){
  const [task, uk] = easy ? ['unit','AB'] : [['unit','AB'],['unit','AAB'],['unit','ABC'],['unit','ABB'],
                                            ['trans','AB'],['trans','AAB'],['sound','AB'],['sound','ABB']][r % 8];
  const unit = UNITS[uk], kinds = Math.max(...unit) + 1;
  const si = Math.floor(Math.random()*PAT_SETS.length), set = shuffle(PAT_SETS[si].slice());
  const pa = $('parea');
  pa.innerHTML = '';
  const q = {unit:D.l3.unitQ, trans:D.l3.trans, sound:D.l3.sound}[task];
  bubble(q);
  if(task === 'unit'){
    const seq = patSeq(unit, unit.length*3);
    const row = patRow();
    seq.forEach(v => row.appendChild(tokEl(set[v])));
    pa.appendChild(row);
    /* 보기 : 정답 덩어리 · 하나 모자란 것 · 하나 더 붙은 것 */
    const opts = [unit, unit.slice(0, unit.length - 1), unit.concat(unit[0])];
    const cards = document.createElement('div');
    cards.className = 'ucards';
    shuffle(opts.map((u, i) => ({u, ok:i === 0}))).forEach(o => {
      const c = document.createElement('button');
      c.className = 'ucard';
      o.u.forEach(v => c.appendChild(tokEl(set[v])));
      c.onclick = () => {
        if(G.busy) return;
        if(!o.ok) return miss3(c);
        /* 줄을 덩어리별로 묶어 다시 그린다 */
        row.innerHTML = '';
        for(let k = 0; k < 3; k++){
          const g = document.createElement('div');
          g.className = 'ugroup';
          unit.forEach(v => g.appendChild(tokEl(set[v])));
          row.appendChild(g);
        }
        c.classList.add('found');
        patDone(D.l3.unitFact);
      };
      cards.appendChild(c);
    });
    pa.appendChild(cards);
    return speak(q);
  }
  /* trans·sound : 위 무늬를 다른 재료로 옮긴다. 대응은 아이가 정한다 — 같은 규칙이면 정답 */
  const seq = patSeq(unit, unit.length === 2 ? 6 : unit.length*2);
  const src = patRow();
  seq.forEach(v => src.appendChild(tokEl(set[v])));
  const dst = patRow('copy');
  const slots = seq.map(() => { const s = tokEl('', 'slot'); dst.appendChild(s); return s; });
  pa.appendChild(src); pa.appendChild(dst);
  const map = {}, inv = {};
  let k = 0;
  const put = (em, el) => {
    const v = seq[k];
    if((map[v] !== undefined && map[v] !== em) || (inv[em] !== undefined && inv[em] !== v)) return miss3(el);
    map[v] = em; inv[em] = v;
    slots[k].textContent = em; slots[k].classList.remove('slot');
    if(++k === slots.length) patDone(D.l3.transFact);
  };
  const pal = document.createElement('div');
  pal.className = 'palette';
  if(task === 'sound'){
    /* 북 = 낮은 소리, 종 = 높은 소리. 누르면 소리 나고 다음 칸에 들어간다 */
    [['🥁', () => beep(130, .3, 'triangle')], ['🔔', () => beep(1046, .45, 'sine')]].forEach(([em, snd]) => {
      const b = document.createElement('button');
      b.className = 'tok src';
      b.textContent = em;
      b.onclick = () => { if(G.busy) return; snd(); put(em, b); };
      pal.appendChild(b);
    });
  }else{
    const other = PAT_SETS[(si + 1 + Math.floor(Math.random()*(PAT_SETS.length - 1))) % PAT_SETS.length];
    shuffle(other.slice()).slice(0, kinds + 1).forEach(em => {
      const s = tokEl(em, 'src');
      makeDrag(s, {clone:true, targets:[dst], drop:() => put(em, s)});
      pal.appendChild(s);
    });
  }
  pa.appendChild(pal);
  speak(q);
};

/* ── 29. 나누고 세기 (K.MD.3, 1.MD.4) : 기준대로 바구니에 넣으면 바구니가 그림그래프가 된다.
   뒤 판은 같은 물건을 다른 기준으로 다시 나눈다. ── */
const SORT_COLORS = [{v:'red', c:'#ff5a5a'}, {v:'blue', c:'#3f86e0'}, {v:'yellow', c:'#f5b014'}];
const SORT_PLAN = [['color2'],['color'],['shape'],['size'],['shape'],['color','shape'],['shape','color'],['size','color']];
function sortValues(crit){
  if(crit === 'color2') return ['red','blue'];
  if(crit === 'color') return ['red','blue','yellow'];
  if(crit === 'shape') return ['circ','sq','tri'];
  return ['big','small'];
}
const sortKey = c => c === 'color2' ? 'color' : c;
function sortHead(crit, v){
  if(sortKey(crit) === 'color'){
    const s = svgEl('svg', {viewBox:'0 0 60 60'});
    svgEl('circle', {cx:30, cy:30, r:24, fill:SORT_COLORS.find(c => c.v === v).c}, s);
    return s;
  }
  if(crit === 'shape') return shapeSVG({kind:v, color:'#8a7a6a', pts: v === 'tri' ? TRI_FORMS[0] : QUAD_FORMS[0]});
  const s = svgEl('svg', {viewBox:'0 0 60 60'});
  svgEl('circle', {cx:30, cy:30, r: v === 'big' ? 26 : 11, fill:'#8a7a6a', 'fill-opacity':.5, stroke:'#8a7a6a', 'stroke-width':3}, s);
  return s;
}
ENGINES.sort = function(r, easy){
  const plan = easy ? ['color2'] : SORT_PLAN[r % 8];
  const twoCol = plan.indexOf('color2') >= 0;
  const n = easy ? 5 : (twoCol ? 7 : 8);
  /* 모든 기준에서 '가장 많은 바구니'가 하나로 정해지고 빈 바구니가 없을 때까지 다시 뽑는다 */
  let items;
  for(let guard = 0; guard < 400; guard++){
    items = Array.from({length:n}, () => ({
      color: pick(twoCol ? ['red','blue'] : ['red','blue','yellow']),
      shape: pick(['circ','sq','tri']), size: pick(['big','small'])}));
    const ok = plan.every(c => {
      const cnt = sortValues(c).map(v => items.filter(it => it[sortKey(c)] === v).length);
      const mx = Math.max(...cnt);
      return cnt.every(x => x > 0) && cnt.filter(x => x === mx).length === 1;
    });
    if(ok) break;
  }
  const pa = $('parea');
  let phase = 0;
  const els = items.map(it => {
    const sv = shapeSVG({kind:it.shape, color:SORT_COLORS.find(c => c.v === it.color).c, rot:0, fo:.85,
                         pts: it.shape === 'tri' ? TRI_FORMS[0] : QUAD_FORMS[0]});
    const d = document.createElement('div');
    d.className = 'sshape ' + it.size;
    d.appendChild(sv);
    return d;
  });
  startPhase(D.l3.sortBy[sortKey(plan[0])]);

  function startPhase(q){
    const crit = plan[phase], key = sortKey(crit);
    pa.innerHTML = '';
    bubble(q);
    const row = document.createElement('div');
    row.className = 'baskrow';
    const baskets = sortValues(crit).map(v => {
      const b = document.createElement('div');
      b.className = 'bask'; b.dataset.v = v;
      const h = document.createElement('div');
      h.className = 'bhead'; h.appendChild(sortHead(crit, v));
      const col = document.createElement('div');
      col.className = 'bcol graph';
      b.appendChild(h); b.appendChild(col);
      row.appendChild(b);
      return b;
    });
    pa.appendChild(row);
    const pool = document.createElement('div');
    pool.className = 'spool';
    let left = items.length;
    shuffle(items.map((it, i) => i)).forEach(i => {
      const el = els[i].cloneNode(true);       /* 단계마다 새로 만들어 이전 끌기 연결을 끊는다 */
      el.classList.remove('inb');
      makeDrag(el, {targets:baskets, drop:t => {
        if(t.dataset.v !== items[i][key]) return miss3(el);
        el.classList.add('inb');
        el.style.pointerEvents = 'none';
        t.querySelector('.bcol').appendChild(el);
        beep(520 + (items.length - left)*60, .1, 'triangle');
        if(--left === 0) later(askMost.bind(null, baskets), 400);
      }});
      pool.appendChild(el);
    });
    pa.appendChild(pool);
    G.busy = false;
    speak(q);
  }
  function askMost(baskets){
    bubble(D.l3.mostQ);
    const cnt = baskets.map(b => b.querySelector('.bcol').children.length), mx = Math.max(...cnt);
    baskets.forEach((b, i) => {
      b.classList.add('ask');
      b.onclick = () => {
        if(G.busy) return;
        if(cnt[i] !== mx) return miss3(b);
        G.busy = true;
        b.classList.add('found');
        speak(digitSay(mx), () => {
          if(++phase < plan.length){
            const q = D.l3.sortAgain[sortKey(plan[phase])];
            speak(q, () => later(() => startPhase(q), 300));
          }else{ chime(); speak(plan.length > 1 ? D.l3.rethink : D.l3.sortFact, roundDone); }
        });
      };
    });
    speak(D.l3.mostQ);
  }
};

/* ── 30. 무겁다·많이 들어간다 (K.MD.1·2 직접 비교) : 크기와 무게, 키와 들이가 어긋나는 짝을 섞는다 ── */
const WEIGHTS = [
  {a:'🍉', wa:8, za:1.25, b:'🍓', wb:1, zb:.7},     // 큰 것이 무거운 보통 짝
  {a:'🎈', wa:1, za:1.5,  b:'⚓', wb:7, zb:.75},     // 크지만 가벼운 풍선
  {a:'📚', wa:6, za:1.05, b:'🍃', wb:1, zb:1.25},    // 잎이 더 커 보여도 책이 무겁다
  {a:'🎩', wa:2, za:1.4,  b:'🔨', wb:6, zb:.8},
  {a:'🍎', wa:3, za:1,    b:'🍎', wb:3, zb:1},       // 같은 무게
];
const JUGS = [
  [{w:6, h:20}, {w:13, h:12}],     // 키 큰 통이 덜 들어간다
  [{w:10, h:16}, {w:8, h:11}],     // 크고 높은 통이 더 들어간다
  [{w:8, h:18}, {w:16, h:7}],      // 키 큰 통이 더 들어간다 — '넓으면 많다'로 외우지 않게
];
ENGINES.measure = function(r, easy){
  const pa = $('parea');
  pa.innerHTML = '';
  if(easy) return Math.random() < .5 ? weighRound(pa, WEIGHTS[0]) : pourRound(pa, JUGS[1]);
  if(r < 5) weighRound(pa, WEIGHTS[r]);
  else pourRound(pa, JUGS[r - 5]);
};
function weighRound(pa, W){
  bubble(D.l3.scalePut);
  const objs = shuffle([{e:W.a, w:W.wa, z:W.za}, {e:W.b, w:W.wb, z:W.zb}]);
  const sc = document.createElement('div');
  sc.className = 'scale';
  const fulcrum = document.createElement('div');
  fulcrum.className = 'fulcrum';
  const beam = document.createElement('div');
  beam.className = 'beam';
  const pans = ['l','r'].map(s => {
    const p = document.createElement('div');
    p.className = 'pan ' + s;
    beam.appendChild(p);
    return p;
  });
  sc.appendChild(fulcrum); sc.appendChild(beam);
  pa.appendChild(sc);
  const tray = document.createElement('div');
  tray.className = 'wtray';
  const onPan = [null, null];
  objs.forEach(o => {
    const el = document.createElement('div');
    el.className = 'witem';
    el.textContent = o.e;
    el.style.fontSize = `calc(${(6*o.z).toFixed(2)}*var(--u))`;
    makeDrag(el, {targets:pans, drop:t => {
      const i = pans.indexOf(t);
      if(onPan[i]) return;
      onPan[i] = o;
      t.appendChild(el);
      el.style.pointerEvents = 'none';
      beep(440, .08);
      if(onPan[0] && onPan[1]) tilt();
    }});
    tray.appendChild(el);
  });
  pa.appendChild(tray);
  speak(D.l3.scalePut);
  function tilt(){
    G.busy = true;
    const d = Math.sign(onPan[1].w - onPan[0].w);          /* 오른쪽이 무거우면 시계 방향 */
    beam.style.transform = `rotate(${d*15}deg)`;
    later(() => {
      bubble(D.l3.heavyQ);
      const eq = document.createElement('button');
      eq.className = 'wbtn'; eq.textContent = '= 같아요';
      tray.innerHTML = ''; tray.appendChild(eq);
      const answer = (pick, el) => {
        if(G.busy) return;
        const ok = pick === 'eq' ? d === 0 : (d !== 0 && onPan[pick].w > onPan[1 - pick].w);
        if(!ok) return miss3(el);
        G.busy = true; chime();
        const heavy = d === 0 ? null : onPan[d > 0 ? 1 : 0], light = d === 0 ? null : onPan[d > 0 ? 0 : 1];
        speak(d === 0 ? D.l3.same : (heavy.z < light.z ? D.l3.big : D.l3.down), roundDone);
      };
      eq.onclick = () => answer('eq', eq);
      pans.forEach((p, i) => { p.classList.add('ask'); p.onclick = () => answer(i, p); });
      G.busy = false;
      speak(D.l3.heavyQ);
    }, 1000);
  }
}
function pourRound(pa, J){
  bubble(D.l3.pour);
  const jugs = shuffle(J.map(j => ({w:j.w, h:j.h, cap:j.w*j.h})));
  const srcI = Math.random() < .5 ? 0 : 1;
  const row = document.createElement('div');
  row.className = 'jugs';
  const els = jugs.map((j, i) => {
    const el = document.createElement('div');
    el.className = 'jug';
    el.style.width = `calc(${j.w}*var(--u))`; el.style.height = `calc(${j.h}*var(--u))`;
    const w = document.createElement('div');
    w.className = 'water';
    w.style.height = i === srcI ? '100%' : '0%';
    el.appendChild(w);
    row.appendChild(el);
    return el;
  });
  pa.appendChild(row);
  const src = els[srcI], dst = els[1 - srcI], s = jugs[srcI], t = jugs[1 - srcI];
  makeDrag(src, {targets:[dst], drop:() => {
    G.busy = true;
    src.style.touchAction = ''; src.style.pointerEvents = 'none';
    const moved = Math.min(s.cap, t.cap);
    src.firstChild.style.height = ((s.cap - moved)/s.cap*100).toFixed(1) + '%';
    dst.firstChild.style.height = (moved/t.cap*100).toFixed(1) + '%';
    beep(300, .6, 'sine');
    later(() => {
      const spilt = s.cap > t.cap;
      if(spilt){
        const sp = document.createElement('div');
        sp.className = 'splash'; sp.textContent = '💦';
        dst.appendChild(sp);
      }
      speak(spilt ? D.l3.spill : D.l3.room, () => later(ask, 300));
    }, 1400);
  }});
  speak(D.l3.pour);
  function ask(){
    bubble(D.l3.moreQ);
    const big = jugs[0].cap > jugs[1].cap ? 0 : 1;
    els.forEach((el, i) => {
      el.style.pointerEvents = '';
      el.classList.add('ask');
      el.onclick = () => {
        if(G.busy) return;
        if(i !== big) return miss3(el);
        G.busy = true; chime();
        if(jugs[big].h < jugs[1 - big].h) speak(D.l3.tallFact, roundDone);
        else praise(roundDone);
      };
    });
    G.busy = false;
    speak(D.l3.moreQ);
  }
}
