# 插圖 PNG 轉簡報用 JPG
import glob,os
from PIL import Image
for f in glob.glob("art/*.png"):
    a=Image.open(f).convert("RGB"); a.thumbnail((1920,1080)); a.save("docs/assets/img/"+os.path.basename(f)[:-3]+"jpg",quality=84); print(f,a.size)
