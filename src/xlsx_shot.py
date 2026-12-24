# Excel 截圖用：暫存副本設成一頁寬橫式（不動成果檔）
import sys,openpyxl
w=openpyxl.load_workbook("demo/校慶專案/成果/115學年度校慶工作分配與倒數時程.xlsx")
for s in w: s.page_setup.orientation="landscape"; s.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True); s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0
w.save(sys.argv[1]+"/t.xlsx")
