/* 만들어 줘! 놀이터 v0.2 — 곧이곧대로 엔진 + 장면 실행기 + 과정 진행 + 글자로 시키기 */
(function () {
  "use strict";
  const $ = id => document.getElementById(id);
  const L = DATA.lines;
  const SLOT_KEYS = DATA.slots.map(s => s.key);
  const SLOT = Object.fromEntries(DATA.slots.map(s => [s.key, s]));
  const CARD = {};
  for (const k in DATA.cards) CARD[k] = Object.fromEntries(DATA.cards[k].map(c => [String(c.id), c]));
  const card = (slot, id) => CARD[slot][String(id)];

  /* ── 저장 (기기 안에만, 실패해도 동작) ── */
  const KEY = "vibeV01";
  const blank = () => ({ done: {}, mastered: {}, textOn: false, sentenceOpen: false,
    stats: { orders: 0, cards: 0, verifyRight: 0, verifyWrong: 0, selfFix: 0, fixWrongTap: 0, preTry: 0, prePass: 0,
      freeMs: 0, pick: {}, readOk: {}, readMiss: {}, sentCount: 0, sentWords: 0, stillFix: 0 } });
  let store = blank();
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) { const old = JSON.parse(raw); store = Object.assign(blank(), old); store.stats = Object.assign(blank().stats, old.stats); }
  } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} };
  const st = store.stats;

  /* ── 화면 맞춤 (960×560 기준) ── */
  function fit() {
    const s = Math.min(innerWidth / 960, innerHeight / 560);
    $("app").style.transform = `translate(-50%,-50%) scale(${s})`;
  }
  addEventListener("resize", fit); fit();

  /* ── 음성: 차례대로 말하기, 다 말하면 done ── */
  let audio = null, queue = [], last = "", timer = 0, onDone = null;
  function say(texts, done) {
    queue = [].concat(texts); onDone = done || null; stopAudio(); next();
  }
  function stopAudio() { if (audio) { audio.onended = null; audio.pause(); audio = null; } clearTimeout(timer); }
  function next() {
    if (!queue.length) { const d = onDone; onDone = null; if (d) d(); return; }
    const text = queue.shift(); last = text; $("bubble").textContent = text;
    const src = VOICE[text];
    if (src) {
      audio = new Audio(src); audio.onended = next;
      audio.play().catch(() => { timer = setTimeout(next, 600 + text.length * 70); });
    } else timer = setTimeout(next, 600 + text.length * 70);
  }

  /* ── 장면 실행기 ── */
  const SIZE = { small: .55, bit: 1.55, big: 4.2, huge: 4.2 };  // 곧이곧대로: "크게" = 화면 가득
  const DUR = { jump: 800, run: 1700, spin: 1000, dance: 900 };
  const DECOR = {
    mountain: [["⛰️", 16, 46, .5], ["🏔️", 82, 42, .6], ["🌲", 32, 70, .16], ["🌲", 66, 72, .14], ["☁️", 48, 14, .2]],
    sea: [["☁️", 18, 16, .22], ["☁️", 74, 12, .16], ["🌊", 12, 70, .2], ["🌊", 86, 74, .2], ["🐚", 66, 92, .1]],
    night: [["🌙", 86, 18, .26], ["⭐", 14, 14, .1], ["⭐", 40, 24, .08], ["✨", 64, 30, .1], ["⭐", 93, 52, .07]],
  };
  const stages = [];
  function Stage(el, mini) {
    this.el = el; this.mini = mini; this.spec = {}; stages.push(this);
    if (mini) el.classList.add("mini");
  }
  Stage.prototype.show = function (spec) {
    this.spec = norm(spec); this.t0 = performance.now();
    const W = this.el.offsetWidth, H = this.el.offsetHeight, s = this.spec;
    this.el.className = "stage bg-" + (s.where || "none") + (this.mini ? " mini" : "");
    let html = "";
    for (const [e, x, y, r] of DECOR[s.where] || [])
      html += `<span class="decor" style="left:${x}%;top:${y}%;font-size:${Math.round(H * r)}px">${e}</span>`;
    if (s.who) {
      const fs = Math.round(H * .3 * (SIZE[s.size] || 1));
      html += `<div class="actor" style="font-size:${fs}px"><span class="g">${card("who", s.who).icon}</span></div>`;
      if (s.act) html += `<div class="cnt">0</div>`;
    }
    this.el.innerHTML = html;
    this.actor = this.el.querySelector(".actor"); this.cnt = this.el.querySelector(".cnt");
    this.W = W; this.H = H;
  };
  Stage.prototype.word = function (text) {  // 읽기 확인: 그림 없이 글자만
    this.el.className = "stage bg-none" + (this.mini ? " mini" : "");
    this.el.innerHTML = `<div class="bigword">${text}</div>`; this.actor = null;
  };
  Stage.prototype.tick = function (now) {
    if (!this.actor) return;
    const s = this.spec; let e = now - this.t0, tx = 0, ty = 0, rot = 0, sc = 1;
    if (!s.act) sc = 1 + .03 * Math.sin(e / 255);
    else {
      const D = DUR[s.act], n = s.count; let done = false, laps = Math.floor(e / D);
      if (n && e >= n * D) {
        if (this.mini && e >= n * D + 1300) { this.t0 = now; e = 0; laps = 0; }
        else { done = true; laps = n; }
      }
      if (this.cnt) this.cnt.textContent = laps;
      if (!done) {
        const p = (e % D) / D;
        if (s.act === "jump") ty = -Math.sin(Math.PI * p) * this.H * .3;
        else if (s.act === "run") tx = this.W * (.42 - .84 * p);
        else if (s.act === "spin") rot = 360 * p;
        else { rot = Math.sin(2 * Math.PI * p) * 18; tx = Math.sin(2 * Math.PI * p) * this.W * .05; ty = -Math.abs(Math.sin(2 * Math.PI * p)) * this.H * .05; }
      }
    }
    this.actor.style.transform = `translate(calc(-50% + ${tx}px),${ty}px) rotate(${rot}deg) scale(${sc})`;
  };
  (function loop(now) { for (const s of stages) s.tick(now); requestAnimationFrame(loop); })(performance.now());

  function norm(spec) {
    const o = {};
    for (const k of SLOT_KEYS) o[k] = spec && spec[k] != null ? spec[k] : null;
    if (!o.act) o.count = null;  // 동작이 없으면 횟수는 뜻이 없다
    return o;
  }
  const diffKeys = (a, b) => { a = norm(a); b = norm(b); return SLOT_KEYS.filter(k => String(a[k]) !== String(b[k])); };
  const same = (a, b) => diffKeys(a, b).length === 0;

  const stage = new Stage($("stage"), false), tstage = new Stage($("tstage"), true);

  /* ── 화면 전환 ── */
  const tagOf = c => c.tag || `${c.no}과정`;
  function screen(id) {
    for (const s of document.querySelectorAll(".screen")) s.classList.toggle("on", s.id === id);
    $("ttl").textContent = id === "play" && S.course ? `${tagOf(S.course)} · ${S.course.title}` : "만들어 줘! 놀이터";
    renderStars();
  }
  function renderStars() {
    const n = DATA.courses.filter(c => store.done[c.id] || store.mastered[c.id]).length;
    $("stars").textContent = `⭐ ${n}/${DATA.courses.length}`;
  }

  function renderMenu() {
    $("courses").innerHTML = "";
    for (const c of DATA.courses) {
      const el = document.createElement("div"); el.className = "course";
      const badge = store.mastered[c.id] ? "🏅" : store.done[c.id] ? "⭐" : "";
      el.innerHTML = `<div class="badge">${badge}</div><div class="em">${c.emoji}</div><div class="no">${tagOf(c)}</div>
        <div class="nm">${c.title}</div><div class="btns"><button class="start">▶ 하기</button><button class="pre">⚡ 먼저</button></div>`;
      el.querySelector(".em").onclick = () => say(c.title);
      el.querySelector(".start").onclick = () => startCourse(c, false);
      el.querySelector(".pre").onclick = () => startCourse(c, true);
      $("courses").appendChild(el);
    }
    $("modeTag").textContent = store.textOn ? "🔤 글자 카드" : "";
  }

  /* ── 과정 진행 상태 ── */
  const S = { course: null, ri: 0, r: null, pre: false, phase: "", order: {}, slots: [], options: {}, active: null,
    unlocked: false, firstTry: true, wrongTaps: 0, blink: [], fresh: [], t0: 0, sent: [], qi: 0, miss: 0, stillSeen: false };
  window.VIBE = { S, get store() { return store; }, same, diffKeys };  // 자동 점검용

  const isSentence = r => r.type === "sentence" || r.type === "sfree";
  const isFree = r => r.type === "free" || r.type === "sfree";
  const textMode = () => !!(S.r && (S.r.text || isSentence(S.r) || store.textOn));

  function startCourse(c, pre) {
    // 먼저 해 보기는 정답이 있는 마지막 판으로 본다 (자유판은 시험이 아니다)
    let lastTest = c.rounds.length - 1;
    while (lastTest > 0 && isFree(c.rounds[lastTest])) lastTest--;
    S.course = c; S.pre = pre; S.ri = pre ? lastTest : 0;
    if (pre) st.preTry++;
    $("doneBox").classList.remove("on"); screen("play");
    startRound(pre ? [L.pre_start] : [c.intro]);
  }

  function startRound(lead) {
    const r = S.r = S.course.rounds[S.ri];
    S.slots = (r.slots || []).slice(); S.options = {}; S.unlocked = false; S.firstTry = true; S.wrongTaps = 0;
    S.blink = []; S.fresh = []; S.t0 = performance.now(); S.sent = []; S.stillSeen = false;
    for (const k of S.slots) S.options[k] = optionsFor(r, k);
    $("play").classList.toggle("sentence", isSentence(r));
    $("targetBox").classList.toggle("off", isFree(r) || r.type === "read");
    if (r.target) tstage.show(r.target);
    if (r.type === "read") { S.qi = 0; S.miss = 0; S.itemMiss = false; S.phase = "read"; S.order = {}; S.active = null; showRead(); }
    else if (r.type === "fix") { S.order = Object.assign({}, r.given); S.active = null; S.phase = "fix"; stage.show(S.order); }
    else { S.order = {}; S.active = isSentence(r) ? null : S.slots[0]; S.phase = "order"; stage.show({}); }
    render(); say([].concat(lead || [], r.say));
  }
  function optionsFor(r, k) {
    const only = r.options && r.options[k];
    return only ? only.slice() : DATA.cards[k].map(c => c.id);
  }

  /* ── 카드 그리기: 그림 카드 / 글자 카드 ── */
  function faceHTML(slot, c, text) {
    if (text) return `<span class="wd">${c.name}</span>`;
    let icon = c.icon;
    if (slot === "size") {
      const px = { s: 12, m: 22, l: 32, xl: 40 }[c.icon];
      icon = `<span class="dot" style="width:${px}px;height:${px}px"></span>`;
    } else if (slot === "count") icon = `<span class="num">${c.icon}</span>`;
    return `<span class="ci">${icon}</span><span class="cn">${c.name}</span>`;
  }

  /* ── 문장 주문: 같은 종류는 바꾸고, 하는 말은 언제나 끝에 ── */
  function sentenceOrder() { return S.sent.filter(t => t[0] !== "act").concat(S.sent.filter(t => t[0] === "act")); }
  function syncOrder() { S.order = {}; for (const [k, id] of S.sent) S.order[k] = id; }

  function render() {
    const r = S.r, text = textMode(), ord = $("order"), tray = $("tray");
    ord.innerHTML = ""; tray.innerHTML = "";
    if (r.type === "read") {
      const [slot, , choices] = r.items[Math.min(S.qi, r.items.length - 1)];
      if (S.phase === "read" || S.phase === "wait") for (const id of choices) {
        const c = card(slot, id), el = document.createElement("button");
        el.className = "card pic"; el.innerHTML = `<span class="ci">${c.icon}</span>`;
        el.onclick = () => onRead(id); tray.appendChild(el);
      }
      ord.innerHTML = `<div class="readdots">${r.items.map((_, i) => `<span class="${i < S.qi ? "on" : i === S.qi ? "now" : ""}"></span>`).join("")}</div>`;
    } else if (isSentence(r)) {
      const words = sentenceOrder();
      if (!words.length) ord.innerHTML = `<div class="hint">낱말 조각을 눌러 문장을 만들어 봐 ✏️</div>`;
      for (const [k, id] of words) {
        const el = document.createElement("button"); el.className = "tile placed" + (k === "act" ? " verb" : "");
        el.textContent = card(k, id).tile; el.onclick = () => onTileRemove(k);
        ord.appendChild(el);
      }
      if (words.length) { const dot = document.createElement("span"); dot.className = "stop"; dot.textContent = "."; ord.appendChild(dot); }
      if (S.phase === "order") for (const [k, id] of r.tiles) {
        const el = document.createElement("button"), used = S.sent.some(t => t[0] === k && String(t[1]) === String(id));
        el.className = "tile" + (used ? " used" : "") + (k === "act" ? " verb" : "");
        el.textContent = card(k, id).tile; el.onclick = () => onTile(k, id); tray.appendChild(el);
      }
    } else {
      for (const k of S.slots) {
        const v = S.order[k], c = v != null ? card(k, v) : null, el = document.createElement("button");
        el.className = "slot" + (c ? "" : " empty") + (S.active === k ? " active" : "") +
          (S.blink.includes(k) ? " blink" : "") + (S.fresh.includes(k) ? " new" : "") + (text ? " text" : "");
        el.innerHTML = `<span class="lb">${SLOT[k].label}</span>` + (c ? faceHTML(k, c, text) : `<span class="ci">?</span>`);
        el.onclick = () => onSlot(k);
        ord.appendChild(el);
      }
      if (S.active && (S.phase === "order" || S.phase === "fix")) {
        for (const id of S.options[S.active]) {
          const c = card(S.active, id), el = document.createElement("button");
          el.className = "card" + (text ? " text" : ""); el.innerHTML = faceHTML(S.active, c, text);
          el.onclick = () => onCard(id); tray.appendChild(el);
        }
        if (S.phase === "order") {
          const el = document.createElement("button"); el.className = "card clear";
          el.innerHTML = `<span class="ci">🚫</span><span class="cn">빼기</span>`; el.onclick = () => onCard(null);
          tray.appendChild(el);
        }
      }
    }
    const on = { make: S.phase === "order", yes: S.phase === "built", no: S.phase === "built", next: S.phase === "success" };
    for (const k in on) $(k).classList.toggle("on", on[k]);
  }

  /* ── 읽기 확인: 소리 없이 글자만 보고 그림 고르기 ── */
  function showRead() { const [slot, id] = S.r.items[S.qi]; stage.word(card(slot, id).name); }
  function onRead(id) {
    if (S.phase !== "read") return;
    const [slot, want] = S.r.items[S.qi], word = card(slot, want).name;
    if (String(id) !== String(want)) {
      if (!S.itemMiss) { S.miss++; st.readMiss[word] = (st.readMiss[word] || 0) + 1; save(); }
      S.itemMiss = true; say(L.read_again); return;
    }
    if (!S.itemMiss) st.readOk[word] = (st.readOk[word] || 0) + 1;
    S.itemMiss = false; save(); party();
    if (++S.qi < S.r.items.length) { S.phase = "wait"; render(); say(L.read_ok, () => { S.phase = "read"; showRead(); render(); }); return; }
    if (S.miss === 0) {
      store.textOn = true; save(); S.phase = "success"; render(); say([L.read_ok, L.read_unlock]);
    } else {
      S.phase = "later"; render(); stage.show({});
      say([L.read_later], () => goMenu());
    }
  }

  /* ── 칸 주문 ── */
  function onSlot(k) {
    if (S.phase === "fix") {
      const r = S.r;
      if (String(S.order[k]) === String(r.target[k])) {
        st.fixWrongTap++; S.wrongTaps++; S.firstTry = false; S.active = null;
        if (S.wrongTaps >= 2) S.blink = diffKeys(S.order, r.target).filter(x => S.slots.includes(x));
        render(); say(L.slot_ok); return;
      }
      S.active = k; render(); say(L.which_card); return;
    }
    if (S.phase === "built" || S.phase === "order") {
      S.phase = "order"; S.active = k; render(); say(SLOT[k].label);
    }
  }

  function onCard(id) {
    const k = S.active; if (!k) return;
    if (S.phase === "fix") {
      S.order[k] = id; S.active = null; S.blink = [];
      build(() => {
        S.phase = "fix";
        const left = diffKeys(S.order, S.r.target);
        if (!left.length) return success();
        if (left.includes(k)) { S.firstTry = false; S.active = k; render(); say(L.still_diff); }
        else { render(); say(L.one_more); }
      }, true);
      return;
    }
    // 글자 카드도 누르면 바로 칸에 놓이고, 놓은 뒤에 읽어 준다 (PLAN.md v0.2 결정 2)
    if (id == null) { delete S.order[k]; say(L.clear); }
    else { S.order[k] = id; say(card(k, id).name); }
    S.blink = S.blink.filter(x => x !== k);
    const empty = S.slots.find(x => S.order[x] == null);
    S.active = empty || null;
    render();
    if (!empty && id != null) say([card(k, id).name, L.press_make]);
  }

  /* ── 문장 조각 ── */
  function onTile(k, id) {
    if (S.phase !== "order") return;
    const i = S.sent.findIndex(t => t[0] === k);
    if (i >= 0) S.sent[i] = [k, id]; else S.sent.push([k, id]);  // 같은 종류는 바꾼다
    syncOrder(); render();
  }
  function onTileRemove(k) {
    if (S.phase !== "order" && S.phase !== "built") return;
    S.phase = "order"; S.sent = S.sent.filter(t => t[0] !== k); syncOrder(); render(); say(L.removed);
  }

  /* ── 만들어 줘 ── */
  function build(after, quick) {
    S.phase = "building"; render();
    $("bot").classList.add("work"); stage.show({});
    if (!quick) say(L.building);
    setTimeout(() => {
      $("bot").classList.remove("work"); stage.show(S.order); after();
    }, quick ? 500 : 1100);
  }
  function make() {
    if (isSentence(S.r)) {
      const words = sentenceOrder();
      if (!words.length) { say(L.need_word); return; }
      st.orders++; st.sentCount++; st.sentWords += words.reduce((n, [k, id]) => n + card(k, id).tile.split(" ").length, 0); save();
      S.phase = "reading"; render();
      // 뚝딱이가 아이의 문장을 조각 음성으로 이어 읽어 준 뒤 만든다
      say(words.map(([k, id]) => card(k, id).tile), () => build(afterBuild));
      return;
    }
    const n = S.slots.filter(k => S.order[k] != null).length;
    if (!n) { say(L.need_card); return; }
    st.orders++; st.cards += n; save(); S.blink = []; S.fresh = [];
    build(afterBuild);
  }
  function afterBuild() {
    S.phase = "built"; render();
    const line = literalLine();
    if (line === DATA.literal.still) S.stillSeen = true;
    say(line || L.check);
  }
  function literalLine() {
    const o = norm(S.order);
    for (const rule of S.r.literal || []) {
      if (rule === "big" && o.size === "big") return DATA.literal.big;
      if (rule === "forever" && o.act && o.count == null) return DATA.literal.forever;
      if (rule === "nowhere" && !o.where) return DATA.literal.nowhere;
      if (rule === "still" && o.who && !o.act) return DATA.literal.still;
    }
    return "";
  }

  function onYes() {
    const r = S.r;
    if (isFree(r)) {
      st.freeMs += performance.now() - S.t0;
      const who = S.order.who; if (who) st.pick[who] = (st.pick[who] || 0) + 1;
      save(); success(L.free_yes); return;
    }
    if (same(S.order, r.target)) { st.verifyRight++; save(); success(); }
    else { st.verifyWrong++; S.firstTry = false; save(); say(L.look_again); }
  }
  function onNo() {
    const r = S.r;
    if (isFree(r)) {
      st.selfFix++; save(); S.phase = "order"; S.active = isSentence(r) ? null : S.slots[0]; render();
      say(isSentence(r) ? L.sentence_free_no : L.free_no); return;
    }
    if (same(S.order, r.target)) { st.verifyWrong++; save(); say(L.same_already); return; }
    st.verifyRight++; S.firstTry = false; save(); S.phase = "order";
    if (isSentence(r)) { render(); say(L.sentence_diff); return; }
    const lines = [];
    if (r.unlock && !S.unlocked) {
      S.unlocked = true;
      for (const k of r.unlock.addSlots || []) if (!S.slots.includes(k)) { S.slots.push(k); S.options[k] = optionsFor(r, k); S.fresh.push(k); }
      for (const k in r.unlock.options || {}) {
        S.options[k] = S.options[k].concat(r.unlock.options[k].filter(x => !S.options[k].includes(x)));
        S.options[k] = S.options[k].filter(x => x !== "big");  // 애매한 "크게"는 더 정확한 카드로 바꾼다
        if (S.order[k] === "big") delete S.order[k];
        S.fresh.push(k);
      }
      lines.push(r.unlock.say);
      S.active = S.fresh[0];
    } else {
      S.blink = diffKeys(S.order, r.target).filter(k => S.slots.includes(k));
      S.active = S.blink[0] || S.slots[0];
      lines.push(L.find_diff);
    }
    render(); say(lines);
  }

  function success(line) {
    S.phase = "success"; S.active = null; S.blink = []; render(); party();
    const lines = [line || L.right];
    if (S.stillSeen) { st.stillFix++; save(); }
    if (S.r.unlocks === "sentence" && !store.sentenceOpen) { store.sentenceOpen = true; save(); lines.push(L.sentence_unlock); }
    if (S.pre) {
      if (S.firstTry) {
        store.mastered[S.course.id] = 1; st.prePass++;
        if (S.course.id === "cw") { store.textOn = true; store.sentenceOpen = true; }  // 문장을 바로 해내면 읽기도 된 것
        save(); return say(lines.concat(L.pre_pass));
      }
      return say(lines.concat(L.pre_fail));
    }
    say(lines);
  }
  function onNext() {
    const c = S.course;
    if (S.pre) {
      if (store.mastered[c.id]) return finish(true);
      return startCourse(c, false);
    }
    if (++S.ri < c.rounds.length) return startRound();
    store.done[c.id] = 1; save(); finish(false);
  }
  function finish(mastered) {
    const c = S.course, box = $("doneBox");
    box.innerHTML = `<div class="st">${mastered ? "🏅" : "⭐"}</div><h2>${c.title} ${mastered ? "건너뛰기 통과!" : "끝!"}</h2>
      <div class="off"><b>어른과 화면 밖 놀이</b><br>${c.offscreen}</div><button id="toMenu">처음으로 ▶</button>`;
    box.classList.add("on"); renderStars();
    $("toMenu").onclick = goMenu;
    say(mastered ? L.pre_pass : [L.course_done, c.outro]);
  }
  function party() {
    const wrap = $("stageWrap");
    for (let i = 0; i < 14; i++) {
      const s = document.createElement("span"); s.className = "sp"; s.textContent = ["🎉", "⭐", "✨"][i % 3];
      s.style.left = (5 + Math.random() * 90) + "%"; s.style.top = (Math.random() * 30) + "%";
      s.style.animationDelay = (Math.random() * .4) + "s"; wrap.appendChild(s);
      setTimeout(() => s.remove(), 2000);
    }
  }

  function goMenu() { stopAudio(); queue = []; onDone = null; S.course = null; $("doneBox").classList.remove("on"); renderMenu(); screen("menu"); }

  /* ── 어른 화면 (길게 눌러야 열린다) ── */
  function renderParent() {
    const name = id => card("who", id).name;
    const list = obj => Object.entries(obj).sort((a, b) => b[1] - a[1]).map(([k, n]) => `${k} ${n}번`).join(", ") || "아직 없음";
    const picks = Object.entries(st.pick).sort((a, b) => b[1] - a[1]).map(([k, n]) => `${name(k)} ${n}번`).join(", ") || "아직 없음";
    const avg = st.orders ? (st.cards / Math.max(1, st.orders - st.sentCount)).toFixed(1) : "-";
    const rows = [
      ["주문한 횟수", st.orders], ["칸 주문 한 번에 쓴 카드 수(평균)", avg],
      ["검수 정확(맞으면 ✓, 다르면 ✗)", `${st.verifyRight}번 맞게 / ${st.verifyWrong}번 헷갈림`],
      ["자유 놀이에서 스스로 다시 시킨 횟수", st.selfFix], ["고치기에서 이미 맞는 카드를 짚은 횟수", st.fixWrongTap],
      ["먼저 해 보기", `${st.prePass}번 통과 / ${st.preTry}번 도전`],
      ["자유 놀이 시간", Math.round(st.freeMs / 60000) + "분"], ["자유 놀이에서 스스로 고른 주인공", picks],
      ["읽기 확인 — 맞힌 낱말", list(st.readOk)], ["읽기 확인 — 틀린 낱말", list(st.readMiss)],
      ["문장 주문 길이(평균 어절)", st.sentCount ? `${(st.sentWords / st.sentCount).toFixed(1)}어절 · ${st.sentCount}문장` : "-"],
      ["「가만히」 함정을 스스로 고친 횟수", st.stillFix],
    ];
    const off = DATA.courses.map(c => `<tr><td>${tagOf(c)} ${c.title} ${store.mastered[c.id] ? "🏅" : store.done[c.id] ? "⭐" : ""}</td><td>${c.offscreen}</td></tr>`).join("");
    $("parent").innerHTML = `<h2>👪 어른 화면 — 관찰 기록</h2>
      <p class="note">영재 판별 도구가 아닙니다. 아이가 무엇을 스스로 고르고, 얼마나 다시 시도하는지 보는 관찰 메모입니다.
      기록은 이 기기 안에만 있고 이름·사진·녹음은 저장하지 않습니다.</p>
      <div class="row"><button id="pText">🔤 글자 카드: ${store.textOn ? "켜짐" : "꺼짐"}</button>
      <span class="note">켜면 1·5·6과정도 그림 대신 글자 카드로 나옵니다. 읽기 확인을 통과하면 저절로 켜집니다.</span></div>
      <table><tr><th>항목</th><th>기록</th></tr>${rows.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join("")}</table>
      <h2 style="margin-top:14px">화면 밖 놀이</h2><table>${off}</table>
      <div class="row"><button id="pBack">◀ 돌아가기</button><button id="pReset">기록 지우기</button></div>`;
    $("pBack").onclick = goMenu;
    $("pText").onclick = () => { store.textOn = !store.textOn; save(); renderParent(); };
    $("pReset").onclick = () => {
      if (!confirm("관찰 기록과 별을 모두 지울까요?")) return;
      const fresh = blank(); Object.assign(st, fresh.stats); fresh.stats = st; store = fresh; save(); renderParent();
    };
  }
  (function holdParent() {
    const b = $("parentBtn"); let t = 0;
    const end = () => { clearTimeout(t); b.classList.remove("hold"); };
    b.addEventListener("pointerdown", () => { b.classList.add("hold"); t = setTimeout(() => { end(); stopAudio(); renderParent(); screen("parent"); }, 1200); });
    for (const ev of ["pointerup", "pointerleave", "pointercancel"]) b.addEventListener(ev, end);
  })();

  /* ── 버튼 연결 ── */
  const busy = () => S.phase === "reading" || S.phase === "building" || S.phase === "wait" || S.phase === "later";
  $("go").onclick = () => { renderMenu(); screen("menu"); say(L.welcome); };
  $("home").onclick = goMenu;
  $("replay").onclick = () => !busy() && last && say(last);
  $("bubble").onclick = () => !busy() && last && say(last);
  $("make").onclick = make; $("yes").onclick = onYes; $("no").onclick = onNo; $("next").onclick = onNext;
  renderStars();
})();
