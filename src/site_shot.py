# 示範網站的手機截圖
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":390,"height":760},device_scale_factor=2,is_mobile=True)
    g.goto("file:///Volumes/WD2T/Projects/hulu-chatgpt-desktop/docs/demo/index.html"); g.screenshot(path=sys.argv[1]); print("手機寬",g.evaluate("document.documentElement.scrollWidth")); b.close()
