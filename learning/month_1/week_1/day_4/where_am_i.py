# -*- coding: utf-8 -*-
import os
print("cwd      (运行命令处):", os.getcwd())
print("__file__ (脚本文件)  :", os.path.abspath(__file__))
print("脚本所在目录         :", os.path.dirname(os.path.abspath(__file__)))
