import os
import shutil

# Direct paths relative to project root
cloud_folder = "cloud_storage"
restore_folder = "datasets/sample_files"

def restore_files():
    if not os.path.exists(cloud_folder):
        print("⚠️ No backup found!")
        return

    for filename in os.listdir(cloud_folder):
        src_path = os.path.join(cloud_folder, filename)
        dest_path = os.path.join(restore_folder, filename)

        shutil.copy2(src_path, dest_path)
        print(f"✅ Restored: {filename} → {restore_folder}")

if __name__ == "__main__":
    restore_files()
