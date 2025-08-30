import os

folder = "Images"
files = os.listdir(folder)
count = 1

for file in files:
    name,ext = os.path.splitext(file)
    if ext == ".jpg":
        newName = "image" + str(count) + ".png"
        oldPath = os.path.join(folder,file)
        newPath = os.path.join(folder,newName)
        os.rename(oldPath,newPath)
        count += 1

