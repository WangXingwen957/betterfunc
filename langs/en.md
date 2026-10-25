# betterfunc
[Chinese](../README.md)

### betterfunc provides enhanced Python I/O functions, including `print`, `input`, `split`, and `colorful_print`, with optional cleanup for spaces, URLs, numbers, and offensive words.

Python 3.10 or newer is required.

## How do I install it?
```bash
pip install git+https://github.com/WangXingwen957/betterfunc.git
```

If you see an error like:
```bash
git: command not found
```
Install the Git command-line tools first, then try installing again.

You can also install from a local clone:
```bash
python -m pip install .
```

## How do I import it?
1. Import the package directly (not recommended; you will need to write `betterfunc.` before each function):
```python
import betterfunc
betterfunc.print('https://github.com', rm_url=True) # Example
```

2. Import all functions from betterfunc (recommended):
```python
from betterfunc import *
print('https://github.com', rm_url=True) # Example
```

3. Import selected functions from betterfunc (alternative):
```python
from betterfunc import print, colorful_print
print('https://github.com', rm_url=True) # Example
```

## How do I use it?
```python
from betterfunc import *
# v print() is replaced with the new better function
print # (Hover over this in your editor to see the function signature)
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

## How do I uninstall it?
```bash
pip uninstall betterfunc
```

## License
[MIT](../LICENSE)