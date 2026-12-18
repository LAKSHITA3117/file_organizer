from pathlib import Path
import shutil
folder=Path(input("Folder to organize: ")).expanduser()
if not folder.is_dir(): raise SystemExit("Folder not found.")
types={"Images":{".png",".jpg",".jpeg",".gif",".webp"},"Documents":{".pdf",".docx",".txt",".pptx",".xlsx"},"Videos":{".mp4",".mov",".mkv"},"Audio":{".mp3",".wav"},"Archives":{".zip",".rar"},"Code":{".py",".js",".html",".css"}}
for f in list(folder.iterdir()):
    if not f.is_file(): continue
    category=next((name for name,exts in types.items() if f.suffix.lower() in exts),"Others")
    dest=folder/category; dest.mkdir(exist_ok=True)
    target=dest/f.name
    if target.exists(): target=dest/(f.stem+"_copy"+f.suffix)
    shutil.move(str(f),str(target)); print(f.name,"->",category)
