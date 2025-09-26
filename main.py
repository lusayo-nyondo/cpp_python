import os
import ctypes

library_file = './functions.so'

lib = ctypes.CDLL(os.path.abspath(library_file))

lib.add.argtypes = [ctypes.c_int, ctypes.c_int]
lib.add.restyle = ctypes.c_int

result = lib.add(10, 20)

print(f"Result from C++ function: {result}")


