import os
import shutil

# Paths relative to project root
backup_folder = "cloud_storage"
restore_folder = "datasets/sample_files"

def restore_all():
    if not os.path.exists(backup_folder):
        print("⚠️ No backup found!")
        return

    if not os.path.exists(restore_folder):
        os.makedirs(restore_folder)

    for item in os.listdir(backup_folder):
        s = os.path.join(backup_folder, item)
        d = os.path.join(restore_folder, item)

        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)  # restore folder recursively
        else:
            shutil.copy2(s, d)  # restore single file
        print(f"✅ Restored: {item}")

if __name__ == "__main__":
    restore_all()
