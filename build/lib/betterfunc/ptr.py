import ctypes


class ptr:
    def __init__(self, var: int):
        self.var = ctypes.c_int(var)
        self.var_ptr = ctypes.pointer(self.var)

    def __str__(self):
        return f"0x{ctypes.cast(self.var_ptr, ctypes.c_void_p).value:X}"