import base64
import ctypes
import os
import re
from ctypes import wintypes
from typing import Any

from .ptr import ptr

__all__ = ["print", "input", "split", "colorful_print", "ptr"]

old_input = input
old_print = print

def _enable_windows_ansi():
    if os.name != 'nt': return True
    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    STD_OUTPUT_HANDLE = wintypes.DWORD(-11)
    ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
    h_stdout = kernel32.GetStdHandle(STD_OUTPUT_HANDLE)
    if h_stdout == ctypes.c_void_p(-1):
        return False
    mode = wintypes.DWORD()
    if not kernel32.GetConsoleMode(h_stdout, ctypes.byref(mode)):
        return False
    new_mode = mode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING
    return bool(kernel32.SetConsoleMode(h_stdout, new_mode))

def _get_offensive_words() -> list[str]:
    b64_data = "MjI1fDI0MHwyMjJ8MjMwLDIzOHwyMjd8MjI4fDIzOSwyMjF8MjI4fDIzOXwyMjJ8MjI3LDIyMHwyMzh8MjM4fDIyN3wyMzR8MjMxfDIyNCwyMjN8MjI4fDIyMnwyMzAsMjM1fDI0MHwyMzh8MjM4fDI0NCwyMjJ8MjQwfDIzM3wyMzksMjI1fDIyMHwyMjYsMjMzfDIyOHwyMjZ8MjI2fDIyNHwyMzcsMjM4fDIzMXwyNDB8MjM5LDI0MnwyMjd8MjM0fDIzN3wyMjQsMjA0NDN8MjMwNDMsMjE0NzR8MjcyNTYsMjUyMjh8MjU5MjgsMjUyMjh8MzM3MzIsMjA3OTB8MzcwNDcsMjMwNDN8MzA0NjMsMjA3OTB8MzcwNDd8MjAxMTl8MzUzMjIsMjAxNzF8MjM0OTksMzcxNTB8MjAxMzN8MzcwNDc="
    cipher_str = base64.b64decode(b64_data).decode("utf-8")
    result = []
    max_unicode = 0x10FFFF
    for block in cipher_str.split(","):
        num_strs = block.split("|")
        word_buf = []
        for s in num_strs:
            s = s.strip()
            if not s:
                continue
            num = int(s)
            raw_code = num - 123
            if 0 <= raw_code <= max_unicode:
                word_buf.append(chr(raw_code))
        result.append("".join(word_buf))
    return result

_offen_words = _get_offensive_words()

def _clean_text(text: str, clean_extra_space: bool = False,
    limit_text_length: int = -1,
    rm_url: bool = False,
    block_offen_words: bool = False,
    rm_number: bool = False,
    ) -> str:
    if clean_extra_space:
        text = re.sub(r"\s+", " ", text).strip()
    if limit_text_length > 0:
        text = text[:limit_text_length]
    if rm_url:
        pattern = r"http[s]?://\S+"
        text = re.sub(pattern, "https://******.com/", text)
    if block_offen_words:
        for word in _offen_words:
            if word in text:
                text = text.replace(word, "****")
    if rm_number:
        text = re.sub(r"\d+", "######", text)
    return text

def print(
        *args: Any, sep: str = "", end: str = "\n",
        file: Any = None, flush: bool = True,
        block_offen_words: bool = True, limit_text_length: int = -1,
        clean_extra_space: bool = False, rm_url: bool = False,
        rm_number: bool = False) -> None:
    """
    更好的输出
    *args: 输出的内容
    sep: 分隔符，默认为空字符串
    end: 结束符，默认为换行符
    file: 输出的文件对象，默认为sys.stdout
    flush: 是否立即刷新输出缓冲区，默认为True
    block_offen_words: 是否屏蔽敏感词，默认为True
    limit_text_length: 限制输出文本的长度，默认为-1表示不限制
    clean_extra_space: 是否清理多余的空格，默认为False
    rm_url: 是否移除URL，默认为False
    rm_number: 是否移除数字，默认为False
    """
    text = sep.join(str(arg) for arg in args)
    text = _clean_text(text,
        clean_extra_space=clean_extra_space,
        limit_text_length=limit_text_length,
        rm_url=rm_url,
        block_offen_words=block_offen_words,
        rm_number=rm_number)
    old_print(text, sep=sep, end=end, file=file, flush=flush)

def input(prompt: str = "", block_offen_words: bool = True,
          clean_extra_space: bool = False,
          limit_text_length: int = -1,
          rm_url: bool = False,
          rm_number: bool = False) -> str:
    print(_clean_text(
        prompt,
        clean_extra_space=clean_extra_space,
        limit_text_length=limit_text_length,
        rm_url=rm_url,
        block_offen_words=block_offen_words,
        rm_number=rm_number,
    ), end='', flush=True)
    text = old_input()
    text = _clean_text(text,
        clean_extra_space=clean_extra_space,
        limit_text_length=limit_text_length,
        rm_url=rm_url,
        block_offen_words=block_offen_words,
        rm_number=rm_number)
    return text

def split(text: str, sep: str | list[str] | None = " ", maxsplit: int = -1) -> list[str]:
    if type(sep) is list:
        return re.split(rf'[{"".join(sep)}]', text)
    return text.split(sep, maxsplit)

def colorful_print(text: str, color: dict[tuple[int, int], str], *other_values):
    """
    打印带有颜色的文本
    color书写规范：
    {
        ( 需要上色的字符串首字符索引, 需要上色的字符串尾字母索引 ) : "ASCII颜色码",
        ...
    }
    例如：
    {(0, 3) : "31"} ## 0-3的字符为红色
    {(4, 7) : "32"} ## 4-7的字符为绿色
    （ 索引顾头顾尾 ）
    """
    _enable_windows_ansi()
    RESET = "\033[0m"
    rules = sorted(color.items(), key=lambda x: x[0][0])
    output = []
    last_pos = 0
    for (start, end), color_code in rules:
        if start < 0: # noqa: PLR1730
            start = 0
        if end >= len(text):
            end = len(text) - 1
        if start > last_pos:
            output.append(text[last_pos:start])
        seg = text[start : end + 1] 
        output.append(f"\033[{color_code}m{seg}{RESET}")
        last_pos = end + 1
    if last_pos < len(text):
        output.append(text[last_pos:])
    print("".join(output))


if __name__ == "__main__":
    print(f"Offensive words test: {chr(21351) + chr(27133)}",   block_offen_words=True)
    print('remove-url test: https://example.com/',              rm_url=True)
    print('remove-number test: 123456',                         rm_number=True)
    colorful_print("Colorful print test", {(0, 7): "31", (8, 13): "32", (14, 18): "34"})
    p = ptr(10)
    print(f'Ptr test: {p}')