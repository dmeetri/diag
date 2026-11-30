import os
import platform
import sys

import psutil

def main():
    print('MAIN')
    print('/'*50)

    print("ОС:", platform.system(), platform.release())
    print("Платформа:", platform.platform())
    print("Архитектура:", platform.machine())
    print("Имя ПК:", platform.node())
    print("Процессор:", platform.processor())
    print("Пользователь:", os.environ.get("USERNAME") or os.environ.get("USER"))
    print("sys.platform:", sys.platform)
    print("Версия Python:", platform.python_version())
    print("Ядер CPU (логических):", psutil.cpu_count(logical=True))
    print("Загрузка CPU (%):", psutil.cpu_percent(interval=1))

    print()
    print('PSUTIL')
    print('/'*50)

    ram = psutil.virtual_memory()
    print("ОЗУ всего (ГБ):", round(ram.total / (1024**3), 2))
    print("ОЗУ свободно (ГБ):", round(ram.available / (1024**3), 2))

    disk = psutil.disk_usage("/")
    print("Диск / свободно (ГБ):", round(disk.free / (1024**3), 2))


if __name__ == "__main__":
    main()
