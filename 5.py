import os
import sys

def change_perms(path, file_mask, dir_mask):
    for root, dirs, files in os.walk(path):
        for d in dirs:
            try:
                os.chmod(os.path.join(root, d), dir_mask)
                print(f"Dir: {os.path.join(root, d)} -> {oct(dir_mask)}")
            except Exception as e:
                print(f"Error dir {d}: {e}")
        for f in files:
            try:
                os.chmod(os.path.join(root, f), file_mask)
                print(f"File: {os.path.join(root, f)} -> {oct(file_mask)}")
            except Exception as e:
                print(f"Error file {f}: {e}")

if __name__ == "__main__":
    if len(sys.argv) == 4:
        path = sys.argv[1]
        file_mask = int(sys.argv[2], 8)
        dir_mask = int(sys.argv[3], 8)
    else:
        path = "."
        file_mask = 0o644
        dir_mask = 0o755
        print("Using defaults: path=., files=644, dirs=755")

    change_perms(path, file_mask, dir_mask)