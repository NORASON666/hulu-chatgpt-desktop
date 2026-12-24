# 把示範成果與網頁截圖整理成簡報用圖
import glob,shutil,sys
from PIL import Image
O=sys.argv[1]+"/"; SH="docs/assets/shots/"
def sv(src,dst,w,crop=None):
    a=Image.open(src).convert("RGB")
    if crop: a=a.crop(crop)
    if a.width>w: a=a.resize((w,round(a.height*w/a.width)))
    a.save(SH+dst,quality=86)
pg=lambda k:sorted(glob.glob(O+f"*{k}*.png"))
sv(pg("實施計畫")[0],"demo_plan.jpg",900); sv(pg("家長通知單")[0],"demo_notice.jpg",900); sv(O+"site.png","demo_site.jpg",780)
sv(pg("工作分配")[0],"demo_xlsx.jpg",1300)
sv("art/web/store.png","store.jpg",1500,(0,0,2160,1000)); sv("art/web/libre.png","libre.jpg",1300)
for a,b in (("repo-create-global-nav-update","gh_new"),("create-repository-name-pages","gh_name"),("upload-files-button","gh_upload"),("repo-actions-settings","gh_settings"),("publishing-source-folder-drop-down","gh_folder")): shutil.copy(f"art/gh/{a}.png",SH+b+".png")
fs=pg("實施計畫")+pg("通知單")+pg("工作分配")[:4]+[SH+"demo_site.jpg",SH+"libre.jpg"]
im=Image.new("RGB",(2000,640*((len(fs)+3)//4)),"#999")
for i,f in enumerate(fs):
    a=Image.open(f).convert("RGB"); a.thumbnail((490,630)); im.paste(a,((i%4)*500,(i//4)*640))
im.save(O+"sheet.jpg")
