from betterfunc import *
import betterfunc.log as log

print("hello world https://github.com 123456",
      rm_url=True, rm_number=True)
colorful_print("hello world https://github.com 123456",
               {(0, 3) : "31", (4, 7) : "32"})
print("hello world https://github.com 123456",
      rm_url=True, rm_number=True)
log.print('Helloworld!')