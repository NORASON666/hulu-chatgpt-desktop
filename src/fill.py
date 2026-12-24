# 填入示範實跑結果（一次性）
p="src/content.py"; s=open(p,encoding="utf-8").read()
t='''"+card("星期寫錯了",'<p>會議紀錄寫 3 月 20 日「星期日」。</p><p style="margin-top:16px"><b>那天是星期六。</b></p>','now')+card("場地撞期了",'<p>闖關和情緒加油站都要用活動中心。</p><p style="margin-top:16px"><b>當天 9:30–11:00 早就借出去了。</b></p>','now')+card("錢算錯了",'<p>獎品 900 份 × 15 元，表上寫 12,500。</p><p style="margin-top:16px"><b>應該是 13,500。</b></p>','now')+"'''
assert "__TRAPS__" in s
s=s.replace("'<div class=\"g3 mid anim\">__TRAPS__</div>","'<div class=\"g3 mid anim\">'"+t[1:-1]+"'</div>")
s=s.replace("__MIN__ 分鐘","不到 5 分鐘").replace("__NF__","5").replace("Excel 分工與倒數時程</div></div>","Excel 分工與倒數時程<br>＋ 一份「待確認清單」</div></div>")
open(p,"w",encoding="utf-8").write(s)
