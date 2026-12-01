---
puppeteer:
  displayHeaderFooter: true
  scale: 1.15
  headerTemplate: '<div style="font-size: 11px; margin: 0 auto;">第十二週：實作專案四 — AI 協作：Phase 1 企劃（Gemini 網頁版）— 規劃多頁網站藍圖與撰寫 PRD</div>'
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

  /* 程式碼區塊與行內代碼（覆寫 MPE 預設 pre 不跨頁與 overflow: auto，防止 PDF 截斷） */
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

# 第十二週：實作專案四 — AI 協作：Phase 1 企劃（Gemini 網頁版）— 規劃多頁網站藍圖與撰寫 PRD (Phase 1: Multi-Page Planning & PRD)

**課程名稱**：網頁設計 (Webpage Design)
**授課教師**：林頌堅 副教授 (Prof. Sung-Chien Lin)
**授課單位**：世新大學 資訊傳播學系
**聯絡方式**：scl@mail.shu.edu.tw
**核心工具**：Google Gemini 網頁版 (`gemini.google.com`)、GitHub Desktop、VS Code、Google Chrome / Edge

---

## 本週學習目標 (Weekly Mission)

歡迎進入 Vibe Coding 的核心首部曲 —— **Phase 1：企劃 (Planning)**！

本週我們不須依賴本機端的 AI 代理人軟體，而是直接使用**免費的 Google Gemini 網頁版（`https://gemini.google.com`）搭配 VS Code 與 GitHub Desktop**，一樣能實踐專業的 AI 協作工程流！

你的核心任務很明確：**透過與 Gemini 的深度對話，為多頁式網站打造一份清晰、嚴密、AI 看得懂的施工藍圖（`PRD.md`）與架構規劃書（`implementation_plan.md`），存進 VS Code 專案資料夾中，並透過 GitHub Desktop 推送到 GitHub 雲端妥善保存！**

完成本週學習後，你將能夠：
1. **掌握 PRD 的五大核心要素與技術護欄**：以專業產品經理視角，定義多頁網站的目標、受眾、氛圍調性、分頁架構，並劃定「僅限原生 HTML / CSS / JavaScript、禁用前端框架」的技術紅線。
2. **運用「蘇格拉底式訪談 Prompt」進行需求釐清**：透過精心設計的提示詞，讓網頁版 Gemini 扮演嚴格的產品顧問，一問一答挖掘網站受眾痛點、視覺色票與分頁細節盲點。
3. **整合多模態草圖輸入**：將手繪多頁 Wireframe 草圖拍照上傳（或 `Ctrl + V` 直接貼上）至 Gemini 對話框，讓 AI 快速解析佈局。
4. **落實「先規劃、不動工」並於 VS Code 存檔**：要求 Gemini 在僅規劃模式下產出 `implementation_plan.md`，精確拆解 4 個 HTML 分頁、外部共用 `style.css` 與 `script.js` 架構及圖片清單，並複製存檔至專案根目錄。
5. **完成兩階段 GitHub Desktop 版本控管與雲端推送**：分別在完成 `PRD.md` 與 `implementation_plan.md` 後於 GitHub Desktop 執行 Commit 與 Push，確保下週實作時隨時可跨電腦拉取完整藍圖。

---

## Ⅰ. 企劃核心觀念：為什麼做多頁網站必須先有 PRD？ (Single Source of Truth)

很多初學者一打開 Gemini 聊天室，就迫不及待輸入：「幫我做一個心理治療所網站，要有好幾個頁面！」
結果 AI 產出來的成果往往是一場災難：
- 首頁用沉穩綠色，點進「專業團隊」卻變成粉紫色少女風。
- 導覽列的按鈕在 `index.html` 寫的是「服務項目」，到了 `team.html` 卻變成「諮商方案」，甚至連結還寫錯成不存在的檔案，點擊直接出現 404 找不到檔案！
- 內容充斥著「這裡放文字介紹」、「心理師一」、「心理師二」等敷衍的假字。

![企劃思維模式轉變：從隨便提問到藍圖建構](img/diagram_12_mindset.png)

### 1. 什麼是 PRD？為什麼網頁版 Gemini 更需要它？
**PRD (Product Requirement Document，產品需求文件)** 是整個專案的施工藍圖，也是你與 AI 之間的 **「唯一真相來源 (Single Source of Truth)」**。

特別是在**使用網頁版 Gemini** 時，AI 沒辦法直接讀取你電腦硬碟裡的整個資料夾，而且不同天、不同分頁的對話記憶也不會自動互通。當你把配色代碼（HEX）、字體、4 個分頁的檔名（`index.html`、`team.html`、`services.html`、`contact.html`）與各頁區塊清清楚楚存成專案目錄下的 `PRD.md`，下週只要把這份檔案上傳或貼給 Gemini，就能瞬間讓它對齊所有規格，確保**跨頁風格一致、相對連結零失誤**！

### 2. 多頁式網站的核心架構標準（4 個核心頁面）
在本次實作專案中，我們要求規劃一個完整的 **4 頁式網站**（以「牧心心理治療所」為例）：
1. **首頁 (`index.html`)**：品牌門面！全寬溫暖主視覺 (Hero Banner)、核心理念與使命、精選服務/專業特色摘要、引導訪客展開諮商的行動按鈕 (Call to Action)。
2. **專業團隊 (`team.html`)**：品牌靈魂！主持心理師理念、團隊心理師資歷專長卡片、諮商倫理與隱私保護承諾。
3. **服務項目 (`services.html`)**：核心內容！分類諮商卡片（成人個別諮商、伴侶諮商、青少年情緒探索）、諮商流程與費用說明、常見問題 (FAQ)。
4. **聯絡方式 (`contact.html`)**：轉換最後一步！治療所交通指引、嵌入式 Google 互動地圖、線上初談預約表單、緊急危機求助專線說明。

> 💡 **老師的真心話**
> 很多同學一開始會覺得「為什麼不直接叫 Gemini 寫代碼就好，還要花時間寫 PRD？」請記住：AI 就像一個剛進公司的初階實習生，能力很強但沒有常識。
>
> 如果你不給他一份清清楚楚的 PRD 當作「唯一真相來源 (Single Source of Truth)」，他就會在首頁用溫暖綠、團隊頁用科技風、服務頁胡亂捏造。特別是網頁版 Gemini 沒有本機檔案感知能力，企劃文件做得越嚴謹，下週請它分段產出程式碼時就越精準！

---

## Ⅱ. 多頁網站 PRD 的五大核心要素 (5 Core Components)

一份合格的多頁網站 PRD 必須具備以下五大要素：

| 核心要素 | 說明與指引 | 實戰範例 (牧心心理治療所) |
| :--- | :--- | :--- |
| **1. 網站目標 (Goal)** | 這個網站要解決什麼問題？期待訪客採取什麼行動？ | 為都會文教區的「牧心心理治療所」建立溫暖且具高度專業信賴感的多頁形象官網，傳遞「傾聽心靈、陪伴成長」理念，讓訪客清楚了解心理師專長與諮商項目，安心線上預約初談。 |
| **2. 目標受眾 (Audience)** | 網站做給誰看？使用情境是什麼？ | 主要受眾為面對職場壓力、人際困擾或情緒低潮的成年上班族與青年；次要受眾為尋求伴侶協談、親職教養與青少年情緒支持的家庭成員。 |
| **3. 視覺風格 (Vibe & Style)** | 色彩計畫 (HEX 代碼)、字體設定、情緒氛圍關鍵字。 | 溫暖療癒風 (Calm & Healing)。柔和米杏白背景 (`#FAF8F5`)、沈穩鼠尾草綠主色 (`#2D5A4C`)、溫潤暖陶土橘點綴色 (`#D4A373`)；標題思源宋體、內文思源黑體。 |
| **4. 網站地圖 (Site Map)** | 明確列出 4 個分頁的檔名、區塊分工與跨頁導航規範。 | `index.html` (首頁/理念與服務摘要)、`team.html` (專業心理師群專長卡片)、`services.html` (三大諮商項目與費用FAQ)、`contact.html` (交通地圖與初談預約表單)。 |
| **5. 技術規格與護欄 (Tech Spec & Guardrails)** | 語意標籤、外部 CSS/JS 架構、RWD 要求，以及 **禁用前端框架的負向約束**。 | 採用 HTML5 語意標籤 ＋ 外部共用 `style.css`（`:root` 色票變數、Flexbox/Grid RWD）＋ 外部共用 `script.js`（原生 JavaScript 架構）；**嚴禁引入 Vue、React、Vite 等前端框架**。 |

### 關鍵企劃心法：設定「技術紅線 (Negative Constraints)」與「原生三劍客架構」

在撰寫第 5 項「技術規格」時，除了告訴 Gemini「要做什麼」，專業產品總監更懂得明確寫下 **Negative Constraints（負向約束／技術紅線）** —— 清楚規定 AI **「絕對不准用什麼」**：
- **為什麼必須明文禁止 Vue / React 等前端框架？**
  當你在企劃中提到「預約表單」或「多頁式網站架構」時，若未加限制，Gemini 很容易自動給出 React、Vue 或 Tailwind CDN 等複雜寫法，產出 `.jsx` / `.vue` 檔案或需要 Node.js 編譯的架構。這不僅無法直接雙擊 HTML 在瀏覽器預覽，更會讓你無法運用前半學期學過的知識進行審查。
- **回歸第 3～5 週課堂所學的黃金架構**：
  在 PRD 中限定使用 **「4 個獨立 `.html` ＋ 單一外部共用 `style.css` ＋ 單一外部共用 `script.js`」**，不僅能完美兌現我們第 4 週學過的「結構與視覺分離（改一個 CSS 變數，全站 4 頁同步換色）」，也能為下週的網站生成與原生 JavaScript 互動功能預留最乾淨的架構，讓你對每一行代碼都擁有 100% 的掌控力！

> 💡 **老師的真心話**
> 在 PRD 的五大要素中，同學最常犯兩個錯誤：第一是在「視覺風格」偷懶，只寫「簡約大方」、「很溫暖」，卻沒給出明確的 HEX 色票（如鼠尾草綠 `#2D5A4C`、米杏白 `#FAF8F5`）與字體名稱（如 `Noto Serif TC`）。
>
> 第二則是在「技術規格」忘記寫下「禁止使用 Vue / React 框架」，結果後面生成出一堆看不懂的檔案！你給的規格邊界越具體，Gemini 產出的網站就越乾淨、越接近你心目中的理想質感！

---

## 企劃開工前哨站：專案工作區與會話情境決策 (Pre-flight Setup)

在我們打開 Gemini 進行深度訪談前，請同學先停下腳步確認你的工作環境。
很多同學常問：「**老師，我這週要開一個全新的專案資料夾與新對話嗎？還是可以直接沿用上週的資料夾與舊對話繼續聊就好？**」

在這裡，老師要以非常堅決但充滿叮嚀的語氣直接告訴大家：
**請所有同學一律「建立全新專案倉庫、開啟全新 VS Code 資料夾、並在 Gemini 發起新對話」重新開局；絕對不要偷懶沿用上週的練習專案與舊對話！**

### 唯一正確做法：為正式多頁主題建立新倉庫、新資料夾與新對話

- **適用對象**：**所有準備展開本週正式多頁網站企劃的同學**。第 11 週的倉庫是用來練習工具與破冰測試的「草稿本」，從本週開始，我們要正式打造自己的多頁形象官網（例如「牧心心理治療所 `muhsin-clinic`」或「吉他社官網 `guitar-club`」），必須有一個乾乾淨淨的新家。
- **具體步驟**：
  1. 打開 **GitHub Desktop**，建立一個以正式主題英文名稱命名的 **全新公開倉庫**（例如 `muhsin-clinic`），並點擊 **Publish repository**（務必確認 **不勾選** `Keep this code private`）。
  2. 打開 **VS Code**，點擊 `File > Open Folder...`，選取這個剛建立好的全新專案資料夾。
  3. 打開瀏覽器進入 **Google Gemini（`https://gemini.google.com`）**，登入個人 Google 帳號並點擊左上角 **「發起新對話 (New chat)」**，準備在純淨無雜訊的對話框中展開訪談。
- **為什麼必須這樣做**：
  - **擁有專業的專屬網址**：新倉庫名稱就是未來作品集的正式線上網址（`https://帳號.github.io/muhsin-clinic/`）。
  - **資料夾純淨無干擾**：沒有上週的測試檔 `hello.html` 與練習代碼，Git 版本紀錄從零開始，架構一目了然。
  - **對話記憶純白專注**：在 Gemini 開啟全新的對話視窗，能避免舊對話的單頁範例干擾 AI 判斷，讓它從第一句話就 100% 聚焦在你的多頁網站規格。

### 絕對禁止的錯誤做法：直接沿用上週專案資料夾與舊對話繼續聊下去

- **常見錯誤情境**：不另外建立新倉庫，直接把檔案存進上週做過 `hello.html` 的舊資料夾，或在同一個聊過其他練習題目的 Gemini 視窗底下接著問。
- **為什麼老師絕對禁止這種做法**：
  1. **沿用「上週專案資料夾」的問題**：舊檔 `hello.html` 與破冰練習的 Git Commit 紀錄會混在正式網站倉庫裡，隨手取名的練習倉庫（如 `test-demo`）也會直接變成未來不專業的公開網址。
  2. **沿用「上週舊對話」的問題 — 雜訊汙染 (Attention Dilution)**：舊對話裡塞滿了幾百行測試代碼與除錯紀錄，Gemini 的對話上下文（Context Window）被這些雜訊塞滿後，會順著前文慣性帶入舊版寫法或舊配色，導致新的 `PRD.md` 寫得四不像！

> 💡 **老師的真心話**
> 「工欲善其事，必先利其器。」展開正式多頁網站企劃時，**「全新 GitHub 倉庫 ＋ 全新 VS Code 資料夾 ＋ 全新 Gemini 對話視窗」**三者缺一不可，必須是一張乾淨無瑕的白紙！

---

## Ⅲ. 實戰任務一：用「蘇格拉底式訪談 Prompt」讓 Gemini 深度提問 (Interactive Interview)

即使沒有本機 Agent 內建的特殊指令，我們一樣可以透過精心設計的提示詞，讓網頁版 Gemini 化身為經驗豐富的資深產品顧問，對你展開連續提問，把模糊的想法磨成鑽石般的具體規格！

![Gemini 網頁版「蘇格拉底式需求訪談」循序流程](img/diagram_12_gemini_interview.png)

### 操作步驟：

#### 步驟 1：在 Gemini 對話框輸入「蘇格拉底式需求訪談」專用提示詞
複製以下提示詞範本，將主題替換成你想做的網站（例如：獨立樂團、日系服飾、貓咪中途之家、個人攝影工作室）：

```text
請啟動「蘇格拉底式產品需求訪談模式」，先不要寫任何 HTML 或程式碼！
我想要為「牧心心理治療所」建立一個包含 4 個頁面的形象官網：
1. 首頁 (index.html)
2. 專業團隊 (team.html)
3. 服務項目 (services.html)
4. 聯絡方式 (contact.html)

我目前只有初步想法，請扮演專業嚴格的網站產品經理，依序針對 PRD
的五大核心維度向我進行深度訪談：
1. 網站目標 (Project Goal)
2. 目標受眾 (Target Audience)
3. 視覺風格與色彩調性 (Vibe & Style，請建議 3 個核心 HEX 色票)
4. 網站地圖與各頁核心區塊 (Site Map & Sections)
5. 技術規格與架構護欄 (Technical Requirements & Guardrails)：
   - 本專案嚴格限定僅使用標準 HTML5 語意標籤、外部共用 style.css
     （含 :root 色票變數與 Flexbox/Grid RWD）與外部共用
     script.js（原生 JavaScript）。
   - 請確認各分頁的導覽列相對路徑規範、RWD 響應式手機版單欄斷點，
     並明文禁止使用 Vue、React、Vite、Tailwind 等任何前端框架。

【訪談嚴格把關機制（強制詳細回答，禁止空泛帶過）】：
- 請一次提問 2~3 個問題，等我回答後再繼續。
- 如果我的回答過於空泛、只有籠統名詞，或說「隨便／你看著辦」
  （例如只回答「大學生」、風格只寫「簡約好看」、內容只寫
  「放介紹」），嚴禁直接通過或自行腦補省略！
- 你必須禮貌指出不夠具體的地方並強制追問細節（可附上 2~3 個
  具體情境選項協助我聚焦），直到回答包含具體的人物輪廓、使用痛點、
  數字、色票或明確功能行為為止。
- 唯有五大維度都達到明確、可施工的規格深度時，才可宣布訪談結束並
  等待我指示產出 PRD.md！
```

#### 步驟 2：面對 Gemini 提問的回答技巧（拒絕說「隨便」與「一句話敷衍」！）
當 Gemini 向你發問時，因為我們已經在提示詞中開啟了「強制追問機制」，若你只寫一個寬泛的標籤，AI 會立刻把你擋下來追問！請盡可能給予 **具體的人物情境、名詞、數字與版面區塊細節**：
- ❌ **會被 Gemini 退回追問的空泛回答**：「目標受眾是『大學生』；顏色你看著辦，頁面內容隨便放一點介紹就好。」
- ✅ **一次過關的優質回答**：「主要目標受眾為『18～24 歲在外租屋的大學生與準畢業生，正面對課業、實習焦慮或同儕關係壓力，平時習慣用手機搜尋、在意交通便利性與收費是否透明，希望先線上了解流程再預約』；色彩我希望走溫暖療癒風，米杏底色 `#FAF8F5` 搭配沈穩鼠尾草綠 `#2D5A4C` 與暖陶土橘 `#D4A373`；服務項目請分成『成人個別諮商』、『伴侶與婚姻諮商』與『青少年情緒探索』三大類，清楚說明單次時間（50 分鐘）與預約流程，並務必在頁尾加上衛福部安心專線 1925 與心理師執業隱私保護聲明。」

#### 步驟 3：請 Gemini 輸出 Markdown 程式碼區塊，複製存成 `PRD.md`
當問答告一段落、規格都確認清楚後，在 Gemini 對話框輸入以下指令。**特別關鍵技巧：要求它「放在單一 `markdown` 程式碼區塊中輸出」**，這樣你只要按右上角的「複製程式碼」就能完整帶走所有 `#` 標題與 `-` 清單格式，不會在貼進 VS Code 時跑版！

````text
太棒了！請依據我們剛才所有確認的細節，整理成一份標準的多頁網站
PRD 規格書（先不要寫任何 HTML/CSS 代碼）。

為了方便我複製並存成專案中的 PRD.md，請將完整內容放在「單一個
markdown 程式碼區塊（三個反引號包起來）」內一次完整輸出，並嚴格包含
以下五大核心章節：
1. 專案目標 (Project Goal)
2. 目標受眾 (Target Audience)
3. 視覺風格與調性 (Vibe & Style)：包含色彩計畫 HEX 代碼、字體搭配與
   氛圍關鍵字
4. 網站地圖與多頁規格 (Site Map & Pages)：清楚定義 index.html,
   team.html, services.html, contact.html 四個分頁的區塊階層與
   跨頁導航 active 規範
5. 技術規格與架構護欄 (Technical Requirements & Guardrails)：
   - 多頁相對路徑、HTML5 語意標籤
   - 外部共用 style.css（:root 色票變數與 Flexbox/Grid RWD）
   - 外部共用 script.js（原生 JavaScript，負責手機版導覽列選單開合
     並預留互動腳本架構）
   - 明文寫入「嚴禁使用 Vue、React、Next.js、Vite、Tailwind 或任何
     需 npm 編譯的前端框架」之負向約束
````

接著請動手存檔：
1. 點擊 Gemini 回覆中程式碼區塊右上角的 **「複製程式碼」** 圖示。
2. 切換到 **VS Code**，在左側檔案總管點擊「新增檔案」，命名為 **`PRD.md`**。
3. 按下 `Ctrl + V` 貼上內容，並按下 **`Ctrl + S`** 存檔！（小技巧：在 VS Code 按 `Ctrl + Shift + V` 可以開啟 Markdown 預覽，檢查排版是否漂亮！）

#### 步驟 4：在 GitHub Desktop 將 `PRD.md` 提交並推送至 GitHub
確認本機專案根目錄已經出現 `PRD.md` 且內容完整後，立刻切換到 **GitHub Desktop**，把第一份企劃里程碑送上雲端備份：
1. 在左側 **"Changes"** 列表確認已勾選 `PRD.md`。
2. 在左下角 **Summary** 欄位輸入：`完成多頁網站 PRD.md 初版企劃規格`。
3. 點擊藍色按鈕 **`Commit to main`**。
4. 點擊右上角的 **`Push origin`** 完成雲端同步！

> 💡 **老師的真心話**
> 很多同學會問：「老師，如果我只在 Prompt 寫『依照五大要素』，Gemini 會自動知道是哪五大要素嗎？」
> **答案是：AI 絕對不會通靈！**
>
> 「PRD 五大要素」是我們這門課定義的教學標準。如果沒在 Prompt 裡清清楚楚把這五個章節名稱列給它，AI 就會自己「自由發揮」，甚至漏掉最重要的「4 頁網站地圖」或「禁用框架紅線」！記住：**想要什麼精確結構，就在指令中明確指名章節標題，並要求以 `markdown` 程式碼區塊輸出！**

---

## Ⅳ. 實戰任務二：多模態草圖上傳與參考網站解析 (Multimodal Analysis)

網頁版 Gemini 同樣支援強大的多模態視覺輸入！除了純文字對答，你也可以把圖片直接交給它分析：

### 1. 手繪 Wireframe 草圖拍照上傳至 Gemini
拿一張 A4 紙或筆記本，隨手畫出 4 個分頁的區塊方塊圖（標註各頁的 Navbar、Banner、心理師卡片、服務項目卡片、初談表單、Footer），用手機拍照傳到電腦後，**點擊 Gemini 輸入框的 `+`（上傳圖片）或直接複製圖片並 `Ctrl + V` 貼到對話框中**，搭配以下指令：

```text
這張照片是我手繪的多頁網站 Wireframe 草圖（附圖）。
請幫我分析圖中 4 個分頁（index, team, services, contact）的版面
配置結構，將各分頁的區塊階層整合進我們剛才定稿的 PRD.md 中，並同樣
放在單一個 markdown 程式碼區塊內輸出完整的最新版 PRD.md，方便我
複製更新本地檔案！
```

### 2. 參考優秀網站截圖或架構解析
如果你在網路上看到很欣賞的版面排版或導航設計，可以**截取該網頁的畫面圖片貼進 Gemini**（或附上參考網址），請它幫你分析結構：

```text
這張截圖（或網址）是我很欣賞的參考網站版面。
請分析它的多頁導覽列是如何分類的？專業團隊與服務介紹頁使用了哪些
版面區塊？請為我的「牧心心理治療所」提出類似且兼具溫暖專業感的
PRD 區塊規格建議，並整理成更新後的完整 PRD.md（以單一 markdown
程式碼區塊輸出）。
```

### 3. 複製更新回 VS Code 後，記得在 GitHub Desktop 再次 Commit 與 Push
把 Gemini 補充後的最新 `PRD.md` 複製貼回 VS Code 覆蓋存檔（`Ctrl + S`）後，切到 **GitHub Desktop**：
- 在 **Summary** 輸入：`依據草圖與架構解析補充更新 PRD.md`
- 點擊 **`Commit to main`** ➔ **`Push origin`**！

> 💡 **老師的真心話**
> 手繪草圖不需要畫得多漂亮，哪怕只是用原子筆在筆記本上隨手畫幾個框框、寫上 Navbar、Hero、Card、Footer，Gemini 都能瞬間讀懂你的排版邏輯。另外在電腦教室上課，電腦通常設有重開機還原機制，請務必養成「**只要檔案在 VS Code 有修改存檔，就立刻回 GitHub Desktop `Commit` ＋ `Push`**」的好習慣，這樣換座位或下週上課時才不會心血歸零！

---

## Ⅴ. 牧心心理治療所多頁網站標準 PRD 完整範本 (`PRD.md`)

這是一份達到 95 分標準的多頁網站 PRD。為方便對照檢查與閱讀，以下依五大章節拆分為三個部分呈現；請打開 VS Code 中的 `PRD.md`，逐節核對你的內容是否同樣具體詳盡：

### 範本 Part 1：專案目標、目標受眾與視覺風格（第 1～3 節）

```markdown
# 專案需求文件 (PRD)：
# 牧心心理治療所 (Mu-Hsin Psychotherapy Clinic) 多頁形象官網

## 1. 專案目標 (Project Goal)
為座落在都會文教區的「牧心心理治療所」建立一個兼具專業信賴感與
溫暖療癒美感的多頁形象官網。傳遞「在安全接納的空間裡，陪你梳理
心靈、重新找回生活力量」的核心理念，提供透明完整的心理師團隊資
歷、專長與諮商服務項目，引導有需求的訪客安心跨出第一步，線上預
約初談評估。

## 2. 目標受眾 (Target Audience)
- 主要受眾：面對職場高壓、人際關係衝突、焦慮憂鬱或自我探索困境
  的成年上班族與青年（20~45 歲）。
- 次要受眾：尋找伴侶諮商、婚姻修復、親職教養與青少年情緒支持的
  家庭成員與家長。

## 3. 視覺風格與調性 (Vibe & Style)
- 整體調性：溫暖療癒 (Calm & Healing)、安全信賴 (Trustworthy)、
  柔和留白、自然靜謐。
- 色彩計畫 (Color Palette)：
  - 背景底色 (Background)：柔和米杏白 `#FAF8F5`
  - 核心主色 (Primary)：沈穩靜謐鼠尾草綠 `#2D5A4C`（象徵生命力與平靜）
  - 點綴強調色 (Accent)：溫潤暖陶土橘 `#D4A373`（象徵包容與陪伴）
  - 內文主要文字 (Text)：柔和深炭灰 `#2D312E`（避免純黑的生硬感）
  - 卡片與區塊底色 (Card BG)：純白 `#FFFFFF` 搭極細暖灰邊框 `#EAE6DF`
- 字體搭配：標題使用優雅溫潤襯線體 (Noto Serif TC)，內文使用清晰
  好讀無襯線體 (Noto Sans TC)。
```

### 範本 Part 2：網站地圖與多頁規格（第 4 節）

```markdown
## 4. 網站地圖與多頁規格 (Site Map & Page Architecture)
全站共用規範：
- 統一頂部導覽列：包含品牌 Logo 與 4 個頁面的相對連結（首頁、專業
  團隊、服務項目、聯絡方式），當前頁面頁籤必須具備 active 高亮效果
  （下底線或品牌綠強調色）。
- 統一底部頁尾：緊急求助專線（衛福部安心專線 1925、生命線 1995）、
  診所立案字號、版權宣告、回到履歷網站連結。

各分頁具體規劃：
1. 首頁 (index.html)
   - 主視覺 Banner (Hero)：全寬柔和自然採光的諮商室氛圍照，置中標語
     「在紛擾的世界裡，給心靈一個安歇的角落」，附帶「探索專業團隊」
     與「預約初談」引導按鈕 (CTA)。
   - 品牌核心理念 (Core Values)：3 欄特點卡片（嚴格保密承諾、國家
     高考合格心理師、客製化深度同理）。
   - 精選服務推薦 (Featured Services)：展示 3 大核心諮商項目精華卡片
     （成人個別諮商、伴侶溝通協談、青少年情緒探索），附連結至
     services.html。
   - 預約流程快速指引 (How It Works)：4 步驟圖解流程（線上填表 ➔
     專人電話初談評估 ➔ 媒合合適心理師 ➔ 實體諮商開展）。

2. 專業團隊 (team.html)
   - 頂部副 Banner：主持心理師與團隊溫馨專業合照，副標題「國家高考
     合格心理師，以同理與專業陪伴你」。
   - 主持心理師專欄 (Director Spotlight)：所長個人深度介紹，包含
     個人肖像、心理所碩士與醫學中心資歷、專長領域與諮商哲學理念。
   - 諮商心理師群卡片 (Therapists Grid)：網格展示每位心理師卡片，
     包含清晰肖像照片、姓名、執業證號、專長標籤（情緒創傷、感情
     議題、職場人際、正念減壓）與預約按鈕。
   - 專業倫理與隱私承諾 (Ethical Standards)：強調恪守心理師法與諮商
     倫理規範，落實最高規格的個人隱私保護。

3. 服務項目 (services.html)
   - 諮商類別分類卡片：
     - 「成人個別諮商」：情緒調適、焦慮憂鬱、人生重大轉折、自我
       探索（50 分鐘/次）。
     - 「伴侶與婚姻諮商」：情感溝通、衝突化解、關係修復（80 分鐘/次）。
     - 「青少年與親職諮商」：學業壓力、同儕困擾、親子關係協調
       （50 分鐘/次）。
     - 「身心減壓與主題工作坊」：正念減壓、自我照護團體課程。
   - 諮商收費標準與說明：透明公開各項諮商費用區間，說明自費心理
     諮商之流程與效益。
   - 常見問題 FAQ 摺疊區塊 (Accordion)：初次諮商該準備什麼？諮商
     內容真的會保密嗎？諮商通常需要進行幾次？

4. 聯絡方式與初談預約 (contact.html)
   - 交通與環境資訊：治療所地址、鄰近捷運站步行指引、公車路線、
     接待與諮商時段、無障礙空間與隱私候診區說明。
   - 互動地圖 (Google Map)：嵌入世新大學周邊文教商圈的 Google 地圖
     iframe。
   - 初談線上預約表單 (Appointment Form)：姓名、聯絡電話、Email、
     方便接聽電話時段、諮商需求類別下拉選單、主要困擾簡述（選填）、
     隱私條款同意勾選框與送出按鈕。
   - 緊急危機求助聲明 (Crisis Notice)：醒目提示「若您當前處於急性
     危機或強烈自我傷害意念，請立即撥打 110 或 1925 尋求緊急援助」。
```

### 範本 Part 3：技術規格與架構護欄（第 5 節）

```markdown
## 5. 技術規格與架構護欄 (Technical Requirements & Guardrails)
- 多頁式純靜態架構 (Multi-Page Website)：共 4 個獨立 HTML 檔案，
  頁面間一律透過乾淨相對路徑連結（如 href="team.html",
  href="services.html"，禁止開頭加上斜線 /）。
- 語意化結構：全面採用 HTML5 語意標籤（`<header>`, `<nav>`,
  `<main>`, `<section>`, `<article>`, `<footer>`），杜絕濫用
  無意義的 `<div>`。
- 外部共用樣式表 (`style.css`)：落實結構與視覺分離，於 `:root`
  集中定義全站 HEX 色彩變數與 Google Fonts (`Noto Serif TC`,
  `Noto Sans TC`)；使用 Flexbox、CSS Grid 與 `@media
  (max-width: 768px)` 實作響應式排版 (RWD)，手機端自動轉為單欄。
- 外部共用互動腳本 (`script.js`)：採用原生 JavaScript (Vanilla JS
  DOM API) 架構，供全站 4 個頁面統一引入，負責手機版（`<768px`）
  頂部導覽列漢堡選單按鈕開合切換，並預留下一階段擴充互動之架構。

- 🚫 技術紅線（Negative Constraints）：嚴格禁止引入 Vue、React、
  Next.js、Angular、Vite、Tailwind CSS 或任何前端框架，亦禁止產生
  `package.json` 或需要 Node.js / `npm` 編譯打包之工具鏈，確保全站
  可於標準瀏覽器與 GitHub Pages 直接運行。
```

> 💡 **老師的真心話**
> 請把這份「牧心心理治療所」範本當作你的標竿。檢查一下你 VS Code 中的 `PRD.md`，除了清楚規範 4 個分頁的檔名與頁籤 active 狀態外，**第 5 節是否也明確寫下了「外部 `style.css` + 原生 `script.js`」以及「嚴禁 Vue / React 前端框架」的技術紅線？**
>
> 如果發現有漏掉的區塊或護欄，隨時請 Gemini 幫你補上，把藍圖打磨到 95 分再動工！

---

## Ⅵ. 實戰任務三：同儕互評與產出 `implementation_plan.md` 實作計畫書

PRD 完成後，先不要急著叫 Gemini 寫網頁代碼！我們需要透過同儕互評與「先規劃、不動工」的架構設計，確保這份藍圖無懈可擊。

### 1. 同儕互評 3 分鐘排雷
與鄰座同學交換閱讀彼此 VS Code 裡的 `PRD.md`，挑出以下 3 個最常見的陷阱：
- 陷阱一：形容詞太抽象（「很潮」、「很有科技感」➔ 請對方改為具體色票 HEX 與風格參考）。
- 陷阱二：分頁分工模糊（「首頁跟關於頁好像都在講同一件事？」➔ 首頁放精華摘要，內頁才放完整細節）。
- 陷阱三：缺少具體服務內容或流程（「服務項目只寫『諮商A』」➔ 必須列出具體諮商領域、單次時間長度與費用說明）。

### 2. 請 Gemini「僅規劃、不動工」產出 `implementation_plan.md`
在 Gemini 對話框中輸入以下提示詞，明確限制它只產出技術架構計畫書（若你重開了新對話，記得先將本機的 `PRD.md` 上傳或貼在提示詞最上方）：

````text
請詳細研讀剛才定稿的 PRD.md（如下／如附件）。
現在進入「架構規劃階段」，嚴格禁止直接輸出任何 HTML、CSS 或
JavaScript 程式碼！
請為我規劃一份專業的 implementation_plan.md 實作計畫書，並將完整
內容放在單一個 markdown 程式碼區塊（三個反引號包起來）內輸出，包含：
1. 專案多頁檔案目錄結構樹：僅限 index.html, team.html,
   services.html, contact.html, style.css, script.js, img/
   （確認絕無 package.json 或任何前端框架檔案）
2. 全站色彩計畫與 style.css 的 :root CSS 變數命名規範及 RWD 媒體查詢
   斷點規劃
3. 4 個分頁的區塊拆解（各頁 section 階層）、跨頁導航 (Navbar) 共用
   HTML 結構與 class 命名規範，以及外部共用 script.js 的基礎導覽列
   選單開合規劃
4. 網站所需生成的專屬圖片素材清單（包含每張圖的儲存檔名、畫面描述、
   長寬比）
5. 若有任何規格未定義清楚的細節，請在計畫書最後列出提問！
````

指令發出後，請仔細閱讀 Gemini 產出的規劃內容，確認它規劃的檔案樹、CSS class 名稱與圖片清單沒有跑偏、也沒有混入前端框架！

### 3. 將 `implementation_plan.md` 存進 VS Code 並透過 GitHub Desktop 推送雲端
確認規劃無誤後，**本週先停留在企劃階段，暫不要求 Gemini 生成 HTML 網頁檔案**：
1. 點擊 Gemini 程式碼區塊右上角的 **「複製程式碼」**。
2. 切換到 **VS Code**，在專案根目錄（與 `PRD.md` 同一層）新增檔案 **`implementation_plan.md`**，貼上並存檔（`Ctrl + S`）。
3. 切換到 **GitHub Desktop**，在 **Summary** 輸入：`新增 implementation_plan.md 實作架構計畫並完成 Phase 1 企劃`。
4. 點擊 **`Commit to main`**，接著點擊 **`Push origin`** 推送到 GitHub 雲端！

*(小提醒：使用網頁版 Gemini 搭配 VS Code 手動存檔的好處，就是檔案會直接落地在你的專案資料夾裡，不會發生存放在暫存區而忘記存回倉庫的問題！)*

> 💡 **老師的真心話**
> `implementation_plan.md` 是動工前的最後一道防線！特別是在下週使用網頁版 Gemini 分頁生成代碼時，有了這份計畫書事先定義好「共用 class 名稱（例如 `.site-header`、`.nav-links`、`.card-grid`）」與「圖片檔名清單」，下週產出的 4 個分頁才會完美對齊、不會首頁叫 `.navbar` 而團隊頁卻叫 `.top-menu`！

---

## Ⅶ. 實戰任務四：在 GitHub Desktop 與 GitHub.com 驗證完整雲端企劃文件

在完成兩階段的企劃與存檔推送後，請養成工程師最重要的雙重檢查習慣 —— **確認本機與 GitHub 雲端的兩份企劃文件皆已完整同步**！

### 操作步驟：
1. 切換到 **GitHub Desktop** 應用程式，確認頂部 **Current repository** 為本週新建的專案倉庫（例如 `muhsin-clinic`）。
2. **檢查本機同步狀態**：
   - 左側 **"Changes"** 窗格應該顯示 **`0 changed files`**（沒有遺漏未提交的修改），右上角應該顯示 **`Fetch origin`**（代表沒有尚未推送的 `Push origin`）。
   - 點擊左側的 **History** 分頁，你會清楚看見本週的里程碑提交紀錄（分別包含 `PRD.md` 與 `implementation_plan.md`）。
3. **（補救備案）若你發現 Changes 仍有檔案，或右上角出現 `Push origin`**：
   1. 在左側 **"Changes"** 窗格確認 `PRD.md` 與 `implementation_plan.md` 皆已勾選。
   2. 在左下角的 **Summary** 欄位輸入：`完成多頁網站 PRD.md 與 implementation_plan.md 企劃`。
   3. 點擊 **`Commit to main`** 藍色按鈕，接著務必點擊右上角的 **`Push origin`** 完成雲端推送！
4. **前往 GitHub.com 雲端倉庫進行最後驗收**：
   - 在 GitHub Desktop 按下快捷鍵 `Ctrl + Shift + G`（或點擊 `Repository > View on GitHub`）打開瀏覽器。
   - 親眼確認倉庫根目錄的檔案清單中，**同時存在 `PRD.md` 與 `implementation_plan.md`**，點開來也都有完整內容。

此時你的企劃藍圖已經穩穩地存入 Git 歷史紀錄與 GitHub 雲端中，下週無論坐在電腦教室哪一個座位，都能直接從 GitHub.com 或 GitHub Desktop 拉取（`Clone` / `Pull`）檔案繼續實作！

> 💡 **老師的真心話**
> 養成「階段性 Commit ➔ Push」的習慣，是在電腦教室上課保命的關鍵！只在自己電腦本機存檔或 Commit 還不夠，**一定要點擊 `Push origin` 送上 GitHub 雲端才算真正完成備份**！今天把 `PRD.md` 和 `implementation_plan.md` 都穩穩送上雲端，下週進入 Phase 2 時就能立刻安心動工！

---

## Ⅷ. 本週自我檢核清單 (Self-Check Checklist)

下課前，請為自己的專案逐一打勾驗收：

- [ ] 我的專案根目錄下已存在完整的 `PRD.md` 檔案，且非空白內容。
- [ ] PRD 中明確定義了 **4 個分頁**（`index.html`、`team.html`、`services.html`、`contact.html`）的各自職責與內容。
- [ ] PRD 中記錄了至少 3 組具體的色彩 HEX 色票代碼，而非模糊的形容詞。
- [ ] PRD 第 5 節已明確寫入 **「僅限標準 HTML5 + 外部 `style.css` + 原生 `script.js`，嚴禁使用 Vue / React 等前端框架」** 之技術護欄與 RWD 響應式排版規範。
- [ ] 我已請 Gemini 在「僅規劃、不動工」的前提下產出乾淨無框架的 `implementation_plan.md` 計畫書，並已複製存檔至 VS Code 專案根目錄。
- [ ] 完成 `PRD.md` 與 `implementation_plan.md` 存檔後，已在 **GitHub Desktop** 完成 `Commit to main` 與 `Push origin`。
- [ ] 我已在 **GitHub Desktop** 確認沒有遺留的 Changes 與待推送的 Commit，並在 **GitHub.com 雲端倉庫** 親眼確認 `PRD.md` 與 `implementation_plan.md` 兩份完整文件皆已上傳。

> 💡 **老師的真心話**
> 檢核清單上的每一個勾勾，都是下週 Gemini 能否精準幫你寫出代碼的保證。特別是 4 個分頁的檔名是否明確，以及兩份企劃文件是否都已經「確實 Push 到 GitHub」，下週換電腦上課時才不會發現檔案不見而手忙腳亂！

---

## Ⅸ. 踩坑急救包 (Troubleshooting)

- **Q1：Gemini 寫出來的 PRD 只有單頁，完全忘記我要做 4 個分頁怎麼辦？**
  👉 **解答**：請直接對它說：「請注意！本專案為『4 個獨立 HTML 頁面的多頁式網站』，不是單頁滾動網站！請重新修改 PRD.md 的第 4 節，明確列出 index.html、team.html、services.html、contact.html 各自獨立的內容規格。」
- **Q2：從 Gemini 複製 `PRD.md` 貼進 VS Code 後，發現 `#` 標題符號或清單格式不見了？**
  👉 **解答**：這是因為你直接反白複製了網頁渲染後的文字，而非原始 Markdown 碼！請對 Gemini 說：「請把整份 PRD.md 放進『單一個 `markdown` 程式碼區塊（三個反引號包起來）』內輸出」，接著點擊該區塊右上角的**「複製程式碼」**按鈕再貼入 VS Code，格式就會 100% 完整！
- **Q3：Gemini 在產出 `implementation_plan.md` 時，擅自偷跑開始寫 HTML 代碼怎麼辦？**
  👉 **解答**：在提示詞開頭嚴正強調：「現在是規劃階段，嚴格禁止輸出任何 HTML、CSS 或 JavaScript 程式碼，請只產出 `implementation_plan.md` 規劃書！」
- **Q4：檢查 `implementation_plan.md` 時，發現檔案樹裡出現了 `package.json`、`src/App.jsx` 或 Vue / React / Vite / Tailwind 等字眼怎麼辦？**
  👉 **解答**：千萬不能照著這份計畫做！這代表 AI 準備過度工程化。請立刻在 Gemini 對話框輸入：
  「請停下修正計畫！本專案嚴格禁止使用 React、Vue、Vite、Tailwind 或任何需 npm 編譯的前端框架！請重新修改 `implementation_plan.md`，改為純靜態的 4 個獨立 `.html` 檔案 ＋ 外部共用 `style.css` ＋ 原生 `script.js` 架構！」
- **Q5：在 GitHub.com 上看不到剛才在 VS Code 存好的 `PRD.md` 或 `implementation_plan.md` 怎麼辦？**
  👉 **解答**：這通常代表你只在 VS Code 按了存檔（`Ctrl + S`），或只在 GitHub Desktop 按了 `Commit to main`，但忘記按最後一步！請打開 GitHub Desktop，檢查右上角是否有藍色按鈕 **`Push origin`**，點下去完成上傳後，再到 GitHub.com 重新整理網頁即可看到檔案。

---

> 💡 **老師的真心話**
> 永遠記住：**「磨刀不誤砍柴工」**。這週你花在 PRD 與實作計畫書上的每 10 分鐘，將在下週為你省下 2 個小時除錯與重寫代碼的痛苦時間！當你把 `PRD.md` 與 `implementation_plan.md` 都磨到 90 分並備份上 GitHub 時，下週用 Gemini 生成網頁就已經成功了 80%！我們下週進入 Phase 2 正式動工！
