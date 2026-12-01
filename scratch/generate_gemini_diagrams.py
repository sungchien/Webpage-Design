import os
import subprocess
from PIL import Image, ImageChops

output_dir = os.path.abspath("img")
os.makedirs(output_dir, exist_ok=True)
user_data_dir = os.path.abspath("scratch/edge_diagram_profile")
os.makedirs(user_data_dir, exist_ok=True)
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

BASE_CSS = """
  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 30px;
    background: transparent;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", "PingFang TC", sans-serif;
    display: inline-block;
  }
  .container {
    background: #ffffff;
    border-radius: 20px;
    padding: 32px 40px;
    box-shadow: 0 10px 40px rgba(15, 23, 42, 0.08), 0 1px 3px rgba(15, 23, 42, 0.05);
    border: 1px solid #e2e8f0;
    display: flex;
    flex-direction: column;
    gap: 24px;
    max-width: 1100px;
  }
  .header {
    display: flex;
    align-items: center;
    gap: 14px;
    border-bottom: 2px solid #f1f5f9;
    padding-bottom: 16px;
  }
  .header-icon {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    color: white;
    flex-shrink: 0;
  }
  .header-title {
    font-size: 22px;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.02em;
  }
  .header-subtitle {
    font-size: 14px;
    color: #64748b;
    margin-top: 2px;
  }
  .flow-row {
    display: flex;
    align-items: stretch;
    gap: 12px;
  }
  .card {
    flex: 1;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    position: relative;
  }
  .card.highlight {
    background: #f0fdf4;
    border-color: #86efac;
    box-shadow: 0 4px 20px rgba(34, 197, 94, 0.12);
  }
  .card.primary {
    background: #eff6ff;
    border-color: #93c5fd;
    box-shadow: 0 4px 20px rgba(59, 130, 246, 0.12);
  }
  .card.purple {
    background: #faf5ff;
    border-color: #d8b4fe;
    box-shadow: 0 4px 20px rgba(168, 85, 247, 0.12);
  }
  .card.amber {
    background: #fffbeb;
    border-color: #fde68a;
    box-shadow: 0 4px 20px rgba(245, 158, 11, 0.12);
  }
  .card-tag {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 4px 10px;
    border-radius: 9999px;
    width: fit-content;
  }
  .card-title {
    font-size: 17px;
    font-weight: 700;
    color: #1e293b;
  }
  .card-desc {
    font-size: 14px;
    color: #475569;
    line-height: 1.6;
  }
  .arrow {
    display: flex;
    align-items: center;
    justify-content: center;
    color: #94a3b8;
    font-size: 22px;
    font-weight: bold;
    padding: 0 2px;
    flex-shrink: 0;
  }
  code {
    background: rgba(15, 23, 42, 0.06);
    padding: 1px 5px;
    border-radius: 4px;
    font-family: Consolas, "Courier New", monospace;
    font-size: 12.5px;
  }
"""

diagrams = {}

# 1. Week 12 Gemini interview flow
diagrams["diagram_12_gemini_interview.png"] = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
<div class="container" style="width: 1080px;">
  <div class="header">
    <div class="header-icon" style="background: linear-gradient(135deg, #ec4899, #8b5cf6);">💬</div>
    <div>
      <div class="header-title">Gemini 網頁版「蘇格拉底式需求訪談」循序流程</div>
      <div class="header-subtitle">無須代理指令！透過嚴格追問機制將模糊靈感打磨為施工級 PRD.md</div>
    </div>
  </div>
  <div class="flow-row">
    <div class="card primary">
      <div class="card-tag" style="background: #dbeafe; color: #1e40af;">步驟 1</div>
      <div class="card-title">貼上訪談 Prompt</div>
      <div class="card-desc">在 <code>gemini.google.com</code> 開啟新對話，設定 5 大維度與「禁止空泛」的嚴格追問規則。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card purple">
      <div class="card-tag" style="background: #f3e8ff; color: #6b21a8;">步驟 2</div>
      <div class="card-title">多輪問答聚焦細節</div>
      <div class="card-desc">拒絕回答「隨便」，依序補齊目標受眾情境、HEX 色票、4 個分頁與禁用框架紅線。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card amber">
      <div class="card-tag" style="background: #fef3c7; color: #b45309;">步驟 3</div>
      <div class="card-title">複製存成 PRD.md</div>
      <div class="card-desc">請 Gemini 以單一 <code>markdown</code> 程式碼區塊輸出，一鍵複製貼入 VS Code 存檔。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card highlight">
      <div class="card-tag" style="background: #dcfce7; color: #15803d;">步驟 4</div>
      <div class="card-title">GitHub Desktop 推送</div>
      <div class="card-desc">於 GitHub Desktop 執行 <code>Commit to main</code> 與 <code>Push origin</code> 備份上雲端。</div>
    </div>
  </div>
</div>
</body></html>"""

# 2. Week 13 Gemini multi-page generation flow
diagrams["diagram_13_gemini_generation_flow.png"] = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
<div class="container" style="width: 1080px;">
  <div class="header">
    <div class="header-icon" style="background: linear-gradient(135deg, #3b82f6, #1d4ed8);">⚙️</div>
    <div>
      <div class="header-title">Phase 2 Gemini 網頁版核心工作流：上下文鎖定與接力生成</div>
      <div class="header-subtitle">先定錨共用架構與首頁，再同對話接力產出分頁，徹底告別複製貼上走樣</div>
    </div>
  </div>
  <div class="flow-row">
    <div class="card">
      <div class="card-tag" style="background: #e2e8f0; color: #475569;">步驟 1</div>
      <div class="card-title">上傳藍圖鎖定規格</div>
      <div class="card-desc">開啟新對話並上傳 <code>PRD.md</code> 與 <code>implementation_plan.md</code>，對齊色票與技術護欄。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card primary">
      <div class="card-tag" style="background: #dbeafe; color: #1e40af;">步驟 2</div>
      <div class="card-title">定錨共用骨架＋首頁</div>
      <div class="card-desc">第一棒先產出 <code>style.css</code>、<code>script.js</code> 與 <code>index.html</code>，確立導覽列與 Class 規範。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card amber">
      <div class="card-tag" style="background: #fef3c7; color: #b45309;">步驟 3</div>
      <div class="card-title">同對話接力生分頁</div>
      <div class="card-desc">在同一對話沿用相同頁首頁尾，依序完整產出 <code>team</code>、<code>services</code> 與 <code>contact.html</code>。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card highlight">
      <div class="card-tag" style="background: #dcfce7; color: #15803d;">步驟 4</div>
      <div class="card-title">Diff 品管與生圖提交</div>
      <div class="card-desc">用 GitHub Desktop 看 Diff 檢查改動、下載 Gemini 生圖入 <code>img/</code>，最後推送上雲端。</div>
    </div>
  </div>
</div>
</body></html>"""

# 3. Week 13 Gemini image generation & download flow
diagrams["diagram_13_gemini_image_flow.png"] = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>
<div class="container" style="width: 1080px;">
  <div class="header">
    <div class="header-icon" style="background: linear-gradient(135deg, #f43f5e, #e11d48);">🖼️</div>
    <div>
      <div class="header-title">Gemini 網頁版圖片生成、下載與 HTML 路徑關聯流程</div>
      <div class="header-subtitle">告別灰色 placeholder 假圖，親手為 4 大分頁換上高畫質真實商業素材</div>
    </div>
  </div>
  <div class="flow-row">
    <div class="card primary">
      <div class="card-tag" style="background: #dbeafe; color: #1e40af;">步驟 1</div>
      <div class="card-title">輸入生圖提示詞</div>
      <div class="card-desc">在 Gemini 對話框指定主體細節、光影調性與長寬比例（Banner <code>16:9</code>、卡片 <code>1:1</code>）。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card amber">
      <div class="card-tag" style="background: #fef3c7; color: #b45309;">步驟 2</div>
      <div class="card-title">下載並重命名入 img/</div>
      <div class="card-desc">點擊圖片右上角下載，移入專案 <code>img/</code> 資料夾並改名為英文小寫（如 <code>hero_clinic.png</code>）。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card purple">
      <div class="card-tag" style="background: #f3e8ff; color: #6b21a8;">步驟 3</div>
      <div class="card-title">VS Code 核對副檔名</div>
      <div class="card-desc">修改 HTML 的 <code>&lt;img src="img/..."&gt;</code>，務必確認 <code>.png</code> / <code>.jpg</code> 與實體檔案完全一致。</div>
    </div>
    <div class="arrow">➔</div>
    <div class="card highlight">
      <div class="card-tag" style="background: #dcfce7; color: #15803d;">步驟 4</div>
      <div class="card-title">瀏覽器刷新驗證</div>
      <div class="card-desc">於瀏覽器開啟 4 個頁面並按 <code>F5</code> 重新整理，確認所有圖片皆清晰顯示無破圖。</div>
    </div>
  </div>
</div>
</body></html>"""

for filename, html_content in diagrams.items():
    temp_html = os.path.abspath(f"scratch/temp_{filename}.html")
    out_png = os.path.join(output_dir, filename)
    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    file_url = "file:///" + temp_html.replace("\\", "/")
    cmd = [
        edge_path,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--user-data-dir={user_data_dir}",
        f"--screenshot={out_png}",
        "--window-size=1250,700",
        file_url,
    ]
    subprocess.run(cmd, check=True)

    im = Image.open(out_png)
    bg = Image.new(im.mode, im.size, im.getpixel((0, 0)))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 20
        w, h = im.size
        crop_box = (
            max(0, bbox[0] - pad),
            max(0, bbox[1] - pad),
            min(w, bbox[2] + pad),
            min(h, bbox[3] + pad),
        )
        im_cropped = im.crop(crop_box)
        im_cropped.save(out_png)

    print(f"Rendered: {filename} -> Dimensions: {Image.open(out_png).size}")
