# ComfyUI 로 신데렐라 삽화를 뽑는다. 백설공주에 쓰인 워크플로를 그대로 재사용한다.
#   python gen.py [변형개수]      기본 3안
import importlib, json, pathlib, sys, time, urllib.request, urllib.parse, urllib.error

#   python gen.py [변형개수] [이야기모듈]      예) python gen.py 2 pinocchio  (기본 2종)
VARIANTS = int(sys.argv[1]) if len(sys.argv) > 1 else 2   # 장당 2종 (예전 기본 3종)
STORY    = sys.argv[2] if len(sys.argv) > 2 else "cinderella"
mod   = importlib.import_module(STORY)
PAGES, NEG = mod.PAGES, mod.NEG

HOST = "http://127.0.0.1:8188"
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE / "stories"))
OUT  = HERE.parent / "assets" / "img" / STORY; OUT.mkdir(parents=True, exist_ok=True)
WF   = json.loads((HERE / "wf_template.json").read_text(encoding="utf-8"))

def post(path, payload):
    req = urllib.request.Request(HOST + path, data=json.dumps(payload).encode(),
                                 headers={"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())

def get(path):
    return json.loads(urllib.request.urlopen(HOST + path, timeout=60).read())

def submit(page, variant):
    wf = json.loads(json.dumps(WF))
    seed = 77_000_000 + (sum(map(ord, STORY)) % 900) * 100000 + int(page["n"]) * 1000 + variant
    wf["6"]["inputs"]["text"] = page["prompt"]
    wf["7"]["inputs"]["text"] = NEG
    wf["3"]["inputs"]["seed"] = seed
    wf["5"]["inputs"]["width"], wf["5"]["inputs"]["height"] = 1024, 768
    wf["9"]["inputs"]["filename_prefix"] = f"{STORY}_{page['n']}_{variant}"
    return post("/prompt", {"prompt": wf})["prompt_id"]

jobs = []
for p in PAGES:
    for v in range(VARIANTS):
        jobs.append((p["n"], v, submit(p, v)))
print(f"{len(jobs)}장 요청 완료 ({len(PAGES)}장 x {VARIANTS}안). 생성 대기중...")

done = 0
for n, v, pid in jobs:
    for _ in range(600):                      # 최대 10분
        h = get(f"/history/{pid}")
        if pid in h and h[pid].get("outputs"):
            imgs = [im for o in h[pid]["outputs"].values() for im in o.get("images", [])]
            if imgs:
                im = imgs[0]
                q = f"/view?filename={urllib.parse.quote(im['filename'])}&subfolder={urllib.parse.quote(im.get('subfolder',''))}&type={im.get('type','output')}"
                data = urllib.request.urlopen(HOST + q, timeout=120).read()
                (OUT / f"{n}_{v}.png").write_bytes(data)
                done += 1
                print(f"  [{done}/{len(jobs)}] {n}_{v}.png  {len(data):,}b")
            break
        status = h.get(pid, {}).get("status", {})
        if status.get("status_str") == "error":
            print(f"  [실패] {n}_{v}: {json.dumps(status)[:200]}")
            break
        time.sleep(1)
    else:
        print(f"  [시간초과] {n}_{v}")

print(f"\n완료 {done}/{len(jobs)} -> {OUT.resolve()}")
