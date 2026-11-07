import ctypes
import sys
from ctypes import wintypes


def _enable_windows_ansi():
    if sys.platform != "win32":
        if sys.platform == "darwin":
            print('当前不是Windows系统，colorful_print功能在Mac旧终端不可用')
        return True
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