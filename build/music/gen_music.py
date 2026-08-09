"""Generate or resume the 22 music illustrations through local ComfyUI."""
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from scenes import NEG, SCENES

HOST = "http://127.0.0.1:8188"
OUT = HERE.parent.parent / "assets" / "img" / "music"
OUT.mkdir(parents=True, exist_ok=True)
WORKFLOW = json.loads((HERE.parent / "wf_template.json").read_text(encoding="utf-8"))
only = set(sys.argv[1:])
scenes = [scene for scene in SCENES if not only or scene["n"] in only]


def post(path, payload):
    req = urllib.request.Request(
        HOST + path,
        data=json.dumps(payload).encode(),
        headers={"content-type": "application/json"},
    )
    return json.loads(urllib.request.urlopen(req, timeout=60).read())


def get(path):
    return json.loads(urllib.request.urlopen(HOST + path, timeout=60).read())


def download(image, target):
    query = (
        f"/view?filename={urllib.parse.quote(image['filename'])}"
        f"&subfolder={urllib.parse.quote(image.get('subfolder', ''))}"
        f"&type={image.get('type', 'output')}"
    )
    data = urllib.request.urlopen(HOST + query, timeout=120).read()
    target.write_bytes(data)
    return len(data)


def history_image(history, name):
    prefix = f"music_{name}_"
    for job in reversed(list(history.values())):
        images = [
            image
            for output in job.get("outputs", {}).values()
            for image in output.get("images", [])
        ]
        for image in images:
            if image.get("filename", "").startswith(prefix):
                return image
    return None


def collect_finished(selected):
    history = get("/history")
    collected = 0
    for scene in selected:
        target = OUT / f"{scene['n']}.png"
        if target.exists():
            continue
        image = history_image(history, scene["n"])
        if image:
            size = download(image, target)
            collected += 1
            print(f"  [복구] {target.name}  {size:,}b", flush=True)
    return collected


def submit(scene):
    workflow = json.loads(json.dumps(WORKFLOW))
    seed = 93_000_000 + sum(map(ord, scene["n"])) * 1000
    workflow["6"]["inputs"]["text"] = scene["prompt"]
    workflow["7"]["inputs"]["text"] = NEG
    workflow["3"]["inputs"]["seed"] = seed
    workflow["5"]["inputs"]["width"], workflow["5"]["inputs"]["height"] = 1024, 768
    workflow["9"]["inputs"]["filename_prefix"] = f"music_{scene['n']}"
    return post("/prompt", {"prompt": workflow})["prompt_id"]


collect_finished(scenes)
missing = [scene for scene in scenes if not (OUT / f"{scene['n']}.png").exists()]

# A previous invocation may have timed out while ComfyUI kept processing its queue.
queue = get("/queue")
if missing and (queue.get("queue_running") or queue.get("queue_pending")):
    print(f"기존 ComfyUI 큐에서 {len(missing)}장 생성 대기중...", flush=True)
    for _ in range(900):
        queue = get("/queue")
        if not queue.get("queue_running") and not queue.get("queue_pending"):
            break
        time.sleep(1)
    collect_finished(missing)
    missing = [scene for scene in scenes if not (OUT / f"{scene['n']}.png").exists()]

jobs = [(scene["n"], submit(scene)) for scene in missing]
if jobs:
    print(f"음악 삽화 {len(jobs)}장 요청 완료. 생성 대기중...", flush=True)

done = len(scenes) - len(jobs)
for name, prompt_id in jobs:
    for _ in range(900):
        history = get(f"/history/{prompt_id}")
        if prompt_id in history and history[prompt_id].get("outputs"):
            image = history_image(history, name)
            if image:
                size = download(image, OUT / f"{name}.png")
                done += 1
                print(f"  [{done}/{len(scenes)}] {name}.png  {size:,}b", flush=True)
            break
        status = history.get(prompt_id, {}).get("status", {})
        if status.get("status_str") == "error":
            print(f"  [실패] {name}: {json.dumps(status)[:200]}", flush=True)
            break
        time.sleep(1)
    else:
        print(f"  [시간초과] {name}", flush=True)

print(f"완료 {done}/{len(scenes)} -> {OUT.resolve()}", flush=True)
