#!/usr/bin/env python3
import csv
import html
import os
import re
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "centers.csv"
DOCS_DIR = ROOT / "docs"
CENTER_DIR = DOCS_DIR / "centers"

def slugify(name: str, fallback_id: int) -> str:
    normalized = re.sub(r"[\s]+", "-", name.strip().lower())
    cleaned = re.sub(r"[^a-z0-9\-\u4e00-\u9fff]+", "", normalized)
    return cleaned or f"center-{fallback_id}"

def load_centers() -> List[Dict[str, str]]:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"找不到資料檔案: {DATA_FILE}")

    centers: List[Dict[str, str]] = []
    with DATA_FILE.open(encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            centers.append({k: (v or "").strip() for k, v in row.items()})
    return centers

def ensure_dirs():
    CENTER_DIR.mkdir(parents=True, exist_ok=True)


def render_index(centers: List[Dict[str, str]]):
    items = []
    for idx, center in enumerate(centers, start=1):
        slug = slugify(center["name"], idx)
        items.append(
            f"<li><a href=\"centers/{slug}.html\">{html.escape(center['name'])}</a>"
            f"<span class=\"meta\">（{html.escape(center['city'])} {html.escape(center['district'])}）</span></li>"
        )

    index_html = f"""<!DOCTYPE html>
<html lang=\"zh-Hant\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>全國親子館索引</title>
  <link rel=\"stylesheet\" href=\"styles.css\" />
</head>
<body>
  <header>
    <h1>全國親子館索引</h1>
    <p>點擊下方列表以查看各親子館的詳細頁面。</p>
  </header>
  <main>
    <ul class=\"center-list\">
      {''.join(items)}
    </ul>
  </main>
  <footer>
    <p>由資料檔 <code>data/centers.csv</code> 自動產生。更新資料後執行 <code>python scripts/generate_sites.py</code> 重新生成。</p>
  </footer>
</body>
</html>"""

    (DOCS_DIR / "index.html").write_text(index_html, encoding="utf-8")


def render_center_page(center: Dict[str, str], idx: int):
    slug = slugify(center["name"], idx)
    map_query = html.escape(center["address"])
    google_maps_link = f"https://www.google.com/maps/search/?api=1&query={map_query}"

    page_html = f"""<!DOCTYPE html>
<html lang=\"zh-Hant\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>{html.escape(center['name'])}</title>
  <link rel=\"stylesheet\" href=\"../styles.css\" />
</head>
<body>
  <header class=\"detail-header\">
    <a class=\"back\" href=\"../index.html\">← 返回索引</a>
    <h1>{html.escape(center['name'])}</h1>
    <p class=\"location\">{html.escape(center['city'])} {html.escape(center['district'])}</p>
  </header>
  <main class=\"detail\">
    <dl>
      <dt>地址</dt><dd><a href=\"{google_maps_link}\" target=\"_blank\" rel=\"noopener noreferrer\">{html.escape(center['address'])}</a></dd>
      <dt>電話</dt><dd><a href=\"tel:{html.escape(center['phone'])}\">{html.escape(center['phone'])}</a></dd>
      <dt>官方網站</dt><dd><a href=\"{html.escape(center['website'])}\" target=\"_blank\" rel=\"noopener noreferrer\">{html.escape(center['website'])}</a></dd>
      <dt>開放時間</dt><dd>{html.escape(center['opening_hours'])}</dd>
    </dl>
  </main>
  <footer>
    <p>資料來源：<code>data/centers.csv</code>。更新後可重新產生本頁。</p>
  </footer>
</body>
</html>"""

    (CENTER_DIR / f"{slug}.html").write_text(page_html, encoding="utf-8")


def copy_styles():
    styles = """/* 簡潔的版面樣式，適合 GitHub Pages */
:root {
  --bg: #f8f9fa;
  --text: #1f2933;
  --primary: #2563eb;
  --card: #ffffff;
  --muted: #52606d;
}

* { box-sizing: border-box; }
body {
  margin: 0;
  padding: 0;
  font-family: 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  background: var(--bg);
  color: var(--text);
}
header {
  padding: 2rem 1.5rem;
  background: linear-gradient(135deg, #eff6ff, #dbeafe);
  text-align: center;
}
header h1 { margin: 0 0 0.5rem; }
header p { margin: 0; color: var(--muted); }

main { padding: 1.5rem; }
.center-list { list-style: none; padding: 0; max-width: 960px; margin: 0 auto; }
.center-list li { background: var(--card); padding: 1rem 1.25rem; border-radius: 12px; margin-bottom: 0.75rem; box-shadow: 0 2px 4px rgba(0,0,0,0.04); display: flex; justify-content: space-between; align-items: center; }
.center-list a { color: var(--primary); text-decoration: none; font-weight: 600; }
.center-list .meta { color: var(--muted); font-size: 0.95rem; }
.center-list li:hover { transform: translateY(-1px); box-shadow: 0 4px 10px rgba(0,0,0,0.06); }

.detail-header { text-align: left; }
.detail-header .back { display: inline-block; margin-bottom: 0.75rem; color: var(--primary); text-decoration: none; }
.detail { max-width: 720px; margin: 0 auto; background: var(--card); padding: 1.5rem; border-radius: 12px; box-shadow: 0 2px 6px rgba(0,0,0,0.05); }
.detail dl { display: grid; grid-template-columns: 120px 1fr; gap: 0.5rem 1rem; margin: 0; }
.detail dt { font-weight: 700; color: var(--muted); }
.detail dd { margin: 0; }
.detail a { color: var(--primary); text-decoration: none; }
footer { padding: 1rem 1.5rem; text-align: center; color: var(--muted); font-size: 0.9rem; }
@media (max-width: 640px) {
  .center-list li { flex-direction: column; align-items: flex-start; }
  .detail dl { grid-template-columns: 1fr; }
}
"""
    (DOCS_DIR / "styles.css").write_text(styles, encoding="utf-8")


def generate():
    ensure_dirs()
    centers = load_centers()
    copy_styles()
    render_index(centers)
    for idx, center in enumerate(centers, start=1):
        render_center_page(center, idx)
    print(f"Generated {len(centers)} center pages into {CENTER_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    generate()
