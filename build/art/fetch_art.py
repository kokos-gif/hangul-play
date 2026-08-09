"""Fetch verified public-domain masterpiece images from the Art Institute of Chicago."""
import json
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
OUT = ROOT / "assets" / "img" / "art"
OUT.mkdir(parents=True, exist_ok=True)
META_FILE = ROOT / "assets" / "artworks.json"

# Exact collection IDs avoid accidentally downloading a similarly titled work.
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
}

# Wikimedia Commons mirrors of the same AIC works. Their file records carry
# Public Domain Mark or CC0 and remain accessible when the museum IIIF CDN
# presents an interactive Cloudflare challenge to command-line downloaders.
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
}


def fetch_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": "HangulKidsArt/1.0"})
    for attempt in range(6):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except urllib.error.HTTPError as error:
            if error.code == 429 or error.code >= 500:
                time.sleep(3 * (attempt + 1)); continue
            raise
    raise SystemExit(f"[중단] 여러 번 재시도해도 받지 못함: {url}")


def read_json(url):
    return json.loads(fetch_bytes(url))


def commons_image(filename):
    params = urllib.parse.urlencode({
        "action": "query", "format": "json", "prop": "imageinfo",
        "iiprop": "url|extmetadata", "iiurlwidth": 1200, "titles": filename,
    })
    payload = read_json("https://commons.wikimedia.org/w/api.php?" + params)
    page = next(iter(payload["query"]["pages"].values()))
    if "missing" in page or not page.get("imageinfo"):
        raise SystemExit(f"[중단] Wikimedia Commons 파일 없음: {filename}")
    info = page["imageinfo"][0]
    license_name = info.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
    if "public domain" not in license_name.lower() and "cc0" not in license_name.lower():
        raise SystemExit(f"[중단] 허용되지 않은 Commons 라이선스: {filename} / {license_name}")
    page_url = ("https://commons.wikimedia.org/wiki/" +
                urllib.parse.quote(filename.replace(" ", "_"), safe=":()'-,;éè&"))
    return (info.get("thumburl") or info["url"], license_name, page_url)


fields = "id,title,date_display,artist_display,image_id,is_public_domain,thumbnail"
ids = ",".join(str(item[0]) for item in WORKS.values())
url = f"https://api.artic.edu/api/v1/artworks?ids={ids}&limit={len(WORKS)}&fields={fields}"
records = {item["id"]: item for item in read_json(url)["data"]}
meta = {}

for index, (key, (art_id, title_prefix)) in enumerate(WORKS.items(), 1):
    item = records.get(art_id)
    if not item:
        raise SystemExit(f"[중단] 박물관 레코드 없음: {art_id}")
    if not item.get("is_public_domain"):
        raise SystemExit(f"[중단] 퍼블릭 도메인이 아님: {art_id} {item.get('title')}")
    if not item.get("title", "").startswith(title_prefix):
        raise SystemExit(f"[중단] 작품 제목 불일치: {art_id} {item.get('title')}")
    if not item.get("image_id"):
        raise SystemExit(f"[중단] 작품 이미지 없음: {art_id}")

    image_url, image_license, image_page_url = commons_image(COMMONS_FILES[key])
    target = OUT / f"{key}.jpg"
    if not target.exists():
        target.write_bytes(fetch_bytes(image_url))
        time.sleep(2)  # Fetch one image at a time and stay below Commons rate limits.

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
        "credit": "Art Institute of Chicago collection; public-domain image via Wikimedia Commons",
        "width": item.get("thumbnail", {}).get("width"),
        "height": item.get("thumbnail", {}).get("height"),
    }
    print(f"  [{index}/{len(WORKS)}] {key}.jpg  {target.stat().st_size:,}b", flush=True)

META_FILE.parent.mkdir(parents=True, exist_ok=True)
META_FILE.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"완료: 퍼블릭 도메인 명화 {len(meta)}점 -> {OUT.resolve()}")
