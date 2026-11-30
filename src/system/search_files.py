import os
import string

import settings

def _get_root_dirs() -> list[str]:
    """Получает корневую папку в зависимости от ОС

    Returns:
        list[str]: Список корневых каталогов
    """
    if settings.CURENT_OS == "Windows":
        return [
            f"{letter}:\\" for letter in string.ascii_uppercase if os.path.exists(f"{letter}:\\")
        ]

    return ["/"]

def find_files(start_dirs: list[str], target_name: str):
    target_lower = target_name.lower()
    stack = list(start_dirs)

    while stack:
        current = stack.pop()
        try:
            with os.scandir(current) as entries:
                for entry in entries:
                    if entry.name in settings.SKIP_DIRS: continue

                    if entry.is_dir(follow_symlinks=False):
                        stack.append(entry.path)
                    elif entry.is_file(follow_symlinks=False):
                        if entry.name.lower() == target_lower:
                            yield entry.path
        except (PermissionError, FileNotFoundError, OSError):
            continue

def run():
    roots = _get_root_dirs()
    for path in find_files(roots, "Снимок экрана — 2026-11-27 в 21.53.37.png"):
        print(path)
