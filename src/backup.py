import os
import shutil

# Paths relative to project root
source_folder = "datasets/sample_files"
backup_folder = "cloud_storage"

def backup_all():
    if not os.path.exists(backup_folder):
        os.makedirs(backup_folder)

    for item in os.listdir(source_folder):
        s = os.path.join(source_folder, item)
        d = os.path.join(backup_folder, item)

        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)  # copy folder recursively
        else:
            shutil.copy2(s, d)  # copy single file
        print(f"✅ Backed up: {item}")

if __name__ == "__main__":
    backup_all()
