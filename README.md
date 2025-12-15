# 全國親子館 GitHub Pages 產生器

這個專案會根據 `data/centers.json` 產生 GitHub Pages 靜態網站，為每間親子館建立一個獨立頁面並在首頁彙整清單。

## 使用方式
1. 將完整的名冊資料填入 `data/centers.json`，格式為陣列，每筆包含 `name`、`city`、`district`、`address`、`phone`、`website`、`description` 等欄位。
2. 執行 `python build.py` 會重新產出 `docs/` 目錄。
3. 將 `docs` 設定為 GitHub Pages 的來源，即可公開瀏覽。

目前的 `data/centers.json` 內附三筆示範資料，便於預覽版型，替換後再重新執行建置即可。
