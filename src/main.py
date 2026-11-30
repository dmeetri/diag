import platform

import settings

def init():
    settings.CURENT_OS = platform.system()


if __name__ == "__main__":
    init()
