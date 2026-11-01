import os
from time import strftime
from tkinter import Tk, messagebox

from .betterfunc import colorful_print
from .io_init import _enable_windows_ansi

file = False
pathf = 'NoFile'
_enable_windows_ansi()

def set_file(path: str):
    """
    设置输出内容为某文件
    """
    global file, pathf
    if not os.path.exists(path):
        raise FileNotFoundError(f'文件不存在：{path}')
    pathf = path
    file = True

def print(text : str, sep : str = ' ', flush=True):
    """
    输出日志
    [年份-月份-日期 时:分:秒] 日志内容
    """
    text = str(text)
    if not file:
        dct = { ( 0 , 20 ) : '34' }
        end = len(text) + 21
        if 'err' in text.lower():
            dct[(21, end)] = '31'
        elif 'succ' in text.lower():
            dct[(21, end)] = '32'
        elif 'info' in text.lower():
            dct[(21, end)] = '33'
        elif 'warn' in text.lower():
            dct[(21, end)] = '35'
        colorful_print(
            f'[{strftime("%Y-%m-%d %H:%M:%S")}] {text}',
            color = dct ,sep = sep, flush=flush)
    else:
        text = f'[{strftime("%Y-%m-%d %H:%M:%S")}] {text}'
        with open(pathf, 'a', encoding='utf-8') as f:
            f.write(text + '\n')

def error(text : str, sep : str = ' ', flush=True):
    """
    输出错误日志并返回1
    """
    colorful_print(f'[{strftime("%Y-%m-%d %H:%M:%S")}] {text}!', color=
        {(0, 20) : '34', (21, len(text) + 22) : '31'}, sep=sep, flush=flush)
    exit(1)

def succs(text : str, sep : str = ' ', flush=True):
    """
    输出成功提示并返回0
    """
    colorful_print(f'[{strftime("%Y-%m-%d %H:%M:%S")}] {text}~', color=
        {(0, 20) : '34', (21, len(text) + 22) : '32'}, sep=sep, flush=flush)
    exit(0)

def info_gui(name : str, text : str):
    """
    显示消息提示框
    """
    root = Tk()
    root.withdraw()
    messagebox.showinfo(name, text, parent=root)
    root.destroy()

def warn_gui(name : str, text : str):
    """
    显示警告提示框
    """
    root = Tk()
    root.withdraw()
    messagebox.showwarning(name, text, parent=root)
    root.destroy()

def error_gui(name : str, text : str):
    """
    显示错误提示框
    """
    root = Tk()
    root.withdraw()
    messagebox.showerror(name, text, parent=root)
    root.destroy()
    exit(1)

def ask_gui(name : str, text : str):
    """
    显示询问提示框并返回用户选择的结果（bool）
    """
    root = Tk()
    root.withdraw()
    root.update()
    ms = messagebox.askyesno(name, text, parent=root)
    root.update()
    root.destroy()
    return ms