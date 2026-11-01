import os
from time import strftime

from betterfunc import _enable_windows_ansi, colorful_print

file = True
pathf = 'NoFile'
_enable_windows_ansi()

def file(path: str):
    """
    设置输出内容为某文件
    """
    global file, pathf
    file = True
    pathf = (path if os.path.exists(path) else 'NoFile')
    if pathf == 'NoFile':
        raise FileNotFoundError(f'文件不存在：{path}')

def print(text : str, sep : str = ' ', flush=True):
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
    colorful_print(f'[{strftime("%Y-%m-%d %H:%M:%S")}] {text} {text}', sep, flush, color=
        {(0, 20) : '34', (21, len(text) + 21) : '31'})
    exit(1)

error('hello?')