/* 기존 명령 호환 실행기. 실제 합성은 완전 로컬 Supertonic 3 엔진이 담당한다. */
import { existsSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const python = path.join(root, '.venv-supertonic', 'Scripts', 'python.exe');
const engine = path.join(root, 'build', 'tts_supertonic.py');

if (!existsSync(python)) {
  console.error('로컬 TTS 환경이 없습니다. README의 Supertonic 설치 안내를 확인하세요.');
  process.exit(1);
}

const forwarded = [];
const oldArgs = process.argv.slice(2);
for (let i = 0; i < oldArgs.length; i += 1) {
  const arg = oldArgs[i];
  if (arg === '--list') {
    console.log('Supertonic 로컬 목소리: F1 F2 F3 F4 F5 M1 M2 M3 M4 M5');
    process.exit(0);
  }
  if (arg === '--voice') {
    const value = oldArgs[++i];
    if (!/^[FM][1-5]$/i.test(value || '')) {
      console.error('--voice에는 F1~F5 또는 M1~M5를 사용하세요.');
      process.exit(2);
    }
    forwarded.push('--voice', value.toUpperCase());
    continue;
  }
  forwarded.push(arg);
}

const result = spawnSync(
  python,
  ['-X', 'utf8', engine, 'hangul', ...forwarded],
  { cwd: root, stdio: 'inherit' },
);
if (result.error) {
  console.error(result.error.message);
  process.exit(1);
}
process.exit(result.status ?? 1);
