#import os 
import pathlib
import shutil
#import glob

file_scan = pathlib.Path("C:/Users/AMDOCS/Downloads")
move_file = pathlib.Path("C:/Users/AMDOCS/OneDrive/Desktop/Mídias visuais")
midia = [".png", ".jpg", ".jpeg"]

for i in file_scan.iterdir():
    if i.is_file():
        print("É um arquivo", i)
    else:
        print("Não é um arquivo")
        continue
            
    if i.suffix.lower() in midia:
        shutil.move(str(i), str(move_file))
    else:
        print("Não é mídia:", i)          