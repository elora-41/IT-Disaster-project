import os
import shutil

# Direct paths relative to project root
source_folder = "datasets/sample_files"
cloud_folder = "cloud_storage"

def backup_files():
    if not os.path.exists(cloud_folder):
        os.makedirs(cloud_folder)

    for filename in os.listdir(source_folder):
        src_path = os.path.join(source_folder, filename)
        dest_path = os.path.join(cloud_folder, filename)

        shutil.copy2(src_path, dest_path)
        print(f"✅ Backed up: {filename} → {cloud_folder}")

if __name__ == "__main__":
    backup_files()
