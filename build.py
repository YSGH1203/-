import json
import re
from pathlib import Path
from typing import List, Dict

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "centers.json"
OUTPUT_DIR = ROOT / "docs"
CENTER_DIR = OUTPUT_DIR / "centers"


def slugify(name: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", name)
    slug = slug.strip().lower()
    slug = re.sub(r"[\s_]+", "-", slug)
    return slug or "center"


def load_centers() -> List[Dict]:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Missing data file: {DATA_PATH}")
    with DATA_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("Data file must contain a list of centers")
    return data


def render_page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang=\"zh-Hant\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>{title}</title>
  <link rel=\"stylesheet\" href=\"/styles.css\" />
</head>
<body>
  <header class=\"site-header\">
    <div class=\"container\">
      <a class=\"brand\" href=\"/\">全國親子館</a>
    </div>
  </header>
  <main class=\"container\">
    {body}
  </main>
  <footer class=\"site-footer\">
    <div class=\"container\">更新時間：由資料檔案自動產生</div>
  </footer>
</body>
</html>"""


def build_index(centers: List[Dict]):
    cards = []
    for center in centers:
        name = center.get("name", "未命名親子館")
        city = center.get("city", "")
        address = center.get("address", "")
        slug = slugify(name)
        cards.append(
            f"""
            <article class=\"card\">
              <h2><a href=\"/centers/{slug}/\">{name}</a></h2>
              <p class=\"muted\">{city}</p>
              <p>{address}</p>
            </article>
            """
        )
    body = """
    <section>
      <h1>全國親子館名冊</h1>
      <p>以下列表由資料檔案自動產生，每個親子館都有獨立的介紹頁面。</p>
      <div class=\"grid\">
    """ + "\n".join(cards) + "\n</div>\n</section>"
    index_html = render_page("全國親子館", body)
    (OUTPUT_DIR / "index.html").write_text(index_html, encoding="utf-8")


def build_center_pages(centers: List[Dict]):
    for center in centers:
        name = center.get("name", "未命名親子館")
        slug = slugify(name)
        city = center.get("city", "")
        district = center.get("district", "")
        address = center.get("address", "")
        phone = center.get("phone", "")
        website = center.get("website", "")
        description = center.get("description", "")

        contact_rows = []
        if city:
            contact_rows.append(f"<li><strong>縣市：</strong>{city}</li>")
        if district:
            contact_rows.append(f"<li><strong>行政區：</strong>{district}</li>")
        if address:
            contact_rows.append(f"<li><strong>地址：</strong>{address}</li>")
        if phone:
            contact_rows.append(f"<li><strong>電話：</strong><a href=\"tel:{phone}\">{phone}</a></li>")
        if website:
            contact_rows.append(f"<li><strong>網站：</strong><a href=\"{website}\">{website}</a></li>")

        detail = "\n".join(contact_rows)
        body = f"""
        <nav class=\"breadcrumb\"><a href=\"/\">首頁</a> / {name}</nav>
        <section class=\"detail\">
          <h1>{name}</h1>
          <p class=\"muted\">{city} {district}</p>
          <ul class=\"info\">
            {detail}
          </ul>
          <p>{description}</p>
        </section>
        """
        page_html = render_page(name, body)
        center_path = CENTER_DIR / slug
        center_path.mkdir(parents=True, exist_ok=True)
        (center_path / "index.html").write_text(page_html, encoding="utf-8")


def copy_assets():
    styles = (ROOT / "styles.css").read_text(encoding="utf-8")
    (OUTPUT_DIR / "styles.css").write_text(styles, encoding="utf-8")


def main():
    centers = load_centers()
    CENTER_DIR.mkdir(parents=True, exist_ok=True)
    build_index(centers)
    build_center_pages(centers)
    copy_assets()
    print(f"Built {len(centers)} center pages.")


if __name__ == "__main__":
    main()
