---
puppeteer:
  displayHeaderFooter: true
  scale: 1.15
  headerTemplate: '<div style="font-size: 11px; margin: 0 auto;">第十三週：實作專案四 — AI 協作：Phase 2 生成（Gemini 網頁版）— 手動協作生成多頁網站與真實素材</div>'
  footerTemplate: '<div style="font-size: 11px; margin: 0 auto;">第 <span class="pageNumber"></span> 頁 / 共 <span class="totalPages"></span> 頁</div>'
  margin:
    top: "1.5cm"
    bottom: "1.5cm"
    left: "1.5cm"
    right: "1.5cm"
---

<style>
  /* 全域字型、字級與行距 */
  body {
    font-size: 16pt !important;
    line-height: 1.7 !important;
    font-family: "Microsoft JhengHei", "PingFang TC", "Helvetica Neue", sans-serif;
    overflow-wrap: break-word !important;
    word-wrap: break-word !important;
  }

  /* 階層標題微調 */
  h1 { font-size: 30pt !important; margin-bottom: 0.5em !important; }
  h2 { font-size: 24pt !important; page-break-before: always; break-before: page; }
  h3 { font-size: 20pt !important; }
  h4 { font-size: 18pt !important; }

  /* 長段落、清單與引文避免溢出或跨頁截斷 */
  html body p,
  html body li,
  html body blockquote {
    overflow-wrap: break-word !important;
    word-wrap: break-word !important;
    max-width: 100% !important;
  }

  html body blockquote {
    overflow: visible !important;
    page-break-inside: auto !important;
    break-inside: auto !important;
    padding: 8px 15px !important;
  }

  /* 表格文字放大與排版優化（覆寫 MPE 預設 keep-all 與 overflow: auto，避免寬度溢出截斷） */
  html body table {
    display: table !important;
    width: 100% !important;
    max-width: 100% !important;
    table-layout: auto !important;
    overflow: visible !important;
    word-break: normal !important;
    overflow-wrap: anywhere !important;
    box-sizing: border-box !important;
  }

  html body table,
  html body th,
  html body td {
    font-size: 15pt !important;
    line-height: 1.5 !important;
    white-space: normal !important;
    word-break: break-word !important;
    overflow-wrap: anywhere !important;
  }

  html body tr {
    page-break-inside: avoid;
    break-inside: avoid;
  }

  /* 圖片寬度自適應頁面 */
  html body img {
    max-width: 100% !important;
    height: auto !important;
    display: block;
    margin: 16px auto;
  }

  /* 行內代碼與程式碼區塊分離設定（pre > code 置後以維持更高權重，防止 MPE 覆寫造成 PDF 截斷） */
  html body code {
    font-size: 13pt !important;
    font-family: Consolas, "Courier New", monospace !important;
    white-space: normal !important;
    word-wrap: break-word !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
  }

  html body pre,
  html body pre[class*="language-"],
  html body .highlight pre,
  html body pre > code,
  html body code[class*="language-"] {
    font-size: 12.5pt !important;
    line-height: 1.55 !important;
    font-family: Consolas, "Courier New", monospace !important;
    white-space: pre-wrap !important;
    word-wrap: break-word !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
  }

  html body pre,
  html body pre[class*="language-"],
  html body .highlight pre {
    overflow: visible !important;
    overflow-x: visible !important;
    page-break-inside: auto !important;
    break-inside: auto !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
  }

  @media print {
    html body pre,
    html body pre[class*="language-"],
    html body .highlight pre,
    html body pre > code,
    html body code[class*="language-"] {
      white-space: pre-wrap !important;
      overflow-wrap: anywhere !important;
      word-break: break-word !important;
      overflow: visible !important;
      page-break-inside: auto !important;
      break-inside: auto !important;
    }

    html body code {
      white-space: normal !important;
      overflow-wrap: anywhere !important;
      word-break: break-word !important;
    }

    html body blockquote {
      overflow: visible !important;
      page-break-inside: auto !important;
      break-inside: auto !important;
    }

    html body table {
      display: table !important;
      overflow: visible !important;
      word-break: break-word !important;
    }

    /* h2 已強制換頁，隱藏緊鄰 h2 前的分隔線，避免產生只有一條線的空白頁 */
    html body hr:has(+ h2) {
      display: none !important;
    }
  }
</style>

---

# 第十三週：實作專案四 — AI 協作：Phase 2 生成（Gemini 網頁版）— 手動協作生成多頁網站與真實素材 (Phase 2: Multi-Page Generation & Assets)

**課程名稱**：網頁設計 (Webpage Design)
**授課教師**：林頌堅 副教授 (Prof. Sung-Chien Lin)
**授課單位**：世新大學 資訊傳播學系
**聯絡方式**：scl@mail.shu.edu.tw
**核心工具**：Google Gemini 網頁版 (`gemini.google.com`)、GitHub Desktop、VS Code、Google Chrome / Edge

---

## 本週學習目標 (Weekly Mission)

歡迎來到最令人興奮的實作週 —— **Phase 2：生成**（Generation）！

上週大家已經透過 Gemini 完成並備份了包含「技術選型護欄」的 `PRD.md` 與 `implementation_plan.md`。這週我們同樣**不須依賴 Antigravity 代理人軟體，只使用免費的 Google Gemini 網頁版搭配 VS Code 與 GitHub Desktop**，只要掌握正確的「上下文餵養與分段生成工作流」，就能穩定產出 4 個風格完全統一的純淨 HTML5 分頁、外部共用 `style.css` 與原生 `script.js`，並用 Gemini 繪圖功能打造高質感商業配圖！

完成本週學習後，你將能夠：
1. **掌握「上下文鎖定 ＋ 分檔接力生成」工作流**：透過上傳 `PRD.md` 與 `implementation_plan.md` 給 Gemini，先定錨共用 `style.css`、`script.js` 與首頁 `index.html`，再接力生成其餘 3 頁，徹底解決網頁版 AI「複製貼上走樣」的痛點。
2. **多頁面原生代碼解讀與品管**：在 VS Code 中印證第 3～5 週所學，檢查 4 個 HTML 頁面（`index.html`、`team.html`、`services.html`、`contact.html`）的語意標籤、跨頁相對連結與外部 `style.css` 的 `:root` 色票變數。
3. **善用 GitHub Desktop 檢視 Visual Diff**：將 Gemini 產出的修改貼回 VS Code 存檔後，在 GitHub Desktop 查看紅（`-`）綠（`+`）代碼差異，掌握版本主導權。
4. **點選「原生 JS 微互動點餐單」賦能**：不必引入複雜的前端框架，指揮 Gemini 用幾十行純 DOM JavaScript 為網站注入漢堡選單、分類篩選或手風琴摺疊等靈動體驗（並加上跨頁防呆檢查）。
5. **用 Gemini 生圖功能打造專屬真實素材**：直接在 Gemini 對話框生成高畫質商業圖片、下載存入 `img/` 資料夾並更新路徑，徹底擺脫灰色假圖佔位符 (`via.placeholder.com`)，最後於 GitHub Desktop 完成 Commit 與 Push！

---

## Ⅰ. 生成核心觀念：如何用網頁版 Gemini 做出不走樣的多頁原生網站？

過去在網頁版 ChatGPT 或 Gemini 寫多頁網站時，新手最容易掉進「地獄般的複製貼上災難」：
- 請 AI 寫首頁 ➔ 存成 `index.html`。
- 隔天開新視窗請 AI 寫專業團隊與服務項目頁 ➔ 結果兩邊的導覽列結構與 CSS Class 名稱完全對不上，樣式全部跑掉！
- 修改網頁時不小心漏貼了閉合標籤 `</div>`，整個排版瞬間崩壞。

其實只要掌握以下 **三大黃金協作心法**，純用 **網頁版 Gemini ＋ VS Code ＋ GitHub Desktop** 也能做出跟工程師團隊一樣整齊乾淨的多頁網站：

![Phase 2 Gemini 網頁版核心工作流：上下文鎖定與接力生成](img/diagram_13_gemini_generation_flow.png)

1. **上傳 `PRD.md` 與 `implementation_plan.md` 當作記憶錨點**：在 Gemini 對話框左下角點擊 **`+`（上傳檔案）**，直接把上週存好的兩份 `.md` 規格書丟給它（若無法直接上傳，也可全選內容複製貼上），讓 Gemini 一開始就 100% 對齊所有色彩代碼、分頁結構與技術紅線。
2. **「先建共用骨架，再接力生分頁」**：不要一次叫 Gemini 吐出 6 個檔案（否則回覆太長一定會被截斷或偷工減料寫 `<!-- 此處省略 -->`！）。我們先請它產出 **`style.css` + `script.js` + `index.html`** 確立全站共用的 `<header>` 導覽列、`<footer>` 頁尾與 CSS Class 名稱；接著在**同一個對話中**請它嚴格沿用這套結構，逐頁或分批產出 `team.html`、`services.html`、`contact.html`。
3. **用 GitHub Desktop 當你的 Visual Diff 檢查台**：每次請 Gemini 修改某個檔案並覆蓋貼回 VS Code 存檔（`Ctrl + S`）後，切到 **GitHub Desktop 的「Changes」窗格**，就能看到清楚的綠色加號（`+`）與紅色減號（`-`），一眼看出 Gemini 改了哪幾行、有沒有誤刪原本寫好的段落！

> 💡 **老師的真心話**
> 用網頁版 Gemini 做多頁網站，最忌諱「在一個空白對話裡隨口一句『幫我寫 services.html』」。一定要讓它手邊握有 `PRD.md` 與 `index.html` / `style.css` 作為對照範本！只要把規格文件帶在身邊，網頁版 Gemini 一樣能產出極高一致性的原生代碼。

---

## Ⅱ. 實戰任務一：依藍圖分段生成 — 建立 4 大分頁與原生樣式架構 (Scaffolding Multi-Page Site)

### 操作步驟：

#### 步驟 0：確認本機檔案就緒，並將藍圖餵給 Gemini
1. **確認上週企劃檔都在本機**：如果你換了一台電腦教室座位，先打開 **GitHub Desktop**，將你的專案倉庫 `Clone` 下來（或點擊右上角 `Fetch origin` / `Pull origin` 拉取最新進度），再用 **VS Code** 開啟該專案資料夾，確認裡面已經有 `PRD.md` 與 `implementation_plan.md`。
2. **建立 `img/` 資料夾**：在 VS Code 左側檔案總管點擊「新增資料夾」，先建好一個空的 `img` 資料夾備用。
3. **開啟全新的 Gemini 對話並上傳規格書**：前往 `https://gemini.google.com` 開啟新對話，點擊輸入框的 **`+`（上傳檔案）**，選取電腦裡的 **`PRD.md`** 與 **`implementation_plan.md`**（若無法上傳 `.md` 副檔名，可在 VS Code 中用 `Ctrl + A` 全選複製內容，直接貼在下方提示詞的最前面）。

#### 步驟 1：第一棒 — 先生成共用 `style.css`、`script.js` 與首頁 `index.html`
在附上 `PRD.md` 與 `implementation_plan.md` 後，於 Gemini 對話框輸入以下「第一棒定錨提示詞」：

```text
我已附上本專案的 PRD.md 與 implementation_plan.md。
現在正式進入實作階段！請嚴格遵守技術護欄（純原生 HTML5 + 外部
style.css + 原生 script.js，嚴禁引入 Vue、React、Tailwind 等任何
前端框架，也嚴禁省略程式碼寫「...此處省略...」）。

請先為我建立「全站共用骨架與首頁」，依序使用三個獨立的程式碼區塊
完整輸出以下 3 個檔案：
1. 【style.css】：於 :root 定義 PRD 中的品牌色票變數、引入 Google
   Fonts，並運用 Flexbox、CSS Grid 與 @media (max-width: 768px)
   實作響應式排版 (RWD)，包含頂部導覽列、手機版漢堡選單與頁尾樣式。
2. 【script.js】：使用純原生 JavaScript 實作手機版頂部導覽列的漢堡
   選單開合功能（並預留後續微互動空間）。
3. 【index.html】：完整語意化 HTML5 結構，引入 style.css 與
   script.js；頂部 <header> 導覽列包含 4 個分頁的相對連結
   (index.html, team.html, services.html, contact.html，禁止開頭加
   斜線 /) 且首頁加上 .active 高亮；圖片先暫時使用統一的佔位圖或先
   預留正確的 img/ 路徑與詳細 alt 描述。
```

生成完畢後，請依序操作：
1. 點擊 Gemini 第一個 `css` 程式碼區塊右上角的 **「複製程式碼」** ➔ 在 **VS Code** 新增檔案 **`style.css`** ➔ 貼上並存檔（`Ctrl + S`）。
2. 複製第二個 `javascript` 程式碼區塊 ➔ 在 **VS Code** 新增檔案 **`script.js`** ➔ 貼上並存檔。
3. 複製第三個 `html` 程式碼區塊 ➔ 在 **VS Code** 新增檔案 **`index.html`** ➔ 貼上並存檔。

#### 步驟 2：第二棒 — 在同一個對話接力生成其餘 3 個分頁
**不要開新視窗！** 直接在**同一個 Gemini 對話**下方繼續輸入接力指令，讓它 100% 沿用剛剛定錨的 `<header>`、`<footer>` 與 CSS Class：

```text
太棒了！接下來請嚴格沿用剛才 index.html 完全相同的 <header> 導覽列、
<footer> 頁尾 HTML 結構，以及 style.css 的 CSS Class 命名，依
PRD.md 與 implementation_plan.md 的規格，完整輸出其餘 3 個分頁：
1. 【team.html】（專業團隊頁：將導覽列「專業團隊」連結加上 .active）
2. 【services.html】（服務項目頁：將導覽列「服務項目」連結加上 .active）
3. 【contact.html】（聯絡方式頁：將導覽列「聯絡與預約」連結加上 .active，
   包含世新大學周邊文教區 Google 地圖與初談預約表單）

【重要規定】：
- 每個檔案都必須完整輸出，嚴禁偷懶寫
  「<!-- 導覽列與頁尾同 index.html 省略 -->」！
- 如果三個檔案太長，請先完整輸出 team.html，等我說「繼續」再輸出下
  一個，確保每一行都不被截斷。
```

*(小技巧：若 Gemini 一次輸出 3 個 HTML 頁面時在後半段中斷停住，只要輸入「**請繼續從中斷處完整輸出下一個檔案**」，或一次只請它輸出一個檔案（例如先寫 `team.html`，再寫 `services.html`、`contact.html`），就能確保 100% 完整不缺漏！)*

依序在 **VS Code** 中建立 **`team.html`**、**`services.html`**、**`contact.html`**，貼上代碼並按下 `Ctrl + S` 存檔！

#### 步驟 3：在瀏覽器實測跳轉 ＋ 切換到 GitHub Desktop 驗證
1. **瀏覽器實測**：到你的專案資料夾中雙擊 **`index.html`**（或使用 VS Code 右鍵 `Open with Live Server`），在 Chrome / Edge 中點擊頂部導覽列的四個按鈕，確認 4 個分頁能順暢互相跳轉，而且排版風格完全一致！
2. **切換到 GitHub Desktop 驗證**：打開 GitHub Desktop，左側 **"Changes"** 列表會瞬間冒出這 6 個乾淨檔案，全部閃耀著綠色 `+` 號，且完全沒有 `package.json` 或 `node_modules` 等框架雜訊，代表乾淨的專案骨架已實體落地在你的硬碟中：

```text
muhsin-clinic/
├── PRD.md                  (上週完成的施工藍圖與技術護欄)
├── implementation_plan.md  (上週完成的實作架構計畫)
├── index.html              (1. 品牌首頁：Hero Banner、理念與流程)
├── team.html               (2. 專業團隊：所長專欄、團隊卡片與倫理)
├── services.html           (3. 服務項目：諮商分類、收費與 FAQ)
├── contact.html            (4. 聯絡預約：交通地圖、預約表單與 1925)
├── style.css               (全站共用樣式表：:root 色票與 RWD 排版)
├── script.js               (全站共用原生 JS：漢堡選單與微互動)
└── img/                    (專屬圖片素材庫)
```

> 💡 **老師的真心話**
> 把代碼複製貼進 VS Code 後，千萬不要直接關掉視窗就以為完成了！一定要先在瀏覽器點開 `index.html` 把 4 個頁面都點過一遍，再切到 GitHub Desktop 親眼確認左側清單只有這 6 個標準檔案（沒有多餘的雜訊檔）。這套「先建共用骨架 ➔ 同對話接力分頁 ➔ 雙重驗證」的流程，就是使用網頁版 AI 開發多頁網站零失誤的秘密武器！

---

## Ⅲ. 實戰任務二：多頁原生代碼導讀 — 印證前半學期所學！ (Native Code Anatomy)

因為我們在 PRD 中設定了精準的技術護欄，現在請在 VS Code 中點開 `index.html`、`services.html` 與 `style.css` —— 你會驚喜地發現，裡面的每一行代碼都與第 3～5 週課堂所學完全呼應！

![原生網頁三劍客代碼導讀：印證第 3～5 週課堂所學](img/diagram_13_code_anatomy.png)

### 1. 乾淨易讀的跨頁相對路徑導覽列 (`<nav>`)
檢查 4 個 HTML 檔案頂部的 `<nav>`，確認沒有被 Gemini 偷懶寫成「`<!-- 導覽列同上 -->`」，且所有連結皆使用語意清晰的類別名稱與相對路徑：

```html
<!-- 共用導覽列結構範例 (services.html) -->
<header class="site-header">
  <nav class="navbar container">
    <a href="index.html" class="brand-logo">牧心心理治療所</a>
    <button class="menu-toggle" id="menuToggle" aria-label="開啟選單">
      ☰
    </button>
    <ul class="nav-links" id="navLinks">
      <li><a href="index.html" class="nav-link">首頁</a></li>
      <li><a href="team.html" class="nav-link">專業團隊</a></li>
      <!-- 當前頁面高亮 (.active) -->
      <li><a href="services.html" class="nav-link active">服務項目</a></li>
      <li><a href="contact.html" class="nav-link">聯絡與預約</a></li>
    </ul>
  </nav>
</header>
```

### 2. 外部樣式表 `style.css` 的 `:root` 色票變數與 RWD 斷點
打開 `style.css` 最上方，觀察 Gemini 如何運用 **CSS Custom Properties（CSS 自訂變數）** 集中管理你在 `PRD.md` 定義的溫暖療癒色票，並搭配 `@media` 實作手機版單欄切換：

```css
/* 全站統一色票變數：只要改這裡一個色碼，4 個分頁瞬間同步換色！ */
:root {
  --bg-cream: #FAF8F5;       /* 柔和米杏白背景底色 */
  --brand-primary: #2D5A4C;  /* 沈穩靜謐鼠尾草綠主色 */
  --brand-accent: #D4A373;   /* 溫潤暖陶土橘點綴強調色 */
  --text-main: #2D312E;      /* 柔和深炭灰內文主要文字 */
  --card-bg: #FFFFFF;        /* 純白卡片與區塊底色 */
}

/* 桌機版預設三欄卡片網格 */
.card-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* 手機版 (< 768px) 自動轉為垂直單欄，防止畫面擠壓破版 */
@media (max-width: 768px) {
  .card-grid {
    grid-template-columns: 1fr;
  }
}
```

### 3. HTML5 語意化標籤檢核（杜絕全是 `<div>` 的不良代碼）
- **`<header>`**：是否包裹在各頁面頂部的導覽列或橫幅區塊？
- **`<main>`**：是否將各頁面的核心主體內容完整包覆？
- **`<section>`**：每個獨立的內容單元（如諮商服務分類、主持心理師專欄）是否使用獨立的 `<section>`？
- **`<article>`**：專業團隊頁的每位心理師卡片或服務頁的每項諮商方案，是否使用 `<article>` 標籤？
- **`<footer>`**：全站頁尾是否使用語意標籤包覆衛福部安心專線 1925、立案字號與版權宣告？

> 💡 **老師的真心話**
> 還記得我們在第 4 週學外部樣式表時，老師說過「把化妝品收進同一個 `style.css` 化妝箱，改一個檔案全站 10 頁同時生效」嗎？今天你在 `:root` 裡看到的色票變數就是業界最標準的做法！
>
> 另外請特別檢查跨頁超連結：千萬不要寫成開頭帶斜線的 `/services.html`，一定要使用乾淨的相對路徑 `services.html`，未來發布到 GitHub Pages 才不會跳出 404 錯誤喔！

---

## Ⅳ. 實戰任務三：身為品管總監的必備素養 — 用 GitHub Desktop 閱讀 Visual Diff

當我們請網頁版 Gemini 修改既有網頁時，新手最怕「把 AI 給的新代碼貼回 VS Code 覆蓋存檔後，才發現它偷偷刪掉我原本寫好的資料或改壞結構！」。

在沒有代理人的情況下，**GitHub Desktop 就是你最強大的 Visual Diff（可視化代碼差異）檢查儀**：
1. 每次針對既有檔案做大改之前，先確認檔案在 GitHub Desktop 已提交過一次（有個乾淨的基準點）。
2. 將 Gemini 修改後的新代碼貼回 VS Code 並按下 `Ctrl + S` 存檔。
3. 立刻切換到 **GitHub Desktop 的「Changes」窗格**，點擊剛修改的檔案，右側就會清楚標出每一行的差異：
   - 🟢 **綠色標示（加號 `+`）**：你剛剛貼入的新增標籤、CSS 屬性或文字。
   - 🔴 **紅色標示（減號 `-`）**：被刪除或替換掉的舊代碼（如果發現出現一大片不該消失的紅色程式碼，十之八九是 Gemini 偷懶寫了「`...其餘省略...`」，這時就能立刻按右鍵 **`Discard changes...`** 還原救回！）。

> 💡 **老師的真心話**
> 養成「貼回 VS Code 存檔 ➔ 切去 GitHub Desktop 看 Diff」的習慣，是使用網頁版 Gemini 寫程式最可靠的防呆安全網！每次修改後多花 5 秒鐘確認綠色加號與紅色減號，「確定沒有無意中刪掉原本的導覽列、頁尾或文案」，你的工程品管敏銳度就會大幅超前！

---

## Ⅴ. 實戰任務四：免框架動態賦能 —「原生 JavaScript 微互動點餐單」

當我們在任務一生成好 4 個靜態頁面後，很多同學會好奇：「**老師，什麼是『微互動 (Micro-interactions)』？這是不是很難的高深技術？不使用 Vue 或 React 框架，我們的網站也能做出像商業官網一樣流暢細膩的互動效果嗎？**」
**答案是：完全可以，而且一點也不難！**

你可以把「微互動」想像成 **「你按電梯按鈕時燈會亮起來、手機切靜音時會輕輕震動一下」** —— 它就是 **「當訪客做了一個小動作，網頁給他一個貼心的即時回應」**。沒有微互動的網頁就像一張冰冷的紙本傳單；只要運用我們在第 4～5 週學過的 **CSS 過渡**（`transition` / `:hover`）、**DOM 元素選取**（`querySelector`）與 **事件監聽**（`addEventListener`），在 `style.css` 與 `script.js` 加入幾十行乾淨的原生代碼，就能讓靜態網站瞬間「活起來」！

![原生 JavaScript 微互動點餐單](img/diagram_13_js_menu.png)

### 1. 原生網頁微互動點餐單（除必備漢堡選單外，請挑選 2～3 項）

以下整理 **最常見、最適合多頁商業網站的微互動點餐清單**，大家可以像看菜單一樣，根據你的網站主題挑選 2～3 個最畫龍點睛的效果：

| 微互動類型 | 訪客看到的效果（白話舉例） | 最適合的網站情境 | 對應第 4～5 週核心觀念 |
| :--- | :--- | :--- | :--- |
| **★ 手機版漢堡選單與回到頂部**<br>*(全站必備保底)* | 手機瀏覽時頂部選單收合為 `☰` 按鈕點擊開合；頁面往下滑動較長時，右下角浮現 `↑ Top` 按鈕平滑捲回頂端。 | **所有多頁式 RWD 網站（必備基本款！）** | `getElementById` ＋ `click` 事件 ＋ `classList.toggle` |
| **選配 1：按鈕點擊動畫與複製反饋** | 按下按鈕瞬間像真實按鍵般輕微縮放回彈、出現水波紋，或點擊後文字立刻變成「✓ 已複製連結／電話」。 | **全站通用**（行動呼籲 CTA 按鈕、複製地址／電話／Email 按鈕） | `:active` 狀態變化 ＋ `click` 事件修改 `textContent` |
| **選配 2：滑鼠懸停視覺變化 (Hover)** | 滑鼠移到作品卡片、商品或導覽列上時，卡片緩緩上浮並加深陰影、照片微幅放大，或底線平滑滑出。 | **作品集、團隊介紹、產品展示、全站導覽列與卡片** | CSS `:hover` 偽類別 ＋ `transition` ＋ `transform` |
| **選配 3：表單驗證與提交成功提示** | 按下「送出」後先檢查姓名／Email 是否漏填；成功時攔截預設跳轉，在頁面優雅跳出「✓ 預約成功！我們將於 24 小時內聯繫您」提示框。 | **聯絡我們、線上初談預約、活動報名、電子報訂閱** | 表單 `submit` 事件 ＋ `event.preventDefault()` ＋ 修改 `innerHTML` |
| **選配 4：加入購物車動態反饋** | 點擊商品卡片「加入購物車」後，按鈕變成「✓ 已加入」、右上角購物車圖示輕晃並讓數量徽章（Badge）`+1`，底部浮現提示列。 | **電商購物、日系服飾、手沖咖啡豆、甜點禮盒、文創周邊** | 計數變數累加 ＋ 更新徽章 DOM 文字 ＋ 動態提示類別 |
| **選配 5：分類標籤即時篩選切換** | 點擊上方「全部 / 成人個別 / 伴侶婚姻 / 青少年親職」或商品分類按鈕時，下方卡片免換頁即時只留下該類別項目。 | **服務項目、團隊專長分類、商品目錄、攝影作品集** | `querySelectorAll` ＋ 讀取 `data-category` ＋ 控制 `style.display` |
| **選配 6：常見問題 FAQ 手風琴摺疊** | 點擊問題標題時平滑展開詳細解答，再點一次就收起來，避免文字太長讓訪客看到眼花。 | **服務說明、購買須知、心理諮商常見問答、社團 Q&A** | 迴圈綁定點擊事件 ＋ 切換容器 `.open` 展開類別 |
| **選配 7：圖片燈箱放大預覽 (Lightbox)** | 點擊作品縮圖或空間照片時，螢幕中央放大顯示高清大圖並將背景變暗，看清細節後點旁邊即可關閉。 | **攝影工作室、空間環境寫真、設計作品集、商品細節照** | 讀取圖片 `src` 屬性 ＋ 切換燈箱遮罩層顯示狀態 |
| **選配 8：日夜間氛圍主題切換** | 點擊導覽列右上角的太陽／月亮按鈕，一鍵切換淺色與深色主題配色，並跨頁記住訪客偏好。 | **全站右上角導覽列**（科技、音樂、攝影、夜間咖啡館） | 切換 `body.dark-mode` 類別 ＋ 瀏覽器 `localStorage` |

### 2. 點餐實戰：帶上現有代碼，指揮 Gemini 產出原生微互動

你不需要貪心一次全做！請根據你的網站主題，**挑選 2～3 個最合適的微互動**，用具體的白話告訴 Gemini「**在哪一頁 ＋ 訪客做什麼動作 ➔ 畫面產生什麼回應**」：
- ❌ **太模糊的點餐寫法**：「幫我的網站加一些酷炫的互動效果。」（AI 不知道你要改哪一頁、點什麼按鈕會有什麼反應）
- ✅ **具體清晰的點餐示範（以服飾／選物電商網站為例）**：
  > 「請為網站加入 3 項原生微互動：(1) 商品卡片滑鼠懸停時輕微上浮並微幅放大商品縮圖；(2) 點擊『加入購物車』按鈕時，按鈕出現輕微按壓動畫並變為『✓ 已加入』，右上角購物車數量徽章即時 `+1`；(3) 聯絡頁面表單送出後，驗證必填欄位並於表單下方顯示綠色成功提示訊息。」

**實作步驟**：
1. 在 Gemini 對話中，先確認它手邊有你最新的 **`style.css`、`script.js`**，以及需要加上互動元素的 HTML 檔案（例如 `services.html` 與 `contact.html`，若剛才同一個對話已快到上限，可開新對話並上傳這幾個檔案）。
2. 輸入以下提示詞（延續「牧心心理治療所」案例，挑選 **卡片懸停效果 ＋ 服務分類篩選與 FAQ 手風琴 ＋ 初談預約表單驗證回饋** 為例）：

```text
請使用「純原生 CSS3 與原生 JavaScript (Vanilla JS)」，根據我目前專案
中的 style.css、script.js、services.html 與 contact.html，為網站新增
以下動態微互動（嚴禁引入任何外部 JS 框架）：
1. 【卡片與按鈕滑鼠懸停回饋】：在 style.css 為全站心理師卡片、諮商
   服務卡片與預約 CTA 按鈕加上平滑 transition 過渡效果，滑鼠移上卡片
   時輕微上浮 4px 並加深柔和陰影。
2. 【諮商服務分類篩選與 FAQ 手風琴摺疊】：在 services.html 諮商項目
   上方加入「全部服務」、「成人個別」、「伴侶婚姻」、「青少年與親職」
   四顆篩選按鈕（搭配 data-filter 屬性），點擊時免換頁即時篩選顯示
   對應類別的諮商卡片並切換 .active 高亮；同時讓下方常見問題 FAQ 點擊
   問題標題即可平滑展開／收合解答。
3. 【初談預約表單驗證與溫馨回饋】：在 contact.html 的初談預約表單送出
   時，請用原生 JS 檢查必填欄位（姓名、聯絡電話、諮商需求類別與隱私
   條款勾選），攔截表單預設跳轉，並在表單下方平滑顯示一段溫暖的
   「✓ 已收到您的初談預約申請！我們的專責人員將於 24 小時內以電話與
   您聯繫，請安心等候。」成功提示框。
4. 【重要跨頁防呆】：由於 4 個頁面共用同一份 script.js，在選取特定
   頁面元素（如篩選按鈕、FAQ 標題或預約表單）時，請務必先加上
   if (元素存在) 的防呆檢查，確保在其他頁面不會產生 Console 報錯！

請分別輸出：
- (A) 需新增或更新的完整 script.js
- (B) 需追加在 style.css 尾端的新增樣式片段
- (C) services.html 與 contact.html 需要配合修改或加上 data-* 屬性
  的區塊說明與完整程式碼（不可省略既有內容）。
```

3. 依指示將更新貼回 **VS Code** 存檔後，切到 **GitHub Desktop** 檢查 Diff，並在瀏覽器打開 4 個頁面按 `F12` 切換到 **Console** 分頁，親手點點看所有互動，確認沒有任何紅色錯誤訊息！

### 3. 打開 `script.js` 讀懂你的動態大腦（跨頁共用防呆檢查）
點開 `script.js` 觀察 Gemini 寫出的代碼，確認它有寫出非常清晰的防呆結構：

```javascript
// 範例：服務項目分類篩選邏輯
// 先確認頁面上有篩選按鈕才執行，避免在其他分頁報錯
const filterButtons = document.querySelectorAll(".filter-btn");
const serviceCards = document.querySelectorAll(".service-card");

if (filterButtons.length > 0) {
  filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const category = btn.dataset.filter; // 讀取 data-filter 值
      serviceCards.forEach((card) => {
        const match =
          category === "all" || card.dataset.category === category;
        card.style.display = match ? "block" : "none";
      });
    });
  });
}
```

> 💡 **老師的真心話**
> 請大家特別把上面那句 `if (filterButtons.length > 0)` 畫上三顆星！還記得我們第 5 週學 JavaScript 時提過的新手陷阱嗎？當 4 個 HTML 頁面共用同一支 `script.js` 時，`index.html` 首頁裡面並沒有服務頁（`services.html`）的篩選按鈕或聯絡頁（`contact.html`）的初談預約表單。
>
> 如果沒有先用 `if` 確認元素存在就強行綁定事件，程式就會因為抓到 `null`（空值）而報錯停擺，連帶讓手機版漢堡選單也跟著失靈！學會要求 Gemini 加上「跨頁共用防呆檢查」，你就已經具備中階前端工程師的品管思維了！

---

## Ⅵ. 實戰任務五：告別假圖！用 Gemini 網頁版為 4 大分頁打造專屬真實素材

現在你的 4 個頁面結構與微互動都已經到位，但裡面的圖片還是灰色的 placeholder。
免費的 **Google Gemini 網頁版** 本身就內建了強大的 AI 圖片生成能力！我們可以直接在對話框請 Gemini 為 4 個分頁量身繪製高品質商業照片，下載存進 `img/` 資料夾並替換 HTML 路徑！

![Gemini 網頁版圖片生成、下載與 HTML 路徑關聯流程](img/diagram_13_gemini_image_flow.png)

### 1. Gemini 生圖指令黃金三要素與存檔必備檢查
向 Gemini 網頁版提出繪圖需求時，請包含：
1. **畫面主體與細節**：中心物件、背景光影、材質與空間陳設。
2. **氛圍與調性**（Vibe）：溫暖療癒感、自然柔光、溫潤木質、柔和淺景深散景。
3. **長寬比例**（Aspect Ratio）：全寬橫幅用 `16:9`；團隊肖像或服務卡片用 `4:3` 或 `1:1`。

**🚨 存檔與寫入 HTML 時最關鍵的一步（千萬別踩雷！）**：
- 在 Gemini 圖片右上角點擊 **「下載」** 後，電腦通常會存成一長串英文亂碼檔名（例如 `Gemini_Generated_Image_xxxx.png`），預設副檔名多半是 **`.png`**（有時為 `.jpg`）。
- 請把下載好的圖片搬移到專案資料夾內的 **`img/`** 資料夾，**統一改名為乾淨好讀的英文小寫檔名**（例如 `hero_clinic.png`）。
- 在 VS Code 開啟對應的 `.html` 檔案，將 `<img src="...">` 改成 **`img/你的實際檔名`**，**務必檢查副檔名（`.png` 或 `.jpg`）與實際檔案 100% 一致**！

### 2. 四大分頁專屬素材生成提示詞範本 (可直接複製貼給 Gemini)

#### 素材一：首頁全寬 療癒諮商室主視覺（存入 `img/hero_clinic.png`）

```text
請幫我生成一張高解析度的真實空間攝影照片（比例 16:9）：
一間充滿自然採光、溫暖靜謐的現代心理諮商室空間，柔和的午後陽光
穿過米白色亞麻窗簾灑在淺色木質地板上，畫面中有兩張舒適的米杏色
布藝單人沙發、溫潤木質茶几上的陶瓷茶杯與鼠尾草綠室內植栽，展現
安全、接納與心靈平靜的氛圍。
視覺風格：溫暖療癒風 (Calm & Healing)、自然柔光、米杏與鼠尾草
綠色調、室內設計雜誌寫真質感、畫面中不要有任何文字。
```
*下載後存入 `img/` 並重新命名，接著在 VS Code 開啟 **`index.html`**，將主視覺區塊的圖片路徑改為 `<img src="img/hero_clinic.png" alt="...">`（若檔案為 `.jpg` 則改為 `.jpg`）。*

#### 素材二：專業團隊頁 主持心理師形象照（存入 `img/team_director.png`）

```text
請幫我生成一張高解析度的專業人像寫真照片（比例 4:3）：
一位氣質溫和、面帶真誠微笑的台灣資深心理師，身穿米杏色與鼠尾草
綠質感休閒西裝外套，坐在明亮溫馨、後方有木質書櫃與綠色植栽的
諮商室中，神情專注且充滿同理心與專業信賴感。
視覺風格：溫暖專業、柔和自然窗光、淺景深人像寫真風格、自然真實
膚質、畫面中不要有任何文字。
```
*下載後存入 `img/` 並重新命名，接著在 VS Code 開啟 **`team.html`**，更新主持心理師專欄的圖片路徑。*

#### 素材三：服務項目頁 心靈傾聽與陪伴意象圖（存入 `img/service_counseling.png`）

```text
請幫我生成一張高解析度的極簡風格靜物攝影照片（比例 1:1）：
溫暖療癒風格的諮商室桌面靜物特寫，溫潤木桌上放著一本攤開的質感
手札筆記本、冒著微溫熱氣的洋甘菊花草茶陶瓷杯，以及一小盆翠綠的
尤加利葉植栽，窗邊透進柔和晨光，象徵心靈梳理、傾聽陪伴與自我
成長。
視覺風格：極簡溫潤、柔和留白、靜謐安心感、畫面中不要有任何文字。
```
*下載後存入 `img/` 並重新命名，接著在 VS Code 開啟 **`services.html`**，更新「成人個別諮商」卡片的圖片路徑。*

#### 素材四：聯絡與預約頁 治療所溫馨接待候診空間（存入 `img/clinic_reception.png`）

```text
請幫我生成一張高解析度的室內空間攝影照片（比例 16:9）：
座落在都會文教區綠蔭靜巷中的「牧心心理治療所」溫馨接待與隱私
候診區，米杏色牆面搭配溫潤木質格柵、柔和暖黃壁燈與獨立舒適的
等候座位，展現高度安全感與個人隱私保護感。
視覺風格：靜謐文教空間、溫暖柔和燈光、安心舒適、建築空間攝影
質感、畫面中不要有任何文字。
```
*下載後存入 `img/` 並重新命名，接著在 VS Code 開啟 **`contact.html`**，更新環境與交通資訊區塊的圖片路徑。*

> 💡 **老師的真心話**
> 生成圖片並下載進 `img/` 後，一定要做兩件事：第一，**千萬不要保留瀏覽器下載的長串亂碼檔名或中文檔名**，一律改成乾淨的英文小寫（如 `hero_clinic.png`）；第二，修改完 `<img src="...">` 後立刻到瀏覽器按下 `F5` 重新整理，親眼確認 4 個頁面**沒有任何一張圖片變成破圖圖示**！

---

## Ⅶ. 實戰任務六：在 GitHub Desktop 提交第二階段里程碑（並同步推送雲端）

完成 4 個分頁代碼建立、原生 JS 微互動與真實素材關聯後，我們要進行本週的 Git Commit 與 Push！

### 操作步驟：
1. 切換到 **GitHub Desktop**。
2. 檢視左側 **"Changes"** 列表：應該會看到 4 個 `.html` 檔案、`style.css`、`script.js` 以及 `img/` 裡的所有生成圖片！
3. 在左下角 **Summary** 輸入：
   `完成 4 大分頁原生架構、JS 微互動與專屬 AI 素材生成`
4. 在 Description 輸入：「建立 4 大 HTML 分頁、共用 style.css 與 script.js 微互動，並完成專屬商業配圖」。
5. 點擊 **`Commit to main`**，接著務必點擊右上角 **`Push origin`** 推送到 GitHub 雲端！

> 💡 **老師的真心話**
> 包含圖片與代碼的專案，檔案數量通常會突然增加。在 GitHub Desktop 點擊 Commit to main 之前，養成快速掃描檔案清單的習慣：確認所有新生成的圖片都在 `img/` 資料夾內，確認沒有多餘的框架套件資料夾（如 `node_modules`），寫下清晰的 Commit 摘要並 **Push 上雲端**，這不僅是最標準的業界版本控管規範，也能確保電腦教室重開機還原後心血不會白費！

---

## Ⅷ. 本週自我檢核清單 (Self-Check Checklist)

下課前，請在瀏覽器中打開 `index.html`，親手操作驗證：

- [ ] 我的專案目錄中完整具備 4 個 `.html` 分頁、外部共用 `style.css` 與 `script.js`（無任何 `package.json` 等前端框架雜訊）。
- [ ] 在瀏覽器中點擊導覽列的按鈕，可以順暢在 4 個頁面之間互相切換跳轉，**沒有任何 404 找不到檔案的錯誤**。
- [ ] 每個頁面的導覽列上，**目前所在的分頁按鈕都有清楚的 `.active` 高亮標記**（讓訪客知道自己在哪一頁）。
- [ ] 除了手機版漢堡選單外，全站至少已實作並測試通過 **2～3 項原生微互動**（如卡片懸停效果、按鈕點擊或加入購物車反饋、表單提交成功提示、分類標籤篩選、FAQ 摺疊、圖片燈箱或日夜切換等），且按 `F12` 檢查 Console 無紅色報錯。
- [ ] 全站至少具備 2～4 張由 Gemini 生成並存入 `img/` 的專屬真實圖片，副檔名（`.png` / `.jpg`）核對正確，**沒有留下未替換的灰色 placeholder 假圖或破圖**。
- [ ] 已經在 **GitHub Desktop** 完成本週進度的 **`Commit to main`** 與 **`Push origin`**。

> 💡 **老師的真心話**
> 下課前務必在瀏覽器中親手把 4 個分頁互相點擊跳轉一遍，並親手按按看你點的篩選按鈕或 FAQ 手風琴！很多人是首頁做得漂漂亮亮，點到服務項目頁卻跳出 404 錯誤或圖片破圖。只要 4 個分頁能順暢互通、微互動靈敏運作且每頁都有真實圖片，這週的實作就拿下了高分！

---

## Ⅸ. 踩坑急救包 (Troubleshooting)

- **Q1：點擊導覽列的「服務項目」，瀏覽器卻跳出找不到檔案？**
  👉 **解答**：這是最常見的跨頁連結錯誤！請檢查 VS Code 裡該按鈕的 `href`。如果寫成 `href="/services.html"`（開頭帶有斜線），在本地或未來的 GitHub Pages 上會找不到根目錄。請統一修改為相對路徑 `href="services.html"`！
- **Q2：從 Gemini 下載了圖片放進 `img/`，但網頁上只顯示破圖圖示？**
  👉 **解答**：請檢查這三件事：
    1. 圖片是否確實存放在專案目錄下的 `img/` 資料夾中（而不是還在 Windows 的「下載」資料夾裡）？
    2. HTML 裡的檔名拼字、大小寫是否完全一致？
    3. **最常見原因：副檔名寫錯！** Gemini 下載的圖片通常是 `.png`，若你的 HTML 寫成 `<img src="img/hero_clinic.jpg">`，就會破圖；請將 HTML 的副檔名改為與實際圖片檔案完全一致！
- **Q3：Gemini 輸出程式碼時偷懶寫了 `<!-- 導覽列與頁尾同 index.html，此處省略 -->`，或把 4 個頁面的頁尾寫得不一樣怎麼辦？**
  👉 **解答**：請複製你 `index.html` 中完整的 `<header>...</header>` 與 `<footer>...</footer>` 區塊，在 VS Code 打開另外三個 `.html` 檔案直接統一貼上（記得幫每一頁的導覽列把 `.active` 移到正確的頁面名稱上），一分鐘就能保證全站 4 頁 100% 一致！
- **Q4：為什麼手機漢堡選單在首頁可以點開，換到某一頁卻沒反應？**
  👉 **解答**：請確認兩件事：第一，4 個 `.html` 檔案底部 `</body>` 前是否都有引入 `<script src="script.js"></script>`？第二，請按 `F12` 打開瀏覽器 Console 看看有沒有紅字報錯！如果出現 `Cannot read properties of null`，代表 `script.js` 少了跨頁存在性防呆檢查，請把 `script.js` 貼給 Gemini 說：「請為所有特定頁面元素加上 `if (元素存在)` 的防呆檢查，避免在其他頁面報錯！」
- **Q5：同一個 Gemini 對話聊太久，感覺它開始忘記前面定義好的顏色與 CSS Class 怎麼辦？**
  👉 **解答**：這代表對話上下文太長了！不用慌張，直接點擊左上角**開啟一個全新的 Gemini 對話**，點擊 `+` 把專案資料夾裡的 **`PRD.md`、`style.css` 與 `index.html`** 重新上傳給它（這就是為什麼我們一直強調檔案要保存在自己資料夾！），AI 就能立刻滿血恢復記憶繼續幫你修改。

---

> 💡 **老師的真心話**
> 看到原本空無一物的專案，現在透過你親手指揮 Gemini、把關 Diff 與整合真實素材，長出了一個有模有樣、包含 4 個頁面、靈動微互動與精美圖片的完整原生網站，是不是超有成就感？但請記住，現在的網站大約只有 75 分！下週我們將進入最後階段 —— **Phase 3：完善品管與正式部署**。我們將排查手機端破版、精修字體字距、徹底消除假字，並正式部署到 GitHub Pages 發布給全世界！
