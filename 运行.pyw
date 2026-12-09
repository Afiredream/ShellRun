#!/bin/env python

import os
import sys
import subprocess
from pathlib import Path

路径对象 = Path(__file__)
文件目录 = str(路径对象.parent)
文件名称 = 路径对象.stem
脚本路径 = os.path.join(文件目录, f"{文件名称}.ps1")

if not os.path.exists(脚本路径):
    print("没有找到脚本：", 脚本路径)
    sys.exit()

参数列表 = sys.argv.copy()
参数列表.pop(0)

if sys.platform == "win32":
    命令列表 = ["pwsh", "-WindowStyle", "Hidden", "-File", 脚本路径, *参数列表]
    其他参数 = {"creationflags": subprocess.CREATE_NO_WINDOW, "check": True}
else:
    命令列表 = ["pwsh", "-File", 脚本路径, *参数列表]
    其他参数 = {"check": True}

subprocess.run(命令列表, **其他参数)
