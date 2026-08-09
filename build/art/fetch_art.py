"""AIC API와 고정된 공개 미러에서 CC0 명화만 안전하게 받는다."""
import io
import json
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request
from PIL import Image

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
OUT = ROOT / "assets" / "img" / "art"
OUT.mkdir(parents=True, exist_ok=True)
META_FILE = ROOT / "assets" / "artworks.json"

API_HOST = "api.artic.edu"
IMAGE_HOST = "www.artic.edu"
COMMONS_API_HOST = "commons.wikimedia.org"
COMMONS_IMAGE_HOST = "upload.wikimedia.org"
USER_AGENT = "HangulKidsArt/2.0 (local educational project)"
MAX_JSON = 2 * 1024 * 1024
MAX_IMAGE = 20 * 1024 * 1024

# 정확한 소장품 ID와 제목 시작 부분을 함께 고정해 검색 결과가 바뀌어도 다른 작품을 받지 않는다.
WORKS = {
    "wave": (24645, "Under the Wave off Kanagawa"),
    "bedroom": (28560, "The Bedroom"),
    "sunday": (27992, "A Sunday on La Grande Jatte"),
    "lilies": (16568, "Water Lilies"),
    "bath": (111442, "The Child's Bath"),
    "apples": (111436, "The Basket of Apples"),
    "paris": (20684, "Paris Street; Rainy Day"),
    "sisters": (14655, "Two Sisters"),
    "wheat": (64818, "Stacks of Wheat"),
    "portrait": (80607, "Self-Portrait"),
    "acrobats": (81558, "Acrobats at the Cirque Fernando"),
    "garden": (14586, "The Poet's Garden"),
    "morisot": (11723, "Woman at Her Toilette"),
    "flowers": (110982, "Still Life with Flowers"),
    "herring": (25865, "The Herring Net"),
    "ballet": (61603, "Ballet at the Paris Opéra"),
    "winter": (109780, "Love of Winter"),
    "temple": (57048, "The Old Temple"),
    "musicLesson": (512, "The Music Lesson"),
    "lark": (94841, "The Song of the Lark"),
}

# AIC IIIF가 자동 다운로드를 403으로 막을 때만 사용하는 동일 작품의 고정 Commons 파일이다.
# 각 파일 페이지의 작품명·작가·AIC 소장번호와 Public Domain/CC0를 따로 확인했다.
COMMONS_FILES = {
    "wave": "File:The Great Wave off Kanagawa.jpg",
    "bedroom": "File:Van Gogh - The Bedroom, 1889 Chicago.jpg",
    "sunday": "File:A Sunday on La Grande Jatte, Georges Seurat, 1884.jpg",
    "lilies": "File:Claude Monet - Water Lilies - 1933.1157 - Art Institute of Chicago.jpg",
    "bath": "File:Mary Cassatt - The Child's Bath - Google Art Project.jpg",
    "apples": "File:Paul Cézanne - The Basket of Apples - 1926.252 - Art Institute of Chicago.jpg",
    "paris": "File:Gustave Caillebotte - Paris Street; Rainy Day - Google Art Project.jpg",
    "sisters": "File:Pierre-Auguste Renoir - Two Sisters (On the Terrace) - 1933.455 - Art Institute of Chicago.jpg",
    "wheat": "File:Claude Monet - Stacks of Wheat (End of Summer) - 1985.1103 - Art Institute of Chicago.jpg",
    "portrait": "File:Vincent van Gogh - Self-Portrait - 1954.326 - Art Institute of Chicago.jpg",
    "acrobats": "File:Pierre-Auguste Renoir - Acrobats at the Cirque Fernando (Francisca and Angelina Wartenberg) - 1922.440 - Art Institute of Chicago.jpg",
    "garden": "File:Vincent van Gogh - The Poet's Garden - 1933.433 - Art Institute of Chicago.jpg",
    "morisot": "File:Berthe Morisot - Woman at Her Toilette - 1924.127 - Art Institute of Chicago.jpg",
    "flowers": "File:Odilon Redon - Still Life with Flowers - 1988.141.22 - Art Institute of Chicago.jpg",
    "herring": "File:1937.1039 - The Herring Net.jpg",
    "ballet": "File:Edgar Degas - Ballet at the Paris Opéra - Google Art Project 2.jpg",
    "winter": "File:George Wesley Bellows - Love of Winter - 1914.1018 - Art Institute of Chicago.jpg",
    "temple": "File:Hubert Robert - The Old Temple - 1900.382 - Art Institute of Chicago.jpg",
    "musicLesson": "File:Géraerd Ter Borch - The Music Lesson - 1891.1 - Art Institute of Chicago.jpg",
    "lark": "File:Jules Breton, le chant de l'alouette.1884.jpg",
}


def fetch_bytes(url, *, allowed_host, max_bytes, content_prefix):
    """HTTPS·최종 호스트·형식·크기를 제한하고 작은 단위로 읽는다."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname != allowed_host:
        raise SystemExit(f"[중단] 허용되지 않은 주소: {url}")
    headers = {"User-Agent": USER_AGENT}
    if allowed_host == API_HOST:
        headers["AIC-User-Agent"] = USER_AGENT
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=120) as response:
                final = urllib.parse.urlparse(response.geturl())
                if final.scheme != "https" or final.hostname != allowed_host:
                    raise SystemExit(f"[중단] 허용되지 않은 이동 주소: {response.geturl()}")
                content_type = response.headers.get_content_type().lower()
                if not any(content_type.startswith(prefix) for prefix in content_prefix):
                    raise SystemExit(f"[중단] 응답 형식 오류: {content_type} / {url}")
                declared = response.headers.get("Content-Length")
                if declared and int(declared) > max_bytes:
                    raise SystemExit(f"[중단] 응답이 너무 큽니다: {declared}바이트 / {url}")
                chunks, total = [], 0
                while True:
                    chunk = response.read(64 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        raise SystemExit(f"[중단] 응답이 제한을 넘었습니다: {url}")
                    chunks.append(chunk)
                return b"".join(chunks)
        except urllib.error.HTTPError as error:
            if error.code == 429 or error.code >= 500:
                time.sleep(3 * (attempt + 1))
                continue
            raise
    raise SystemExit(f"[중단] 여러 번 재시도해도 받지 못함: {url}")


def read_json(url):
    payload = fetch_bytes(url, allowed_host=API_HOST, max_bytes=MAX_JSON,
                          content_prefix=("application/json",))
    try:
        return json.loads(payload)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise SystemExit(f"[중단] JSON 해석 실패: {url} / {error}") from error


def verify_image(payload, label):
    try:
        with Image.open(io.BytesIO(payload)) as image:
            image.verify()
            if image.format not in {"JPEG", "PNG", "WEBP"}:
                raise ValueError(f"허용되지 않은 이미지 형식 {image.format}")
    except Exception as error:
        raise SystemExit(f"[중단] 이미지 파일 검증 실패: {label} / {error}") from error


def commons_image(filename):
    params = urllib.parse.urlencode({
        "action": "query", "format": "json", "prop": "imageinfo", "maxlag": 3,
        "iiprop": "url|extmetadata", "iiurlwidth": 1200, "titles": filename,
    })
    url = f"https://{COMMONS_API_HOST}/w/api.php?" + params
    payload = fetch_bytes(url, allowed_host=COMMONS_API_HOST, max_bytes=MAX_JSON,
                          content_prefix=("application/json",))
    page = next(iter(json.loads(payload)["query"]["pages"].values()))
    if "missing" in page or not page.get("imageinfo"):
        raise SystemExit(f"[중단] Wikimedia Commons 파일 없음: {filename}")
    info = page["imageinfo"][0]
    license_name = info.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
    if "public domain" not in license_name.lower() and "cc0" not in license_name.lower():
        raise SystemExit(f"[중단] Commons 라이선스가 Public Domain/CC0가 아님: {filename} / {license_name}")
    image_url = info.get("thumburl") or info["url"]
    if urllib.parse.urlparse(image_url).hostname != COMMONS_IMAGE_HOST:
        raise SystemExit(f"[중단] Commons 이미지 호스트 오류: {image_url}")
    page_url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(filename.replace(" ", "_"), safe=":()'-,;éè&")
    return image_url, license_name, page_url


fields = "id,title,date_display,artist_display,image_id,is_public_domain,thumbnail"
ids = ",".join(str(item[0]) for item in WORKS.values())
url = f"https://{API_HOST}/api/v1/artworks?ids={ids}&limit={len(WORKS)}&fields={fields}"
records = {item["id"]: item for item in read_json(url)["data"]}
meta = {}

for index, (key, (art_id, title_prefix)) in enumerate(WORKS.items(), 1):
    item = records.get(art_id)
    if not item:
        raise SystemExit(f"[중단] 박물관 레코드 없음: {art_id}")
    if item.get("is_public_domain") is not True:
        raise SystemExit(f"[중단] AIC CC0 퍼블릭 도메인이 아님: {art_id} {item.get('title')}")
    if not item.get("title", "").startswith(title_prefix):
        raise SystemExit(f"[중단] 작품 제목 불일치: {art_id} {item.get('title')}")
    image_id = item.get("image_id")
    if not image_id:
        raise SystemExit(f"[중단] 작품 이미지 없음: {art_id}")

    official_image_url = f"https://{IMAGE_HOST}/iiif/2/{image_id}/full/843,/0/default.jpg"
    image_url, image_page_url = official_image_url, f"https://api.artic.edu/api/v1/artworks/{art_id}/manifest.json"
    image_license = "CC0 Public Domain Designation"
    target = OUT / f"{key}.jpg"
    if not target.exists():
        try:
            payload = fetch_bytes(official_image_url, allowed_host=IMAGE_HOST, max_bytes=MAX_IMAGE,
                                  content_prefix=("image/jpeg", "image/png", "image/webp"))
        except urllib.error.HTTPError as error:
            if error.code != 403:
                raise
            image_url, commons_license, image_page_url = commons_image(COMMONS_FILES[key])
            image_license = f"AIC CC0; Wikimedia Commons {commons_license}"
            payload = fetch_bytes(image_url, allowed_host=COMMONS_IMAGE_HOST, max_bytes=MAX_IMAGE,
                                  content_prefix=("image/jpeg", "image/png", "image/webp"))
        verify_image(payload, key)
        target.write_bytes(payload)
        time.sleep(1.1)  # 공식 권장 한도인 초당 1회보다 느리게 순차 요청한다.
    else:
        verify_image(target.read_bytes(), key)

    meta[key] = {
        "id": art_id,
        "title": item["title"],
        "date": item["date_display"],
        "artist": item["artist_display"],
        "image_url": image_url,
        "page_url": f"https://www.artic.edu/artworks/{art_id}",
        "image_page_url": image_page_url,
        "image_license": image_license,
        "is_public_domain": True,
        "credit": "Art Institute of Chicago collection; AIC CC0, with verified Commons mirror fallback",
        "width": item.get("thumbnail", {}).get("width"),
        "height": item.get("thumbnail", {}).get("height"),
    }
    print(f"  [{index}/{len(WORKS)}] {key}.jpg  {target.stat().st_size:,}b", flush=True)

META_FILE.parent.mkdir(parents=True, exist_ok=True)
META_FILE.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"완료: AIC CC0 검증 명화 {len(meta)}점 -> {OUT.resolve()}")
