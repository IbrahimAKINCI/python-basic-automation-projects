import os
import shutil

source_folder = "source"
target_folder = "target"

os.makedirs(target_folder, exist_ok=True)

for file in os.listdir(source_folder):
    if file.endswith(".txt"):
        source_path = os.path.join(source_folder, file)
        target_path = os.path.join(target_folder, file)
        shutil.copy(source_path, target_path)

print("Kopyalama tamamlandı")
