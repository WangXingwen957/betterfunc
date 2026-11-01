# betterfunc

[English](./langs/en.md)

### betterfunc 提供了增强版 Python I/O 函数，包括 `print`、`input`、`split` 和 `colorful_print`，支持清理输出或输入中的空格、网址、数字和敏感词。且附带`log`副包，用于日志记录

支持 Python 3.10 及以上版本。

## 如何下载？
```bash
pip install git+https://github.com/WangXingwen957/betterfunc.git
```

如果出现类似
```bash
git: command not found
```
请先安装 Git 命令行工具，然后重试安装。

也可以在克隆仓库后从本地安装：
```bash
python -m pip install .
```

## 如何导入？

### 导入betterfunc主包
1. 直接导入（不推荐，要先写betterfunc.才能写函数）
```python
import betterfunc
betterfunc.print('https://github.com', rm_url=True) # 使用示例
```

2. 从betterfunc导入所有函数（推荐）
```python
from betterfunc import *
print('https://github.com', rm_url=True) # 使用示例
```

3. 从betterfunc导入部分函数（备选）
```python
from betterfunc import print, colorful_print
print('https://github.com', rm_url=True) # 使用示例
```

4. 别名导入（推荐别名：bf）
```python
import betterfunc as bf
bf.print('https://github.com', rm_url=True) # 使用示例
```

### 导入betterfunc.log副包
1. 直接导入（推荐，不会与主包的函数冲突）
```python
from betterfunc import *
from betterfunc import log

print('https://github.com/', rm_url=True)
log.print('Helloworld!')
log.succs('Thanks for using!')
```

2. 全部导入（仅推荐纯日志程序使用）
```python
import betterfunc as bf
from betterfunc.log import *

bf.print('https://github.com/', rm_url=True)
print('HelloWorld!') # log.print()
```

## 如何使用？
```python
from betterfunc import *
# ↓ print()被替换为新的better函数
print # （鼠标悬停查看编辑器提示）
#---------------------------------
def print(*args: Any, sep: str = "",
end: str = "\n", file: Any = None, 
flush: bool = True,
block_offen_words: bool = True, 
limit_text_length: int = -1, 
clean_extra_space: bool = False,
rm_url: bool = False,
rm_number: bool = False) -> None:...
#---------------------------------
```

## 如何卸载？
```bash
pip uninstall betterfunc
```

## 许可证
[MIT](./LICENSE)