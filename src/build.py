# 產生 docs/index.html；內容在 content.py
import html,os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
import content
r=lambda f:open(os.path.join(B,f),encoding="utf-8").read()
out=[]
for k,(cls,body,note) in enumerate(content.S,1):
    f="" if "nofoot" in cls else f'<div class="foot"><span></span><span><b>{k}</b> / {len(content.S)}</span></div>'
    out.append(f'<section class="slide {cls}" data-note="{html.escape(note)}">{body}{f}</section>')
js=r("base_js.html").replace("if(e.target.closest('a'))return;","if(e.target.closest('a,button,.prompt,.cmd,#notes')||getSelection().toString())return;")
extra='''<div id="notes"></div><script>
const N=document.getElementById('notes'),nn=()=>N.textContent=S[i].dataset.note||'（這頁沒有講稿）';
document.addEventListener('slidechange',nn);nn();
addEventListener('keydown',e=>{if(e.key==='n'||e.key==='N')N.classList.toggle('on')});
document.querySelectorAll('.copy').forEach(b=>b.onclick=()=>{const t=b.parentElement.cloneNode(true);t.querySelector('.copy').remove();
navigator.clipboard.writeText(t.textContent.trim()).then(()=>{b.textContent='已複製 ✓';setTimeout(()=>b.textContent='複製',1500)})});
</script>'''
js=js.replace('<script src="assets/vendor',extra+'<script src="assets/vendor',1)
open(os.path.join(B,"../docs/index.html"),"w",encoding="utf-8").write(f'''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>別再複製貼上了｜ChatGPT 桌面版 × 學校行政</title><style>{r("base.css")}{r("extra.css")}</style></head><body><div id="stage">{"".join(out)}</div><div id="bar"></div><div id="hint">← → 換頁　F 全螢幕　N 講稿</div>{js}''')
print(len(out),"頁")
