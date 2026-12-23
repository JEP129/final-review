# 期末複習：生醫材料＋有機分析（合併網站）

- `index.html` 總覽與重疊主題、`bio.html` 生醫、`organic.html` 有機、`guide.html` 有機教學（20 課，題目→動畫→解說→英文作答→填空→手寫）、`exam.html` 有機練習。這五個檔由程式產生，不要直接改。
- 重建：`python build/build.py`。來源是 `../biomaterials-final-site/index.html` 和 `../organic-analysis-final/index.html`（只讀）。
- 新增考古題與同學答案對照：`build/s14.py`。重疊主題：`build/overlap.py`。首頁：`build/home.html`。
- 生醫頁的手寫筆跡用 `.wrap` 子元素的序號定位。新增區塊要加 class `added`，才會排在序號最後，不會讓舊筆跡錯位。
- 考試語言：生醫可用中文作答，有機要全英文。題目中譯與生醫中文作答在 `build/lang.py`，有機英文作答由原站的 English 段落逐點拆行。
- 生醫練習區：`build/practice.js`、`practice.css`，網址 `bio.html#practice`。
- 有機練習：`exam.html`（23 題＝9 題考古＋14 題老師星號），內容在 `build/exam.py`，樣式與程式在 `build/guide/exam.css`、`exam.js`。題目照原卷逐字抄。逐點詳解（英文寫法、中文意思、原因、容易寫錯）在 `build/exam_pts.py`。自評鍵 `org_practice_v1`、手寫鍵 `org:題號` 沿用舊練習區；`organic.html#practice` 會轉到這頁。
- 生醫原 17 題的舊答案收在 `.oldwrap`，上面有舊筆跡時才顯示；筆跡座標仍以舊版面存放，換算在 `build.py` 的 `moved()`。
- 今年範圍：生醫＝11/25、12/02、12/16 板書＋參考書 Ch12、Ch13；有機＝期末講義 CH5–CH7。分組寫在 `build/build.py` 的 `PORDER`，種類 `out` 是期中範圍的舊題，排最後、不計入題數與自測。
- 板書補充題（14 題）：`build/board.py` 與 `s14.py` 的 `STAR`；題幹照板書擬，圖從同一節筆記複製。
- 練習區手寫：`build/pad.js`，筆跡以「科目:題號」為鍵存在瀏覽器 IndexedDB（`final-review-practice`），和筆記頁的筆跡分開。
- 有機教學：`build/course.py` 組頁；內容在 `build/guide/raman.py`、`thermal.py`、`mass.py`，動畫在同名 `.js`，引擎是 `engine.js`（draw 只由進度 p 和選項決定畫面）。組建時會檢查動畫名稱、講義圖和填空答案。手寫筆跡鍵是 `guide:gNN`。
- 教學影片：`videos/`（21 支，g00 是總覽，其餘對應同編號的課）。影片有更新時先跑 `python build/videos.py`（從 `../有機教學影片` 複製、做封面和長度表），再跑 `build.py`。
