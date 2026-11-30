import os

SKIP_DIRS = {".git", "node_modules", "$Recycle.Bin", "System Volume Information"}

def find_files(start_dir: str, target_name: str):
    target_lower = target_name.lower()
    stack = [start_dir]

    while stack:
        current = stack.pop()
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    if entry.name in SKIP_DIRS:
                        continue
                    if entry.is_dir(follow_symlinks=False):
                        stack.append(entry.path)
                    elif entry.is_file(follow_symlinks=False):
                        if entry.name.lower() == target_lower:
                            yield entry.path
        except PermissionError:
            continue

for path in find_files("D:/", "invoice_2026.xlsx"):
    print(path)