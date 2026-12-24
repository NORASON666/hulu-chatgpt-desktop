# 打包練習包與成果參考，並複製示範網站
import os,shutil,zipfile
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
os.makedirs("docs/demo",exist_ok=True); shutil.copy("demo/校慶專案/成果/index.html","docs/demo/index.html"); open("docs/.nojekyll","w").close()
for z,root,src in (("校慶專案_練習包","校慶專案","demo/原始檔"),("校慶專案_成果參考","成果參考","demo/校慶專案/成果")):
    with zipfile.ZipFile(f"docs/assets/files/{z}.zip","w",zipfile.ZIP_DEFLATED) as f:
        for n in sorted(os.listdir(src)):
            if not n.startswith("."): f.write(f"{src}/{n}",f"{root}/{n}")
        if "練習" in z: f.write("demo/prompt.txt","校慶專案/交辦內容.txt")
