# 期末複習：生醫材料＋有機分析（合併網站）

- `index.html` 總覽與重疊主題、`bio.html` 生醫、`organic.html` 有機。這三個檔由程式產生，不要直接改。
- 重建：`python build/build.py`。來源是 `../biomaterials-final-site/index.html` 和 `../organic-analysis-final/index.html`（只讀）。
- 新增考古題與同學答案對照：`build/s14.py`。重疊主題：`build/overlap.py`。首頁：`build/home.html`。
- 生醫頁的手寫筆跡用 `.wrap` 子元素的序號定位。新增區塊要加 class `added`，才會排在序號最後，不會讓舊筆跡錯位。
