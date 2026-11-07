import re

from .colorful_print import _clean_text, colorful_print, print
from .ptr import ptr

__all__ = ["print", "input", "split", "colorful_print", "ptr"]

old_input = input
old_print = print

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
    if isinstance(sep, list):
        if not sep:
            return [text]
        if any(not delimiter for delimiter in sep):
            raise ValueError("empty separator")
        pattern = "|".join(re.escape(delimiter) for delimiter in sorted(sep, key=len, reverse=True))
        return re.split(pattern, text, maxsplit=0 if maxsplit < 0 else maxsplit)
    return text.split(sep, maxsplit)

if __name__ == "__main__":
    print(f"Offensive words test: {chr(21351) + chr(27133)}",   block_offen_words=True)
    print('remove-url test: https://example.com/',              rm_url=True)
    print('remove-number test: 123456',                         rm_number=True)
    colorful_print("Colorful print test", {(0, 7): "31", (8, 13): "32", (14, 18): "34"})
    p = ptr(10)
    print(f'Ptr test: {p}')