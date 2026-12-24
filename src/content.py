# 投影片內容：S = [(class, html, 講稿)]
import html
S=[]
def hero(img,side,inner,note=""):
    S.append((f"hero {side}",f'<div class="bgimg" style="background-image:url(assets/img/{img}.jpg)"></div><div class="veil"></div><div class="pad"><div class="box anim">{inner}</div></div>',note))
def page(tag,title,body,note="",src=""):
    S.append(("",f'<div class="pad"><div class="tag"><i></i>{tag}</div><h2 class="title">{title}</h2>{body}</div>'+(f'<div class="src">{src}</div>' if src else ""),note))
def say(q,sub="",note=""):
    S.append(("",f'<div class="pad statement anim"><div class="q">{q}</div><div class="sub">{sub}</div></div>',note))
def prompt(t,s=""): return f'<div class="prompt {s}"><button class="copy">複製</button>{html.escape(t)}</div>'
def card(h,b,c=""): return f'<div class="card {c}"><h3>{h}</h3>{b}</div>'
def ul(*x): return "<ul>"+"".join(f"<li>{i}</li>" for i in x)+"</ul>"
def a(u,t=None): return f'<a href="{u}" target="_blank" rel="noopener">{t or u}</a>'
SH="assets/shots/"
DEMO=open(__file__.replace("src/content.py","demo/prompt.txt"),encoding="utf-8").read().strip()
GHSRC="操作圖：GitHub Docs（CC BY 4.0），橘框為原圖標示"

# ── 開場 ──
hero("cover","tl",'<div class="tag"><i></i>葫蘆國小　兩位主任專場</div><div class="htitle" style="font-size:138px;margin-top:36px">別再<br><span class="g">複製貼上了</span></div><div class="hline">ChatGPT 桌面版 × 學校行政</div><div style="margin-top:36px"><span class="pill">寫計畫</span><span class="pill">做行政</span><span class="pill">架網站</span></div><div class="who"><img src="assets/shots/nora_photo.jpg" alt="周凡淇"><div><b>周凡淇</b><span>臺北市數位學習中心　系統開發組組長</span><span>nora@hhups.tp.edu.tw</span></div></div></div><figure class="group"><img src="assets/shots/group_1224.jpg" alt="2026 年 12 月 24 日葫蘆國小現場合照"><figcaption>2026.12.24　葫蘆國小</figcaption></figure><div>',
"開場先問：上一次用 ChatGPT，複製貼上了幾次？")
hero("mountain","tr",'<div class="htitle" style="font-size:88px">辦一場校慶<br>你要<span class="g">打開幾個檔案？</span></div><div class="hline">去年的計畫、會議紀錄、<br>群組訊息、經費概算……<br><em>最累的是在檔案之間搬來搬去</em></div>',"讓兩位主任各講一件最近最花時間的行政工作，等一下就拿來做。")
page("示範","4 個檔案，<span class='g'>只交代了這段話</span>",f'<div class="mid">{prompt(DEMO,"s")}</div>',"這段話逐字就是實際跑的內容。校名、資料都是虛構的「範例國小」。")
page("實際產出",f"<span class='g'>不到 5 分鐘</span>，它交出 5 個檔案",'<div class="mid anim" style="display:grid;grid-template-columns:1fr 1fr 1.35fr auto;gap:34px;align-items:start"><div><img class="shot" src="assets/shots/demo_plan.jpg"><div class="cap">Word 實施計畫</div></div><div><img class="shot" src="assets/shots/demo_notice.jpg"><div class="cap">Word 家長通知單</div></div><div><img class="shot" src="assets/shots/demo_xlsx.jpg"><div class="cap">Excel 分工與倒數時程<br>＋ 一份「待確認清單」</div></div><div><div class="phone"><img src="assets/shots/demo_site.jpg"></div><div class="cap">手機活動網站</div></div></div>',
"這是真的跑出來的檔案，不是示意圖。誠實說明：是用同一家的 Codex 命令列在 Mac 上跑的，不是在 Windows 桌面版上跑；時間會因方案、網路、模型不同。","2026-12-24 實跑（Codex 命令列版，Mac）；資料全為虛構")
page("它沒有悶著頭寫","它還回頭問了我 <span class='g'>這些問題</span>",'<div class="g3 mid anim">'+card("星期寫錯了",'<p>會議紀錄寫 3 月 20 日「星期日」。</p><p style="margin-top:16px"><b>那天是星期六。</b></p>','now')+card("場地撞期了",'<p>闖關和情緒加油站都要用活動中心。</p><p style="margin-top:16px"><b>當天 9:30–11:00 早就借出去了。</b></p>','now')+card("錢算錯了",'<p>獎品 900 份 × 15 元，表上寫 12,500。</p><p style="margin-top:16px"><b>應該是 13,500。</b></p>','now')+'</div><div class="callout" style="margin-bottom:60px">關鍵是交代了一句：<span class="g">「資料互相矛盾的，不要自己決定」</span></div>',
"這幾個錯是我故意埋的。沒有交代那句話，它可能就自己選一個寫下去。")
hero("window_vs_key","tl",'<div class="htitle" style="font-size:96px">網頁版是<br>投遞窗口<br>桌面版是<br><span class="g">辦公室鑰匙</span></div><div class="hline">一個等你把東西遞進去<br>一個自己走進去，把事情做完</div>',"鑰匙的比喻要一路用到資安：給哪一間的鑰匙，由你決定。")
page("差在哪裡","同一個 ChatGPT，<span class='g'>不同的工作方式</span>",'''<table class="t mid"><tr><th>你要做的事</th><th>網頁版</th><th>桌面版</th></tr>
<tr><td>讀 20 份檔案</td><td>一份一份上傳</td><td class="yes">指定資料夾，自己讀</td></tr>
<tr><td>交成果</td><td>下載、改名、放回去</td><td class="yes">直接存進你的資料夾</td></tr>
<tr><td>修改 Word</td><td>改的是上傳的那份副本</td><td class="yes">改電腦裡的檔案</td></tr>
<tr><td>接其他系統</td><td>用網頁上的外掛程式</td><td class="yes">外掛程式，再加本機 MCP</td></tr>
<tr><td>風險</td><td>你貼了什麼</td><td class="nope">你開放了哪個資料夾</td></tr></table>''',"最後一列最重要：桌面版不是比較安全，是比較方便，所以權限要自己管。",'依據：'+a("https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex","OpenAI 說明中心")+"、"+a("https://learn.chatgpt.com/docs/extend/mcp","MCP 文件"))
page("已經有學校這樣做","不是未來，<span class='g'>這學期就在發生</span>",'''<div class="g2 mid anim">'''+card("某國小教學組：代課清單",'<div class="big g" style="margin:14px 0 22px">39 筆</div><p>通訊訊息、差勤截圖、審查表混在一起，約 <b>11 分鐘</b>整理成代課清單，39 筆全中。</p><p style="margin-top:14px">另一次試跑還發現：有兩節課的代課老師，差勤和清單寫的<b>不是同一個人</b>。</p>')+card("葫蘆自己的老師",'<div class="big g" style="margin:14px 0 22px">12／9</div><p>英文老師做出<b>母音子音組合遊戲</b>。</p><p style="margin-top:14px">也有老師已經拿 AI 工具搭配 <b>GitHub</b> 上的 skill 在用。</p><p style="margin-top:14px">今天學的，校內就有人可以一起討論。</p>')+'</div>',
"教學組案例是 10 月研習前用去個資素材試跑的（39 筆對教學組自己登打的正解）。葫蘆的例子是 12/9 研習現場看到的。")

# ── A 安裝 ──
page("第一段　裝起來","到 Microsoft Store <span class='g'>認這一個</span>",f'''<div class="row" style="margin-top:36px;align-items:center"><img class="shot" src="{SH}store.jpg" style="width:960px"><div class="col anim">{card("① 下載",f"<p>{a('https://chatgpt.com/features/desktop/','chatgpt.com/features/desktop')}<br>或 Microsoft Store 搜尋 ChatGPT</p>")}{card("② 看清楚",'<p>發行者是 <b>OpenAI</b>。<b>ChatGPT Classic</b> 是舊版，不要裝錯。</p>')}{card("③ 登入",'<p>用你平常網頁版的同一個帳號。</p>')}</div></div>''',
"學校電腦若鎖安裝權限，請先找資訊組長。Windows 11 最合適；Windows 10 要 1809 以上，官方只說盡力支援。","畫面：Microsoft Store 網頁版，2026-12-24")
page("第一段　裝起來","先看方案：<span class='g'>免費就能開始</span>",'''<div class="g3 mid anim">'''+card("免費版",'<div class="big g">NT$0</div><p style="margin-top:22px">桌面版可以用，也能讀本機檔案，但<b>用量有限</b>。先拿來體驗。</p>')+card("Go",'<div class="big g">NT$270</div><p style="margin-top:22px">每月。桌面版同樣是<b>有限用量</b>。</p>')+card("Plus",'<div class="big g">NT$690</div><p style="margin-top:22px">每月。固定拿來做行政，建議從這裡開始。</p>')+'</div><div class="callout" style="margin-bottom:60px">先用免費版做完今天的練習，<span class="g">不夠用再升級</span></div>',
"價格是 12/24 查的臺灣定價頁。用量上限官方沒有公布確切數字。",a("https://chatgpt.com/pricing","chatgpt.com/pricing")+"，2026-12-24 查詢；價格與內容以官網為準")
page("第一段　裝起來","打開之後，<span class='g'>先認識三個地方</span>",'''<div class="row mid" style="flex:none;align-items:center"><div class="win" style="width:1080px"><div class="bar"><span>ChatGPT（示意圖）</span><span>— ▢ ✕</span></div><div class="in"><div class="side"><b class="hot">ChatGPT ▾</b><br>新對話<br><b class="hot">專案</b><br>　📁 校慶專案<br>外掛程式<br>近期對話</div><div class="main"><div style="height:250px;color:#7c86a0;display:grid;place-items:center">今天要做什麼？</div><div style="border:2px solid var(--line);border-radius:20px;padding:24px">把這個資料夾讀完，幫我……<div style="margin-top:34px;font-size:23px;color:var(--muted)">＋　📁 校慶專案　<b class="hot" style="color:var(--ink)">要求核准 ▾</b></div></div></div></div></div><div class="col anim">'''+card("ChatGPT／Codex 切換",'<p>做行政用 <b>ChatGPT</b>。若看到「Chat／Work」，選 <b>Work</b>。</p>')+card("專案",'<p>一個專案，接一個資料夾。</p>')+card("權限",'<p>它動手之前要不要先問你。</p>')+'</div></div>',
"12/14 起付費版把 Chat 和 Work 合在一起，免費版可能還看得到切換鈕。畫面跟這張不同時，以當天看到的為準。","介面會改版，位置以你看到的畫面為準")
page("第一段　裝起來","開工前，<span class='g'>先設定兩件事</span>",'<div class="g2 mid anim">'+card('<span class="no">1</span>不要拿我的對話去訓練','<p style="margin:16px 0">網頁版登入 → 個人選單 → <b>設定</b><br>→ <b>資料控管</b>（Data controls）<br>→ 關閉「<b>為所有人改善模型</b>」<br>（Improve the model for everyone）</p><p style="color:var(--muted)">個人的免費、Plus、Pro 帳號，預設是開的。</p>')+card('<span class="no">2</span>動手之前先問我','<p style="margin:16px 0">輸入框下方的權限選單<br>→ 選「<b>要求核准</b>」</p><p>預設是「代我核准」，由另一個 AI 幫你把關。前兩週建議自己按。</p><p style="margin-top:16px"><b class="nope">不要選「完整存取權」</b>：它會能碰資料夾以外的地方。</p>')+'</div>',
"兩件都現場一起做。關閉訓練不等於可以放個資，後面會再講。",a("https://help.openai.com/en/articles/7730893-data-controls-faq","資料控管說明")+"｜"+a("https://learn.chatgpt.com/zh-Hant/docs/permission-modes","權限模式說明"))

# ── B 資料夾 ──
hero("folder","tr",'<div class="sec">第二段</div><div class="htitle" style="font-size:112px">一件事<br><span class="g">一個資料夾</span></div><div class="hline">資料夾就是你給它的辦公桌。<br>桌上有什麼，它就知道什麼。</div>')
page("第二段　交辦","開一個專案，<span class='g'>接上資料夾</span>",'<div class="row mid" style="flex:none"><div class="col anim">'+card('<span class="no">1</span>先在電腦建資料夾','<p>把這件事的檔案<b>複製</b>進去，原檔留在原處。</p>')+card('<span class="no">2</span>打開「專案」，建立專案','<p>名稱就用案名，例如「校慶專案」。</p>')+card('<span class="no">3</span>編輯專案 → 新增資料夾','<p>選剛才那個資料夾，之後都在這個專案裡交辦。</p>')+'</div><div class="card" style="flex:.85"><h3>建議長這樣</h3><div class="tree">📁 校慶專案<br>　├ 01_去年實施計畫.docx<br>　├ 02_籌備會議紀錄.txt<br>　├ 03_處室訊息.txt<br>　├ 04_經費概算.xlsx<br>　└ 📁 <span class="g">成果</span>（請它放這裡）</div></div></div>',
"強調「複製」：第一週一律用副本練習。資料夾不要直接選桌面或整個 D 槽。",a("https://learn.chatgpt.com/zh-Hant/docs/projects","官方說明：專案"))
page("第二段　交辦","交辦的五句話，<span class='g'>像交代新同事</span>",'<div class="col mid anim" style="flex:none;gap:20px">'+"".join(f'<div class="card" style="padding:24px 38px;display:flex;align-items:center;gap:30px"><span class="no">{i}</span><p><b style="display:inline-block;width:330px">{x}</b>{y}</p></div>' for i,(x,y) in enumerate([("看什麼","「把這個資料夾讀完」"),("照什麼樣子","「照去年計畫的格式和口氣」"),("交什麼","「一份 Word、一份 Excel，放進成果資料夾」"),("不確定怎麼辦","「矛盾或沒寫的標待確認，不要自己決定」"),("做完自己檢查","「轉成頁面看一遍，跑版就修好再交」")],1))+'</div>',"第 4 句最重要，回扣前面的示範。")
page("動手做 1","換你了：<span class='g'>把校慶做出來</span>",f'<div class="row mid" style="flex:none;align-items:center"><div style="flex:1.5">{prompt(DEMO,"s")}</div><div class="col anim" style="align-items:flex-start"><a class="dl" href="assets/files/校慶專案_練習包.zip" download>⬇ 下載練習包</a><p class="lead">解壓縮 → 接上專案 → 貼上這段話</p><a class="dl o" href="assets/files/校慶專案_成果參考.zip" download>⬇ 我跑出來的成果</a><p class="lead">做完再打開來比較。</p></div></div>',"等它跑的時候，請主任看它左邊列出的步驟，它在讀哪個檔。Word 轉頁面那一步，Windows 要裝 LibreOffice（第三段），沒裝可能會跳過。")
page("第二段　交辦","它寫得快，<span class='g'>簽名的還是你</span>",'<div class="g3 mid anim">'+card("對數字",'<p>金額、人數、日期、星期，回原檔對一次。</p>')+card("對依據",'<p>法規、文號、計畫名稱，請它附出處。<b>查不到出處就刪掉。</b></p>')+card("對人",'<p>誰負責、誰答應了，AI 不會知道走廊上的對話。</p>')+'</div><div class="callout" style="margin-bottom:60px">AI 交的是<span class="g">草稿</span>。核章之前，主任是最後一關。</div>')
page("學校計畫","寫計畫：<span class='g'>先對照，再動筆</span>",f'<div class="mid">{prompt("""資料夾裡有：去年核定的計畫、今年的來文與填報說明、各處室交來的資料。

1. 先列一張對照表：今年的要求每一條，去年的計畫有沒有寫到，缺什麼。先給我看，等我回覆再往下。
2. 我確認後，照去年的格式寫今年的計畫，存成 Word，放進「成果」。
3. 今年新增的要求，內容只能用資料夾裡有的；沒有的標「待補：請○○處提供」。
4. 引用法規或計畫名稱時，註明出自哪個檔案第幾頁。""")}</div>',"先對照、後動筆。這個兩段式能避免寫完才發現漏掉一整項。適用校務計畫、課程計畫、各種申請計畫。")
page("學校行政","三個<span class='g'>每週都用得到</span>的交辦",'<div class="g3 mid">'+"".join(f'<div><h3 style="font-size:38px;font-weight:900;margin-bottom:46px">{h}</h3>{prompt(p,"s")}</div>' for h,p in [("會議紀錄 → 追蹤表","讀這份會議紀錄，做成 Excel 追蹤表。\n\n欄位：決議、負責處室、期限、狀態、原文出處。\n\n沒寫負責人或期限的填「待確認」，不要猜。"),("問卷 → 一頁摘要","讀這份問卷結果 Excel。\n\n做一頁 Word：三個重點、一張圖、家長意見分類與則數。\n\n每個數字註明是哪一欄算的。先刪掉姓名和聯絡方式再分析。"),("一堆照片 → 成果報告","把照片資料夾的照片，照檔名日期排好，兩張一列放進 Word 成果表。\n\n每張先寫一句說明草稿，不要寫出學生姓名。\n\n原始照片不要改。")])+'</div>',"問主任自己的例子，當場改寫一個。照片有學生正面時，先確認能不能用。")
page("用久了更省力","同一件事講第二次，<span class='g'>就把它變成技能</span>",f'<div class="g2 mid" style="align-items:center"><div>{prompt("""剛才做校慶計畫的方式我很滿意。

請把它做成一個技能（skill），名稱叫「學校實施計畫」：
・固定用我們學校的格式
・固定先列待確認清單
・固定放進「成果」資料夾

做完告訴我，下次要怎麼叫它出來。""")}</div><div class="col anim">{card("技能是什麼","<p>一份寫好的工作說明書。下次說一句，它就照著做。</p>")}{card("適合做成技能的","<p>實施計畫、家長通知單、會議紀錄、成果報告。</p>")}</div></div>',"校內老師在用的 GitHub skill 就是同一種東西。別人寫的 skill 安裝前要先看內容、確認來源。")

# ── C LibreOffice ──
hero("inspector","tl",'<div class="sec">第三段　Windows 必看</div><div class="htitle" style="font-size:98px">寫 Word<br>要裝<br><span class="g">LibreOffice</span><br>嗎？</div><div class="hline">答案：<b>寫，不用。<br>要它自己檢查版面，要。</b></div>')
page("第三段　Word 文件","少了它，AI 等於<span class='g'>閉著眼睛排版</span>",'''<table class="t mid"><tr><th>步驟</th><th>靠什麼</th><th>Windows 要另外裝嗎</th></tr>
<tr><td>產生、修改 .docx</td><td>桌面版內建的文件工具</td><td class="yes">不用</td></tr>
<tr><td>轉成頁面圖，檢查跑版</td><td>LibreOffice</td><td class="nope">要</td></tr>
<tr><td>Word 轉 PDF、轉 ODT</td><td>LibreOffice（有 Word 也可以手動另存）</td><td class="nope">建議裝</td></tr>
<tr><td>你自己打開來看</td><td>Microsoft Word</td><td>學校電腦通常已經有</td></tr></table><div class="callout" style="margin-bottom:56px;font-size:36px">Mac 版自帶 LibreOffice，<span class="g">Windows 版沒有</span>。所以網路上的 Mac 教學不會提到這一步。</div>''',
"依據是桌面版內建文件工具（版本 26.1221）的程式註解：LibreOffice is currently bundled only on macOS/Linux。官方說明文件沒有寫到這點，GitHub 上有多位 Windows 使用者回報。以後改版可能會內附。","依據：內建文件工具 render_docx.py（26.1221.11919）程式註解；"+a("https://github.com/openai/codex/issues/51566","openai/codex #51566"))
page("第三段　Word 文件","裝 LibreOffice，<span class='g'>第二步最常漏</span>",f'''<div class="row mid" style="flex:none;align-items:center"><div class="col anim" style="flex:1.5">{card('<span class="no">1</span>下載安裝',f'<p>{a("https://www.libreoffice.org/download/download-libreoffice/","libreoffice.org")}，免費，一直按下一步。</p>')}{card('<span class="no">2</span>告訴 Windows 它在哪裡（PATH）','<p>開始 → 搜尋「<b>環境變數</b>」→ 編輯您的帳戶的環境變數 → <b>Path</b> → 編輯 → 新增，貼上：</p><div class="cmd" style="margin-top:14px">C:\\Program Files\\LibreOffice\\program</div>')}{card('<span class="no">3</span>把 ChatGPT 完全關掉再打開','<p>右下角圖示也要結束，它才讀得到新設定。</p>')}</div><div style="flex:1"><img class="shot" src="{SH}libre.jpg"><div class="cap">LibreOffice 官方下載頁</div></div></div>''',
"只裝不設 PATH，工具會回報 soffice.exe was not found on PATH，這是 Windows 使用者最常回報的狀況。我是查程式碼和回報得到的步驟，還沒有在 Windows 機器上實測，上課前要先跑一次。")
page("第三段　Word 文件","裝好了嗎？<span class='g'>貼這段給它自己檢查</span>",f'<div class="mid">{prompt("""請檢查這台 Windows 電腦能不能做 Word 版面檢查：

1. 確認找不找得到 soffice.exe（LibreOffice）。找不到就告訴我要把哪個路徑加進 PATH，先不要自己改。
2. 做一份測試用 Word：標題、一段中文、一個 3 欄表格。
3. 用 LibreOffice 轉成頁面圖，看一遍有沒有跑版。
4. 最後告訴我：哪一步成功、哪一步失敗、錯誤訊息是什麼。""")}</div><div class="callout" style="margin-bottom:50px;font-size:36px">LibreOffice 和 Word 的排版會有小差異，<span class="g">正式送出前用 Word 打開看最後一次</span></div>',"如果它說規定只能用內建的 LibreOffice，就回它：Windows 版沒有內建，請用我安裝的這一份。這是已知的說明不一致。")

# ── D 網站 ──
hero("publish","tr",'<div class="sec">第四段　架網站</div><div class="htitle" style="font-size:104px">活動網站<br>不用等<br><span class="g">廠商報價</span></div><div class="hline">一個檔案＋GitHub<br>＝全校家長打得開的網址</div>')
page("第四段　架網站","整件事<span class='g'>只有三步</span>",'<div class="flow anim mid" style="flex:none"><div class="step"><div class="no">1</div><div class="s" style="margin-top:18px">做網頁</div><div class="d">請 ChatGPT 產生<br>index.html</div></div><div class="arrow">→</div><div class="step"><div class="no">2</div><div class="s" style="margin-top:18px">放上 GitHub</div><div class="d">拖曳上傳<br>就像雲端硬碟</div></div><div class="arrow">→</div><div class="step"><div class="no">3</div><div class="s" style="margin-top:18px">打開 Pages</div><div class="d">按 Save<br>得到網址</div></div></div><div class="g3" style="margin-bottom:70px">'+card("為什麼用 GitHub",'<p>公開網站免費，不用租主機。</p>')+card("改壞了救得回來",'<p>每次修改都留紀錄。</p>')+card("適合放",'<p>活動頁、教學遊戲、簡報。你正在看的這份就是。</p>')+'</div>',"純展示的網頁適合；要登入、收資料、收費的不適合放這裡。",a("https://docs.github.com/en/pages","GitHub Pages 官方文件"))
page("GitHub 第 1 步","開帳號，<span class='g'>建一個 repository</span>",f'<div class="row mid" style="flex:none;align-items:center"><div style="flex:.8"><img class="shot" src="{SH}gh_new.png"><div class="cap">右上角「＋」→ New repository</div></div><div style="flex:1.25"><img class="shot" src="{SH}gh_name.png"><div class="cap">Repository name：填英文，例如 sports-day-115</div><div style="margin-top:28px">{card("照這樣選",ul(a("https://github.com/signup","github.com/signup")+" 註冊，信箱要驗證","Visibility 選 <b>Public</b>（免費帳號要公開才能用 Pages）","Add README 打開 → <b>Create repository</b>"))}</div></div></div>',"帳號名稱會出現在網址裡，建議用學校或處室名稱，不要用個人綽號。帳號開好建議設兩步驟驗證。圖中的 octocat.github.io 是官方範例，我們填自己的英文名。",GHSRC)
page("GitHub 第 2 步","把檔案<span class='g'>拖進去</span>",f'<div class="col mid" style="flex:none"><img class="shot" src="{SH}gh_upload.png" style="width:1500px"><div class="g3 anim">{card("Add file → Upload files","<p>把 index.html 和圖片一起拖進網頁。</p>")}{card("檔名要一模一樣","<p>首頁一定叫 <b>index.html</b>，全部小寫。</p>")}{card("按綠色按鈕","<p>選 <b>Commit directly to the main branch</b>，再按 Commit changes。</p>")}</div></div>',"單檔上限 25 MB、一次最多 100 個檔。官方文件對團隊建議開分支，我們自己一個人用，直接放 main 就好。",GHSRC)
page("GitHub 第 3 步","打開 Pages，<span class='g'>按 Save</span>",f'<div class="col mid anim" style="flex:none;gap:26px"><div style="display:flex;gap:26px;align-items:center"><span class="no">1</span><img class="shot" src="{SH}gh_settings.png" style="width:1180px"><p class="lead" style="margin:0"><b>Settings</b></p></div><div style="display:flex;gap:26px;align-items:center"><span class="no">2</span><div class="card" style="padding:26px 36px;width:1180px"><p>左側選單 <b>Pages</b> → Source 選 <b>Deploy from a branch</b></p></div></div><div style="display:flex;gap:26px;align-items:center"><span class="no">3</span><img class="shot" src="{SH}gh_folder.png" style="width:1180px"><p class="lead" style="margin:0">選 <b>main</b><br>選 <b>/ (root)</b><br>按 <b>Save</b></p></div></div>',"第一次選之前，main 那格會顯示 None。",GHSRC)
page("GitHub 完成","等幾分鐘，<span class='g'>網址就活了</span>",f'<div class="row mid" style="flex:none;align-items:center"><div class="col anim" style="flex:1.2"><div class="cmd" style="font-size:36px;padding:30px 36px">https://<b>帳號</b>.github.io/<b>repository名稱</b>/</div>{card("最多等 10 分鐘","<p>出現 404 先別急著重做，過幾分鐘再重新整理。</p>")}{card("要改內容","<p>同名檔案再上傳一次，就會蓋過去。</p>")}<a class="dl" style="align-self:flex-start" href="demo/" target="_blank">打開剛才的校慶網站 ↗</a></div><div class="phone" style="width:340px"><img src="{SH}demo_site.jpg"></div></div>',"這個校慶網站就放在這份簡報同一個 GitHub 上，可以用手機現場打開。",a("https://docs.github.com/en/pages/quickstart","GitHub Pages quickstart"))
page("進階","熟了以後，<span class='g'>連上傳都請它做</span>",f'<div class="g2 mid" style="align-items:center"><div class="col anim">{card("先裝兩個工具（只做一次）",'<div class="cmd">winget install --id Git.Git</div><div class="cmd" style="margin:14px 0">winget install --id GitHub.cli</div><div class="cmd">gh auth login</div><p style="margin-top:18px">在「終端機」一行一行貼。最後一行會開瀏覽器，請你登入。</p>')}{card("不想碰 GitHub？","<p>Plus 以上可用 ChatGPT 內建的 <b>Sites</b> 發布。免費版和 Go 沒有。</p>")}</div><div>{prompt("""把「成果」裡的 index.html 發布成 GitHub Pages 網站。

1. 先檢查內容有沒有學生姓名、電話、信箱、內部資料，列給我看。
2. 我說可以之後，再建立公開 repository「sports-day-115」並上傳。
3. 打開 Pages，用 main 分支。
4. 等網址真的打得開，再把網址給我。""")}</div></div>',"密碼與驗證碼都在瀏覽器裡輸入，不要貼進對話框。",a("https://help.openai.com/en/articles/20001339","Sites 方案說明"))
say('放上 GitHub<br>＝<span class="g">貼在校門口</span>','學生姓名與照片、電話、成績、輔導紀錄、內部公文，一律不放。<br>刪掉也來不及：修改紀錄看得到舊版，別人也可能已經存走。',"Public repository 不只網站看得到，所有檔案和歷史版本都看得到。放之前問自己：這份東西能不能貼在校門口？")

# ── E MCP ──
hero("plug","tl",'<div class="sec">第五段　MCP</div><div class="htitle" style="font-size:104px">MCP 是<br>AI 的<br><span class="g">萬用插座</span></div><div class="hline">以前每種系統都要各接各的線。<br>現在講好用同一種插頭。</div>',"官方的比喻是 USB-C：Think of MCP like a USB-C port for AI applications。")
page("第五段　MCP","插上去之後，<span class='g'>交辦可以跨系統</span>",'''<table class="t mid"><tr><th>你想說的話</th><th>沒有接</th><th>接上之後</th></tr>
<tr><td>「下週哪幾天可以開籌備會？」</td><td>你把行事曆打給它</td><td class="yes">它自己看行事曆</td></tr>
<tr><td>「找出家長會寄來的回覆」</td><td>你開信箱複製貼上</td><td class="yes">它自己搜尋信箱</td></tr>
<tr><td>「把成果放到共用雲端」</td><td>你下載再上傳</td><td class="yes">它直接讀寫雲端</td></tr>
<tr><td>「查一下官方文件怎麼說」</td><td>它憑印象回答</td><td class="yes">它查文件再回答</td></tr></table><div class="callout" style="margin-bottom:60px">資料夾讓它看見<span class="g">你的電腦</span>，MCP 讓它碰到<span class="g">外面的系統</span></div>''',"實際做得到哪些，看每個外掛開放的功能。",a("https://modelcontextprotocol.io/docs/getting-started/intro","modelcontextprotocol.io"))
page("第五段　MCP","兩種接法，<span class='g'>先用簡單的</span>",'<div class="g2 mid anim">'+card("入門：外掛程式",ul("左側打開「<b>外掛程式</b>」","搜尋，例如 Gmail、Google Drive","按「＋」安裝，照提示登入","開<b>新對話</b>，輸入 <b>@</b> 選它")+'<p style="margin-top:20px;color:var(--muted)">不用懂 MCP，它在背後幫你接好。</p>')+card("進階：自己加 MCP 伺服器",ul("<b>設定</b> → <b>MCP 伺服器</b>","<b>新增伺服器</b>，取名字","選 <b>Streamable HTTP</b>，貼網址","儲存 → <b>重新啟動</b>","對話框輸入 <b>/mcp</b> 看有沒有接上")+'<p style="margin-top:20px;color:var(--muted)">STDIO 是在你電腦上跑的程式，先不用碰。</p>')+'</div>',"學校的 Google 帳號可能被管理者擋住外掛授權，先用個人帳號或問資訊組。",a("https://learn.chatgpt.com/zh-Hant/docs/extend/mcp","官方說明：MCP")+"｜"+a("https://learn.chatgpt.com/zh-Hant/docs/plugins","外掛程式"))
page("動手做 2","第一個 MCP：<span class='g'>只能查，不能改</span>",f'<div class="g2 mid" style="align-items:center"><div class="col anim">{card("新增伺服器時填",'<p style="margin-bottom:12px">名稱</p><div class="cmd">openaiDocs</div><p style="margin:18px 0 12px">類型：Streamable HTTP，網址</p><div class="cmd">https://developers.openai.com/mcp</div>')}{card("這是什麼","<p>OpenAI 官方的文件查詢，不會碰到你的資料，適合練習。</p>")}</div><div>{prompt("""用 openaiDocs 查官方文件，回答我：

ChatGPT 桌面版在 Windows 上，「要求核准」和「代我核准」差在哪裡？

用國小主任聽得懂的話說，並附上你查到的頁面網址。""")}</div></div>',"看重點：它會先出現呼叫工具的畫面，再回答，而且附得出網址。","2026-12-24 測試，端點可正常連線")
page("第五段　MCP","插上之前，<span class='g'>先問三句</span>",'<div class="g3 mid anim">'+card("誰做的？",'<p>官方或你認識的單位才裝。來路不明的 MCP，等於把鑰匙給陌生人。</p>')+card("能做什麼？",'<p>只能讀，還是可以寄信、刪檔？能只開讀取就只開讀取。</p>')+card("用完了嗎？",'<p>不用就移除。接得越多，出事時牽連越廣。</p>')+'</div><div class="callout" style="margin-bottom:60px">寄信、刪除、發布，<span class="g">永遠留給自己按</span></div>',"信件或網頁裡可能藏著寫給 AI 的指令，叫它把資料寄出去。所以對外動作一定要自己確認。")

# ── 收尾 ──
page("學校專用底線","這些資料，<span class='g'>不要進資料夾</span>",'<div class="g2 mid anim">'+card('<span class="ico">✕</span>不放',ul("學生姓名、身分證字號、電話、住址","輔導、特教、健康、家庭狀況紀錄","個人成績、獎懲","密碼、金鑰、憑證","密件與未公開的公文"),"now")+card('<span class="ico">→</span>改成這樣',ul("姓名換成代號，對照表留在自己電腦的別處","只給統計數字，不給逐筆名單","先用假資料把流程跑通","一次只開一個案子的資料夾","不確定，先問資訊組長"),"want")+'</div>',"關掉訓練、選要求核准，都不等於可以放個資。檔案內容仍然會送到 OpenAI 的伺服器處理。")
page("卡住的時候","四個<span class='g'>最常遇到</span>的狀況",'''<table class="t mid"><tr><th>狀況</th><th>先做這件事</th></tr>
<tr><td>它說看不到檔案</td><td>確認專案有接資料夾，檔案有先存檔、關閉</td></tr>
<tr><td>soffice.exe was not found on PATH</td><td>回第三段補 PATH，再把 ChatGPT 完全關掉重開</td></tr>
<tr><td>網站 404</td><td>檔名是不是 index.html、Pages 有沒有按 Save、等 10 分鐘</td></tr>
<tr><td>做出來不對</td><td>不要重來。告訴它哪一頁、哪裡錯、要改成什麼</td></tr></table><div class="callout" style="margin-bottom:60px">萬用解法：<span class="g">把錯誤畫面截圖貼給它，問「怎麼修？」</span></div>''')
page("帶回去","接下來三週，<span class='g'>一週一件</span>",'<div class="flow anim mid" style="flex:none"><div class="step"><div class="d">第 1 週</div><div class="s">一份計畫</div><div class="d">挑一份要改版的計畫，<br>用副本做一次</div></div><div class="arrow">→</div><div class="step"><div class="d">第 2 週</div><div class="s">一個網站</div><div class="d">挑一場活動，<br>放上 GitHub</div></div><div class="arrow">→</div><div class="step"><div class="d">第 3 週</div><div class="s">一個技能</div><div class="d">把最常做的事，<br>變成一句話</div></div></div>',"請兩位現在就寫下第 1 週要做哪一份。")
hero("closing","tl",'<div class="htitle" style="font-size:112px">把時間<br>還給<br><span class="g">學校裡的人</span></div><div class="hline">計畫有人起草，表格有人整理。<br>走進教室、陪孩子說話，<br>只有你做得到。</div>',"回到開場問的那件最花時間的事，請主任說說打算怎麼交辦。")
