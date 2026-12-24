# 逐頁截圖＋溢出檢查；可分段平行：check.py 起 迄 輸出夾
import sys
from playwright.sync_api import sync_playwright
a,b_,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
base=sys.argv[4] if len(sys.argv)>4 else "file:///Volumes/WD2T/Projects/hulu-chatgpt-desktop/docs/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=swiftshader","--enable-webgl","--ignore-gpu-blocklist","--enable-unsafe-swiftshader"]); g=b.new_page(viewport={"width":1920,"height":1080})
    g.on("pageerror",lambda e:print("JS錯誤",e)); g.on("requestfailed",lambda r:print("載入失敗",r.url))
    g.goto(f"{base}#{a}"); n=g.evaluate("S.length")
    for k in range(a,min(b_,n)+1):
        g.evaluate(f"go({k-1})"); g.wait_for_timeout(1500)
        r=g.evaluate("""()=>{const s=S[i],out=[];const f=s.querySelector('.src'),lim=f?f.offsetTop:1030;
        s.querySelectorAll('.pad>*:not(.bgimg),.card,.prompt,.shot,.phone,.cap,table,.callout,.box>*').forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom>lim+2||r.right>1850||r.left<0||r.top<20)out.push([e.className||e.tagName,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)].join(' '));if(e.scrollWidth>e.clientWidth+4&&e.clientWidth)out.push('內部溢出 '+e.className)});
        const k=[...s.querySelectorAll('.pad>*')];for(let j=1;j<k.length;j++){const a=k[j-1].getBoundingClientRect(),b=k[j].getBoundingClientRect();if(b.top<a.bottom-2)out.push('重疊 '+k[j-1].className+'/'+k[j].className)}return out}""")
        if r: print(k,r)
        g.screenshot(path=f"{o}/s{k:02d}.jpg",type="jpeg",quality=70)
    b.close()
