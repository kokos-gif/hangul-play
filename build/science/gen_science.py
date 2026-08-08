# 과학 놀이 삽화를 ComfyUI 로 뽑는다. 동화 gen.py 와 같은 워크플로(wf_template.json) 재사용.
#   python gen_math.py            전체 장면
#   python gen_math.py s01 s07b   일부만 다시
import json, pathlib, sys, time, urllib.request, urllib.parse

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from scenes import SCENES, NEG

HOST = "http://127.0.0.1:8188"
OUT  = HERE.parent.parent / "assets" / "img" / "science"; OUT.mkdir(parents=True, exist_ok=True)
WF   = json.loads((HERE.parent / "wf_template.json").read_text(encoding="utf-8"))

only = set(sys.argv[1:])
scenes = [s for s in SCENES if not only or s["n"] in only]

def post(path, payload):
    req = urllib.request.Request(HOST + path, data=json.dumps(payload).encode(),
                                 headers={"content-type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())

def get(path):
    return json.loads(urllib.request.urlopen(HOST + path, timeout=60).read())

def submit(s):
    wf = json.loads(json.dumps(WF))
    seed = 89_000_000 + sum(map(ord, s["n"])) * 1000          # 동화(77M대)와 다른 대역
    wf["6"]["inputs"]["text"] = s["prompt"]
    wf["7"]["inputs"]["text"] = NEG
    wf["3"]["inputs"]["seed"] = seed
    wf["5"]["inputs"]["width"], wf["5"]["inputs"]["height"] = 1024, 768
    wf["9"]["inputs"]["filename_prefix"] = f"science_{s['n']}"
    return post("/prompt", {"prompt": wf})["prompt_id"]

jobs = [(s["n"], submit(s)) for s in scenes]
print(f"{len(jobs)}장 요청 완료. 생성 대기중...")

done = 0
for n, pid in jobs:
    for _ in range(600):
        h = get(f"/history/{pid}")
        if pid in h and h[pid].get("outputs"):
            imgs = [im for o in h[pid]["outputs"].values() for im in o.get("images", [])]
            if imgs:
                im = imgs[0]
                q = f"/view?filename={urllib.parse.quote(im['filename'])}&subfolder={urllib.parse.quote(im.get('subfolder',''))}&type={im.get('type','output')}"
                data = urllib.request.urlopen(HOST + q, timeout=120).read()
                (OUT / f"{n}.png").write_bytes(data)
                done += 1
                print(f"  [{done}/{len(jobs)}] {n}.png  {len(data):,}b")
            break
        status = h.get(pid, {}).get("status", {})
        if status.get("status_str") == "error":
            print(f"  [실패] {n}: {json.dumps(status)[:200]}")
            break
        time.sleep(1)
    else:
        print(f"  [시간초과] {n}")

print(f"\n완료 {done}/{len(jobs)} -> {OUT.resolve()}")

