from pathlib import Path
import shutil
import sys

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).parent

SOURCE_DIR = BASE_DIR / "files"

EXTENSION_MAP = {
    "PDF": [".pdf"],
    "IMG": [".jpg", ".png", ".jpeg"],
    "DOCX": [".docx"]
}

for file in SOURCE_DIR.iterdir():
    if file.is_file():
        moved = False

        if file.suffix == ".py" or file.suffix == ".exe" or file.suffix == ".log":
            continue

        for folder, extensions in EXTENSION_MAP.items():
            if file.suffix.lower() in extensions:
                target_dir = SOURCE_DIR / folder
                target_dir.mkdir(exist_ok=True)

                shutil.move(str(file), str(target_dir / file.name))
                moved = True
                break

        if not moved:
            other_dir = SOURCE_DIR / "OTHERS"
            other_dir.mkdir(exist_ok=True)
            shutil.move(str(file), str(other_dir / file.name))

print("Dosyalar ayrıldı.")
input("Çıkmak için Enter'a basın...")
