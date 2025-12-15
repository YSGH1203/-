# 全國親子館靜態網站

這個專案會根據 `data/centers.csv` 的資料，自動產生 GitHub Pages 用的靜態網站，為每間親子館建立獨立頁面並提供索引頁。

## 準備資料

1. 編輯 `data/centers.csv`，欄位包含：`name, city, district, address, phone, website, opening_hours`。
2. CSV 必須採用 UTF-8 編碼，第一列為欄位名稱。

## 產生靜態頁面

執行下方指令會更新 `docs/` 內容，並為每間親子館建立一個 HTML 檔：

```bash
python scripts/generate_sites.py
```

產生後的結果：
- `docs/index.html`：所有親子館的列表索引。
- `docs/centers/{館名}.html`：各館的詳細頁面（檔名會自動去除空白與符號，必要時以流水號補足）。
- `docs/styles.css`：共同樣式。

## 部署到 GitHub Pages

1. 在 GitHub 專案設定中開啟 Pages，Source 選擇「Deploy from a branch」。
2. 分支選擇主要開發分支（例如 `main`），資料夾選擇 `/docs`。
3. 儲存設定後，GitHub Pages 就會自動發布 `docs/` 目錄下的靜態網站。

## 重新產生

更新 `data/centers.csv` 後，重新執行 `python scripts/generate_sites.py`，再將變更推送到 GitHub，Pages 就會自動同步最新的親子館頁面。
