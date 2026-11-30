---
puppeteer:
  displayHeaderFooter: true
  scale: 1.15
  headerTemplate: '<div style="font-size: 11px; margin: 0 auto;">第十三週：實作專案四 — AI 協作：Phase 2 生成 — 代理人動工生成多頁網站與真實素材</div>'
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
    overflow-wrap: break-word !important;
    box-sizing: border-box !important;
  }

  html body table,
  html body th,
  html body td {
    font-size: 15pt !important;
    line-height: 1.5 !important;
    white-space: normal !important;
    word-break: normal !important;
    overflow-wrap: break-word !important;
  }

  html body tr {
    page-break-inside: avoid;
    break-inside: avoid;
  }

  /* 行內代碼與程式碼區塊分離設定（pre > code 置後以維持更高權重，防止 MPE 覆寫造成 PDF 截斷） */
  html body code {
    font-size: 13pt !important;
    font-family: Consolas, "Courier New", monospace !important;
    white-space: normal !important;
    word-wrap: break-word !important;
    overflow-wrap: break-word !important;
    word-break: break-word !important;
  }

  html body pre,
  html body pre[class*="language-"],
  html body .highlight pre,
  html body pre > code,
  html body code[class*="language-"] {
    font-size: 13pt !important;
    font-family: Consolas, "Courier New", monospace !important;
    white-space: pre-wrap !important;
    word-wrap: break-word !important;
    overflow-wrap: break-word !important;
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

  /* Mermaid 流程圖節點字體放大 */
  .mermaid text {
    font-size: 14px !important;
  }

  @media print {
    html body pre,
    html body pre[class*="language-"],
    html body .highlight pre,
    html body pre > code,
    html body code[class*="language-"] {
      white-space: pre-wrap !important;
      overflow-wrap: break-word !important;
      word-break: break-word !important;
      overflow: visible !important;
      page-break-inside: auto !important;
      break-inside: auto !important;
    }

    html body code {
      white-space: normal !important;
      overflow-wrap: break-word !important;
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
      word-break: normal !important;
    }

    /* h2 已強制換頁，隱藏緊鄰 h2 前的分隔線，避免產生只有一條線的空白頁 */
    html body hr:has(+ h2) {
      display: none !important;
    }
  }
</style>

---

# 第十三週：實作專案四 — AI 協作：Phase 2 生成 — 代理人動工生成多頁網站與真實素材 (Phase 2: Multi-Page Agentic Generation & Assets)

**課程名稱**：網頁設計 (Webpage Design)
**授課教師**：林頌堅 副教授 (Prof. Sung-Chien Lin)
**授課單位**：世新大學 資訊傳播學系
**聯絡方式**：scl@mail.shu.edu.tw
**核心工具**：Google Antigravity 2.0 Desktop、GitHub Desktop、VS Code、Google Chrome / Edge

---

## 本週學習目標 (Weekly Mission)

歡迎來到最令人興奮的實作週 —— **Phase 2：生成**（Generation）！

上週大家已經完成並審查了包含「技術選型護欄」的 `PRD.md` 與 `implementation_plan.md`。這週，你將體驗身為「AI 產品總監」最爽快的時刻： **批准實作計畫，看著 AI 代理人在幾秒鐘內為你自動建好 4 個純淨的 HTML5 分頁、外部共用 `style.css` 樣式表與原生 `script.js` 微互動，並利用 AI 繪圖工具生成高解析度真實商業素材！**

完成本週學習後，你將能夠：
1. **一鍵批准動工**：在 Artifacts 視窗審查計畫書並點擊「Proceed」，指揮 AI 代理人批次生成零框架負擔的多頁原生網站架構。
2. **多頁面原生代碼解讀與品管**：印證第 3～5 週所學，檢查 4 個 HTML 頁面（`index.html`、`team.html`、`services.html`、`contact.html`）的語意標籤、跨頁相對連結與外部 `style.css` 的 `:root` 色票變數。
3. **熟練閱讀 Visual Diff**：在 AI 新增或修改檔案時，快速識讀代碼變更（加號與減號），掌握版本主導權。
4. **點選「原生 JS 微互動點餐單」賦能**：不必引入複雜的前端框架，用幾十行純 DOM JavaScript 為網站注入漢堡選單、分類篩選或手風琴摺疊等靈動體驗。
5. **召喚 `generate_image` 繪製真實素材**：為 4 個分頁量身打造專屬高畫質圖片，徹底擺脫灰色假圖佔位符 (`via.placeholder.com`)，並在 GitHub Desktop 完成里程碑提交。

---

## Ⅰ. 生成核心觀念：從施工藍圖到實體多頁原生網站 (From Blueprint to Native Multi-Page Code)

過去在網頁版 ChatGPT 或 Gemini 寫多頁網站時，你必須經歷「地獄般的複製貼上手動工」：
- 請 AI 寫首頁 ➔ 手動開 VS Code 存成 `index.html`。
- 請 AI 寫專業團隊與服務項目頁 ➔ 再開新檔分別存成 `team.html` 與 `services.html`。
- 發現兩邊的導覽列樣式不一樣，又手動改了半天，結果不小心改壞了閉合標籤 `</div>`。

![Phase 2 生成核心工作流：從藍圖到多頁原生代碼](img/diagram_13_generation_flow.png)

在 **Antigravity 2.0 Desktop** 中，搭配我們上週設定的「原生三劍客護欄」，這一切將變得既自動化又完全透明可控：
- **全域目錄感知與職責分離**：AI 清楚知道專案資料夾裡的所有檔案，它會同時建立 4 個 `.html` 分頁，並統一引用同一份外部 `style.css` 與 `script.js`，完美實踐第 4 週學過的「結構、視覺與互動分離」。
- **零編譯、即開即看**：因為我們嚴格禁止了 Vue、React 等需打包的前端框架，產出的每一個 `.html` 檔案都能直接在瀏覽器打開，每一行標籤與 CSS 屬性都是你熟悉的課內語法！
- **素材直接入庫**：呼叫 `generate_image` 繪製好的圖片直接存入 `img/` 資料夾，並自動寫入各頁面的 `<img src="...">` 屬性中！

> 💡 **老師的真心話**
> 看到 AI 代理人一口氣為你建立好 4 個 HTML 檔案、`style.css` 與 `script.js`，是不是覺得非常神奇？但請注意：動工前一定要先確認你的 `PRD.md` 和 `implementation_plan.md` 已經存檔且沒有混入 `package.json` 等框架檔案。企劃藍圖越純粹，生成的原生網站就越乾淨好維護！

---

## Ⅱ. 實戰任務一：批准計畫動工 — 建立 4 大分頁與原生樣式架構 (Scaffolding Multi-Page Site)

### 操作步驟：

#### 步驟 1：檢閱 `implementation_plan.md` 並點擊「Proceed」
在 Antigravity 2.0 右側的 **Artifacts 窗格** 中，打開上週生成的 `implementation_plan.md`。確認目錄結構僅包含純 HTML、CSS 與 JS 後：
- **方式 A**：直接點擊計畫書下方的 **「Proceed」** 綠色按鈕。
- **方式 B**：在聊天框輸入以下動工指令：

```text
我已仔細核對 @implementation_plan.md。
計畫完全批准！請嚴格依照計畫書與 @PRD.md 的技術護欄正式動工（嚴禁使用 Vue、React、Tailwind 等任何前端框架）：
1. 一次性建立 4 個語意化 HTML5 頁面：index.html, team.html, services.html, contact.html
2. 建立全站共用的外部樣式表 style.css：於 :root 定義品牌色票變數、引入 Google Fonts，並運用 Flexbox、CSS Grid 與 @media 媒體查詢實作手機優先響應式排版 (RWD)
3. 建立全站共用的外部腳本 script.js：先以原生 JavaScript 實作手機版頂部導覽列的漢堡選單開合功能
4. 確保 4 個頁面的頂部導覽列結構一致，相對連結 (href="team.html", href="services.html" 等) 正確無誤，且當前所在頁籤具備 .active 高亮樣式
5. 圖片部分先暫時使用統一的 placeholder，我們隨後會生成真實圖片替換！

```

#### 步驟 2：觀察 Antigravity 的自主建檔
此時 AI 會依序呼叫檔案工具，在你的本機專案目錄中自動長出乾淨俐落的原生網頁架構（延續上週「牧心心理治療所」案例）：

```text
muhsin-clinic/
├── PRD.md                  (上週完成的施工藍圖與技術護欄)
├── implementation_plan.md  (上週完成的實作架構計畫工件)
├── index.html              (1. 品牌首頁：全寬療癒 Banner、核心理念、精選服務、預約 4 步驟)
├── team.html               (2. 專業團隊：主持心理師專欄、心理師群專長卡片、倫理與隱私承諾)
├── services.html           (3. 服務項目：四大諮商分類卡片、收費標準說明、常見問題 FAQ)
├── contact.html            (4. 聯絡預約：交通與隱私環境指引、Google 地圖、初談預約表單、1925 求助聲明)
├── style.css               (全站共用外部樣式表：:root 色票變數、字型與 RWD 排版)
├── script.js               (全站共用原生 JS 腳本：漢堡選單與動態微互動)
└── img/                    (專屬圖片素材庫)

```

#### 步驟 3：切換到 GitHub Desktop 驗證
打開 GitHub Desktop，左側 **"Changes"** 列表會瞬間冒出這幾個檔案，全部閃耀著綠色 `+` 號，且完全沒有多餘的框架雜訊檔案，代表乾淨的專案骨架已實體落地在你的硬碟中！

> 💡 **老師的真心話**
> 批准動工後，千萬不要只在 Antigravity 裡看對話！一定要切換到 GitHub Desktop 觀察 Changes 列表。看到 4 個 `.html`、`style.css` 與 `script.js` 全亮起綠色加號，親眼確認這套與我們前半學期課本一模一樣的標準結構落地在硬碟中，這才是身為工程師該有的嚴謹態度。

---

## Ⅲ. 實戰任務二：多頁原生代碼導讀 — 印證前半學期所學！ (Native Code Anatomy)

因為我們在 PRD 中設定了精準的技術護欄，現在請用 VS Code 或在 Antigravity 中點開 `index.html`、`services.html` 與 `style.css` —— 你會驚喜地發現，裡面的每一行代碼都與第 3～5 週課堂所學完全呼應！

![原生網頁三劍客代碼導讀：印證第 3～5 週課堂所學](img/diagram_13_code_anatomy.png)

### 1. 乾淨易讀的跨頁相對路徑導覽列 (`<nav>`)
檢查 4 個 HTML 檔案頂部的 `<nav>`，所有連結皆使用語意清晰的類別名稱與相對路徑：

```html
<!-- 共用導覽列結構範例 (services.html) -->
<header class="site-header">
  <nav class="navbar container">
    <a href="index.html" class="brand-logo">牧心心理治療所</a>
    <button class="menu-toggle" id="menuToggle" aria-label="開啟選單">☰</button>
    <ul class="nav-links" id="navLinks">
      <li><a href="index.html" class="nav-link">首頁</a></li>
      <li><a href="team.html" class="nav-link">專業團隊</a></li>
      <li><a href="services.html" class="nav-link active">服務項目</a></li> <!-- 當前頁面高亮 -->
      <li><a href="contact.html" class="nav-link">聯絡與預約</a></li>
    </ul>
  </nav>
</header>

```

### 2. 外部樣式表 `style.css` 的 `:root` 色票變數與 RWD 斷點
打開 `style.css` 最上方，觀察 AI 如何運用 **CSS Custom Properties（CSS 自訂變數）** 集中管理你在 `PRD.md` 定義的溫暖療癒色票，並搭配 `@media` 實作手機版單欄切換：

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

## Ⅳ. 實戰任務三：身為品管總監的必備素養 — 閱讀 Visual Diff

每當你指示 Antigravity 修改網頁時，聊天介面中會跳出 **Visual Diff（可視化代碼差異）**：
- 🟢 **綠色標示（加號 `+`）**：AI 新增的標籤、CSS 屬性或文字。
- 🔴 **紅色標示（減號 `-`）**：AI 刪除或替換掉的舊代碼。

> 💡 **老師的真心話**
> 養成看 Diff 的習慣，是你在這門課能帶走的最寶貴能力！正因為我們堅持使用你學過的原生 HTML、CSS 與 JS，你在看紅色減號與綠色加號時才能一眼看穿 AI 改了什麼。每次修改後多花 5 秒鐘確認「AI 沒有偷偷刪掉我寫好的文案或結構」，你的工程敏銳度就會大幅超前！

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
### 2. 點餐實戰：拒絕模糊形容詞，指揮 AI 將微互動寫入 `script.js` 與 `style.css`

你不需要貪心一次全做！請根據你的網站主題， **挑選 2～3 個最合適的微互動**，用具體的白話告訴 AI「**在哪一頁 ＋ 訪客做什麼動作 ➔ 畫面產生什麼回應**」：
- ❌ **太模糊的點餐寫法**：「幫我的網站加一些酷炫的互動效果。」（AI 不知道你要改哪一頁、點什麼按鈕會有什麼反應）
- ✅ **具體清晰的點餐示範（以服飾／選物電商網站為例）**：
  > 「請為網站加入 3 項原生微互動：(1) 商品卡片滑鼠懸停時輕微上浮並微幅放大商品縮圖；(2) 點擊『加入購物車』按鈕時，按鈕出現輕微按壓動畫並變為『✓ 已加入』，右上角購物車數量徽章即時 `+1`；(3) 聯絡頁面表單送出後，驗證必填欄位並於表單下方顯示綠色成功提示訊息。」

請複製並依你的網站主題調整以下提示詞，輸入 Antigravity 對話框（延續「牧心心理治療所」案例，挑選 **卡片懸停效果 ＋ 服務分類篩選與 FAQ 手風琴 ＋ 初談預約表單驗證回饋** 為例）：

```text
請幫我使用「純原生 CSS3 與原生 JavaScript (Vanilla JS)」，在共用樣式表 style.css、共用腳本 script.js 與對應 HTML 中新增以下動態微互動（嚴禁引入任何外部 JS 框架）：
1. 【卡片與按鈕滑鼠懸停回饋】：在 style.css 為全站心理師卡片、諮商服務卡片與預約 CTA 按鈕加上平滑 transition 過渡效果，滑鼠移上卡片時輕微上浮 4px 並加深柔和陰影。
2. 【諮商服務分類篩選與 FAQ 手風琴摺疊】：在 services.html 諮商項目上方加入「全部服務」、「成人個別」、「伴侶婚姻」、「青少年與親職」四顆篩選按鈕（搭配 data-filter 屬性），點擊時免換頁即時篩選顯示對應類別的諮商卡片並切換 .active 高亮；同時讓下方常見問題 FAQ 點擊問題標題即可平滑展開／收合解答。
3. 【初談預約表單驗證與溫馨回饋】：在 contact.html 的初談預約表單送出時，請用原生 JS 檢查必填欄位（姓名、聯絡電話、諮商需求類別與隱私條款勾選），攔截表單預設跳轉，並在表單下方平滑顯示一段溫暖的「✓ 已收到您的初談預約申請！我們的專責人員將於 24 小時內以電話與您聯繫，請安心等候。」成功提示框。
4. 重要跨頁防護：由於 4 個頁面共用同一份 script.js，在選取特定頁面元素（如篩選按鈕、FAQ 標題或預約表單）時，請務必先加上 if (元素存在) 的防呆檢查，確保在其他頁面不會產生 Console 報錯！

```

### 3. 打開 `script.js` 讀懂你的動態大腦（跨頁共用防呆檢查）
生成完成後，點開 `script.js` 觀察 AI 寫出的代碼，你會看到非常清晰的防呆結構：

```javascript
// 範例：服務項目分類篩選邏輯（先確認頁面上有篩選按鈕才執行，避免在其他分頁報錯）
const filterButtons = document.querySelectorAll(".filter-btn");
const serviceCards = document.querySelectorAll(".service-card");

if (filterButtons.length > 0) {
  filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const category = btn.dataset.filter; // 讀取按鈕上的 data-filter 值
      serviceCards.forEach((card) => {
        const match = category === "all" || card.dataset.category === category;
        card.style.display = match ? "block" : "none";
      });
    });
  });
}

```

> 💡 **老師的真心話**
> 請大家特別把上面那句 `if (filterButtons.length > 0)` 畫上三顆星！還記得我們第 5 週學 JavaScript 時提過的新手陷阱嗎？當 4 個 HTML 頁面共用同一支 `script.js` 時，`index.html` 首頁裡面並沒有服務頁（`services.html`）的篩選按鈕或聯絡頁（`contact.html`）的初談預約表單。
>
> 如果沒有先用 `if` 確認元素存在就強行綁定事件，程式就會因為抓到 `null`（空值）而報錯停擺，連帶讓手機版漢堡選單也跟著失靈！學會要求 AI 加上「跨頁共用防呆檢查」，你就已經具備中階前端工程師的品管思維了！

---

## Ⅵ. 實戰任務五：告別假圖！用 `generate_image` 為 4 大分頁打造專屬真實素材

現在你的 4 個頁面結構與微互動都已經到位，但裡面的圖片還是灰色的 placeholder。
接下來我們要直接召喚 Antigravity 內建的 **`generate_image` 工具**，為 4 個分頁量身繪製高品質商業照片！

![generate_image 圖片素材生成與自動關聯流程](img/diagram_13_image_gen_flow.png)

### 1. `generate_image` 指令黃金三要素
向 Antigravity 提出繪圖需求時，請包含：
1. **畫面主體與細節**：中心物件、背景光影、材質與空間陳設。
2. **氛圍與調性**（Vibe）：溫暖療癒感、自然柔光、溫潤木質、柔和淺景深散景。
3. **長寬比與檔名路徑**：全寬橫幅用 `16:9`；團隊肖像或服務卡片用 `4:3` 或 `1:1`，並指定存入 `img/` 資料夾。

### 2. 四大分頁專屬素材生成提示詞範本 (可直接複製使用)

#### 素材一：首頁全寬 療癒諮商室主視覺 (`img/hero_clinic.jpg`)

```text
請使用 generate_image 工具，為 index.html 的主視覺 Hero 區塊生成一張高解析度照片：
- 畫面描述：一間充滿自然採光、溫暖靜謐的現代心理諮商室空間，柔和的午後陽光穿過米白色亞麻窗簾灑在淺色木質地板上，畫面中有兩張舒適的米杏色布藝單人沙發、溫潤木質茶几上的陶瓷茶杯與鼠尾草綠室內植栽，展現安全、接納與心靈平靜的氛圍。
- 視覺氛圍：溫暖療癒風 (Calm & Healing)、自然柔光、米杏與鼠尾草綠色調、雜誌空間攝影質感。
- 圖片比例：16:9
- 儲存路徑：img/hero_clinic.jpg
生成完畢後，請同步將 index.html 的主視覺圖片路徑更新為 img/hero_clinic.jpg！

```

#### 素材二：專業團隊頁 主持心理師形象照 (`img/team_director.jpg`)

```text
請使用 generate_image 工具，為 team.html 的主持心理師專欄區塊生成一張專業寫真照：
- 畫面描述：一位氣質溫和、面帶真誠微笑的台灣資深心理師，身穿米杏色與鼠尾草綠質感休閒西裝外套，坐在明亮溫馨、後方有木質書櫃與綠色植栽的諮商室中，神情專注且充滿同理心與專業信賴感。
- 視覺氛圍：溫暖專業、柔和自然窗光、淺景深人像寫真風格。
- 圖片比例：4:3
- 儲存路徑：img/team_director.jpg
生成完畢後，請同步將 team.html 的主持心理師專欄圖片路徑更新為 img/team_director.jpg！

```

#### 素材三：服務項目頁 心靈傾聽與陪伴意象圖 (`img/service_counseling.jpg`)

```text
請使用 generate_image 工具，為 services.html 的諮商服務卡片生成一張代表圖：
- 畫面描述：溫暖療癒風格的諮商室桌面靜物特寫，溫潤木桌上放著一本攤開的質感手札筆記本、冒著微溫熱氣的洋甘菊花草茶陶瓷杯，以及一小盆翠綠的尤加利葉植栽，窗邊透進柔和晨光，象徵心靈梳理、傾聽陪伴與自我成長。
- 視覺氛圍：極簡溫潤、柔和留白、靜謐安心感。
- 圖片比例：1:1
- 儲存路徑：img/service_counseling.jpg
生成完畢後，請同步更新 services.html 第一項「成人個別諮商」卡片的圖片為 img/service_counseling.jpg！

```

#### 素材四：聯絡與預約頁 治療所溫馨接待候診空間 (`img/clinic_reception.jpg`)

```text
請使用 generate_image 工具，為 contact.html 的交通與環境資訊區塊生成一張空間照片：
- 畫面描述：座落在都會文教區綠蔭靜巷中的「牧心心理治療所」溫馨接待與隱私候診區，米杏色牆面搭配溫潤木質格柵、柔和暖黃壁燈與獨立舒適的等候座位，展現高度安全感與個人隱私保護感。
- 視覺氛圍：靜謐文教空間、溫暖柔和燈光、安心舒適。
- 圖片比例：16:9
- 儲存路徑：img/clinic_reception.jpg
生成完畢後，請同步將 contact.html 的環境與交通資訊區塊配圖更新為 img/clinic_reception.jpg！

```

> 💡 **老師的真心話**
> 生成圖片時，長寬比與儲存路徑非常關鍵！橫幅 Banner 請務必指定 `16:9`，團隊肖像或服務卡片特寫請指定 `4:3` 或 `1:1`。生成後，務必叫 AI 將各 HTML 裡的 `<img src="...">` 替換為實際存檔路徑（如 `img/hero_clinic.jpg`），並到瀏覽器親手刷新，確認沒有任何一張圖片破圖！

---

## Ⅶ. 實戰任務六：在 GitHub Desktop 提交第二階段里程碑

完成 4 個分頁代碼建立、原生 JS 微互動與真實素材關聯後，我們要進行本週的 Git Commit！

### 操作步驟：
1. 切換到 **GitHub Desktop**。
2. 檢視左側 **"Changes"** 列表：應該會看到 4 個 `.html` 檔案、`style.css`、`script.js` 以及 `img/` 裡的所有生成圖片！
3. 在左下角 **Summary** 輸入：
   `完成 4 大分頁原生架構、JS 微互動與專屬 AI 素材生成`
4. 在 Description 輸入：「建立 4 大 HTML 分頁、共用 style.css 與 script.js 微互動，並完成專屬商業配圖」。
5. 點擊 **`Commit to main`**！

> 💡 **老師的真心話**
> 包含圖片與代碼的專案，檔案數量通常會突然增加。在 GitHub Desktop 點擊 Commit to main 之前，養成快速掃描檔案清單的習慣：確認所有新生成的圖片都在 `img/` 資料夾內，確認沒有多餘的框架套件資料夾（如 `node_modules`），然後寫下清晰的 Commit 摘要，這就是最標準的業界版本控管規範！

---

## Ⅷ. 本週自我檢核清單 (Self-Check Checklist)

下課前，請在瀏覽器中打開 `index.html`，親手操作驗證：

- [ ] 我的專案目錄中完整具備 4 個 `.html` 分頁、外部共用 `style.css` 與 `script.js`（無任何 `package.json` 等前端框架雜訊）。
- [ ] 在瀏覽器中點擊導覽列的按鈕，可以順暢在 4 個頁面之間互相切換跳轉， **沒有任何 404 找不到檔案的錯誤**。
- [ ] 每個頁面的導覽列上， **目前所在的分頁按鈕都有清楚的 `.active` 高亮標記**（讓訪客知道自己在哪一頁）。
- [ ] 除了手機版漢堡選單外，全站至少已實作並測試通過 **2～3 項原生微互動**（如卡片懸停效果、按鈕點擊或加入購物車反饋、表單提交成功提示、分類標籤篩選、FAQ 摺疊、圖片燈箱或日夜切換等）。
- [ ] 全站至少具備 2～4 張由 `generate_image` 生成的專屬真實圖片， **沒有留下未替換的灰色 placeholder 假圖**。
- [ ] 已經在 GitHub Desktop 完成本週的進度 Commit。

> 💡 **老師的真心話**
> 下課前務必在瀏覽器中親手把 4 個分頁互相點擊跳轉一遍，並親手按按看你點的篩選按鈕或 FAQ 手風琴！很多人是首頁做得漂漂亮亮，點到服務項目頁卻跳出 404 錯誤。只要 4 個分頁能順暢互通、微互動靈敏運作且每頁都有真實圖片，這週的實作就拿下了高分！

---

## Ⅸ. 踩坑急救包 (Troubleshooting)

- **Q1：點擊導覽列的「服務項目」，瀏覽器卻跳出找不到檔案？**
  👉 **解答**：這是最常見的跨頁連結錯誤！請檢查該按鈕的 `href`。如果寫成 `href="/services.html"`（開頭帶有斜線），在本地或未來的 GitHub Pages 上會找不到根目錄。請讓 AI 統一修改為相對路徑 `href="services.html"`！
- **Q2：圖片生成了，但網頁上只顯示破圖圖示？**
  👉 **解答**：請確認兩件事：
    1. 圖片是否確實存放在專案目錄下的 `img/` 資料夾中？
    2. HTML 裡的寫法是否為 `<img src="img/hero_clinic.jpg">`（注意大小寫與副檔名 `.jpg` / `.png` 是否完全一致）。
- **Q3：我發現 4 個頁面的頁尾 Footer 長得不一樣，怎麼一次修改？**
  👉 **解答**：這正是 Antigravity 的超能力！直接對它下達批次指令：
  「請檢查 index.html, team.html, services.html, contact.html 4 個檔案的 `<footer>` 區塊，統一替換為包含『牧心心理治療所 © 2026』、衛福部安心專線 1925 與診所立案字號的共用頁尾！」AI 會一次精準修改 4 個檔案。
- **Q4：為什麼手機漢堡選單在首頁可以點開，換到某一頁卻沒反應？**
  👉 **解答**：請確認兩件事：第一，4 個 `.html` 檔案底部 `</body>` 前是否都有引入 `<script src="script.js"></script>`？第二，請對 AI 說：「請檢查 `script.js` 是否有因為找不到某頁特定元素（`null`）而中途報錯，請為所有特定頁面元素加上 `if` 存在性檢查！」

---

> 💡 **老師的真心話**
> 看到原本空無一物的專案，現在長出了一個有模有樣、包含 4 個頁面、靈動微互動與精美圖片的完整原生網站，是不是超有成就感？但請記住，現在的網站大約只有 75 分！下週我們將進入最後階段 —— **Phase 3：完善品管與正式部署**。我們將排查手機端破版、精修字體字距、徹底消除假字，並正式部署到 GitHub Pages 發布給全世界！
