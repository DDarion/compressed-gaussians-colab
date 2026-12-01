import os

folder = r"C:\Users\Darion\source\repos\ECNG3020 - PYTHON\Casual dataset\dataset_2\50_picture\fire extinguisher\images"

files = sorted(os.listdir(folder))

for i, name in enumerate(files, start=1):
    ext = os.path.splitext(name)[1]
    os.rename(os.path.join(folder, name), os.path.join(folder, f"{i:04d}{ext}"))