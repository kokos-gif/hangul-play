/* 한글 조합 놀이 — 앱이 말하는 모든 문장을 ElevenLabs 로 한 번에 구워서 voice.json 에 담는다.
 *
 *   node make_voice.mjs --list                     목소리 목록 보기
 *   node make_voice.mjs --voice <ID> --tier 2      실제 생성 (tier 기본 2)
 *   node make_voice.mjs --voice <ID> --tier 2 --dry-run   글자수·개수만 계산
 *
 * tier 1 : 자모 이름 + 퀴즈/동화 낱말 + 동화 문장 + 그 낱말들의 음절 + UI 문구
 * tier 2 : 1 + DICT 낱말 전체 (자유 놀이에서 낱말을 맞췄을 때)
 * tier 3 : 2 + 받침 없는 음절 19x21 전부 (자유 놀이 음절 읽기)
 *
 * 이미 voice.json 에 있는 문장은 건너뛴다 — 중간에 끊겨도 이어서 받으면 된다.
 */
import fs from 'node:fs';
import path from 'node:path';

const HTML  = process.env.HANGUL_HTML || String.raw`C:\pickworks\hangul\index_g.html`;
const OUT   = path.join(process.cwd(), 'voice.json');
const KEY   = process.env.ELEVENLABS_API_KEY;
const MODEL = process.env.ELEVENLABS_MODEL || 'eleven_multilingual_v2';
const FMT   = 'mp3_22050_32';          // 짧은 낱말용. 용량이 작고 태블릿에서 충분하다.

const argv  = process.argv.slice(2);
const arg   = (k, d) => { const i = argv.indexOf(k); return i < 0 ? d : argv[i + 1]; };
const has   = k => argv.includes(k);

if (!KEY) { console.error('환경변수 ELEVENLABS_API_KEY 가 없습니다.'); process.exit(1); }

/* ── 1. index_g.html 에서 낱말·문장 정의를 그대로 꺼내 온다 ───────────────── */
const src = fs.readFileSync(HTML, 'utf8');
function literal(name, open, close) {
  const i = src.indexOf(name);
  if (i < 0) throw new Error(`${name} 를 찾지 못했습니다`);
  const s = src.indexOf(open, i);
  let depth = 0, j = s;
  for (; j < src.length; j++) {
    if (src[j] === open) depth++;
    else if (src[j] === close) { depth--; if (!depth) break; }
  }
  return new Function(`return ${src.slice(s, j + 1)}`)();
}
const CONS_NAME = literal('const CONS_NAME', '{', '}');
const VOW_NAME  = literal('const VOW_NAME',  '{', '}');
const DICT      = literal('const DICT',      '{', '}');
const STORIES   = literal('const STORIES',   '{', '}');
const QUIZ      = literal('const QUIZ',      '[', ']');

/* ── 2. 만들 문장 목록 ──────────────────────────────────────────────────── */
const tier = +arg('--tier', 2);
const want = new Set();
const add  = t => { if (t && String(t).trim()) want.add(String(t)); };
// index_g.html 의 eulReul 과 같은 규칙
const eulReul = w => { const t = w.charCodeAt(w.length - 1) - 0xAC00;
                       return (t >= 0 && t <= 11171 && t % 28) ? '을' : '를'; };

// 자모 이름
Object.values(CONS_NAME).forEach(add);
Object.values(VOW_NAME).forEach(add);

// 동화 : 문장 + 낱말 + 마무리 인사
const storyWords = [];
for (const [, st] of Object.entries(STORIES)) {
  add(`${st.title} 이야기를 다 읽었어요. 참 잘했어요!`);
  for (const p of st.pages) {
    p.lines.forEach(add);
    add(p.word);
    storyWords.push(p.word);
    add(`${p.word}${eulReul(p.word)} 써 보세요`);   // storyWritePhase 가 말하는 문장
  }
}

// 퀴즈 낱말
QUIZ.forEach(add);

// 따라쓰기는 한 글자씩 읽어 준다 → 위 낱말들의 음절을 전부 넣는다
const syl = w => [...w].forEach(add);
QUIZ.forEach(syl);
storyWords.forEach(syl);

// UI 문구
['안녕하세요', '나비, 개미, 파인애플', '받침을 빼 볼까요'].forEach(add);

if (tier >= 2) { Object.keys(DICT).forEach(w => { add(w); syl(w); }); }

if (tier >= 3) {
  const CHO  = ['ㄱ','ㄲ','ㄴ','ㄷ','ㄸ','ㄹ','ㅁ','ㅂ','ㅃ','ㅅ','ㅆ','ㅇ','ㅈ','ㅉ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ'];
  const JUNG = ['ㅏ','ㅐ','ㅑ','ㅒ','ㅓ','ㅔ','ㅕ','ㅖ','ㅗ','ㅘ','ㅙ','ㅚ','ㅛ','ㅜ','ㅝ','ㅞ','ㅟ','ㅠ','ㅡ','ㅢ','ㅣ'];
  for (let c = 0; c < CHO.length; c++)
    for (let v = 0; v < JUNG.length; v++)
      add(String.fromCharCode(0xAC00 + (c * 21 + v) * 28));
}

const list  = [...want];
const chars = list.reduce((n, t) => n + t.length, 0);

/* ── 3. 목소리 목록 ─────────────────────────────────────────────────────── */
if (has('--list')) {
  const r = await fetch('https://api.elevenlabs.io/v2/voices?page_size=100', { headers: { 'xi-api-key': KEY } });
  if (!r.ok) { console.error('목록 실패', r.status, await r.text()); process.exit(1); }
  const { voices } = await r.json();
  for (const v of voices) {
    const lb = Object.values(v.labels || {}).join(', ');
    console.log(`${v.voice_id}  ${(v.name || '').padEnd(18)} ${lb}`);
  }
  console.log(`\n총 ${voices.length}개. 어린이 동화라면 따뜻한 여성 목소리를 고르세요.`);
  process.exit(0);
}

console.log(`대상 ${list.length}개 문장, ${chars.toLocaleString()}자 (tier ${tier}, 모델 ${MODEL})`);
if (has('--dry-run')) {
  const byLen = list.slice().sort((a, b) => b.length - a.length);
  console.log('가장 긴 것 3개:', byLen.slice(0, 3).map(t => `"${t}"`).join(' / '));
  process.exit(0);
}

const voiceId = arg('--voice');
if (!voiceId) { console.error('--voice <ID> 가 필요합니다. 먼저 --list 로 고르세요.'); process.exit(1); }

/* ── 4. 생성 (이미 받은 건 건너뛴다) ──────────────────────────────────────── */
const out = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
const todo = list.filter(t => !out[t]);
console.log(`이미 받은 것 ${list.length - todo.length}개, 새로 받을 것 ${todo.length}개\n`);

let done = 0, failed = [];
async function one(text) {
  const url = `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}?output_format=${FMT}`;
  const body = JSON.stringify({ text, model_id: MODEL,
    voice_settings: { stability: 0.5, similarity_boost: 0.75, style: 0, use_speaker_boost: true } });
  for (let attempt = 0; attempt < 4; attempt++) {
    const r = await fetch(url, { method: 'POST', headers: { 'xi-api-key': KEY, 'content-type': 'application/json' }, body });
    if (r.ok) {
      const b64 = Buffer.from(await r.arrayBuffer()).toString('base64');
      out[text] = 'data:audio/mpeg;base64,' + b64;
      return true;
    }
    if (r.status === 429 || r.status >= 500) { await new Promise(s => setTimeout(s, 1500 * (attempt + 1))); continue; }
    console.error(`  실패 "${text}" — ${r.status} ${(await r.text()).slice(0, 160)}`);
    return false;
  }
  return false;
}

const CONC = 3;
let cursor = 0;
await Promise.all(Array.from({ length: CONC }, async () => {
  while (cursor < todo.length) {
    const t = todo[cursor++];
    const ok = await one(t);
    if (!ok) failed.push(t);
    if (++done % 25 === 0 || done === todo.length) {
      fs.writeFileSync(OUT, JSON.stringify(out));           // 중간 저장
      console.log(`  ${done}/${todo.length}`);
    }
  }
}));

fs.writeFileSync(OUT, JSON.stringify(out));
const bytes = Object.values(out).reduce((n, d) => n + d.length, 0);
console.log(`\n완료 : ${Object.keys(out).length}개, voice.json ${(bytes / 1048576).toFixed(2)} MB (base64 기준)`);
if (failed.length) console.log(`실패 ${failed.length}개 — 다시 실행하면 실패분만 재시도합니다.`);
