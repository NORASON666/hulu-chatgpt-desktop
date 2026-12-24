# 抓公開頁面的實際畫面（未登入）
import sys
from playwright.sync_api import sync_playwright
n,u=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={"width":1440,"height":900},device_scale_factor=1.5,locale="zh-TW",user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/143.0 Safari/537.36")
    g=c.new_page(); g.goto(u,wait_until="domcontentloaded",timeout=30000); g.wait_for_timeout(4000); g.screenshot(path=f"{sys.argv[3]}/{n}.png"); print(n,g.title()); b.close()
