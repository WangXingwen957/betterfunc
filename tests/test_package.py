import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import betterfunc
import betterfunc.betterfunc as betterfunc_module


class PackageTests(unittest.TestCase):
    def test_import_has_no_output(self):
        result = subprocess.run(
            [sys.executable, "-c", "import betterfunc"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_public_exports(self):
        self.assertEqual(
            betterfunc.__all__,
            ["print", "input", "split", "colorful_print", "ptr"],
        )
        self.assertFalse(hasattr(betterfunc, "ctypes"))

    def test_print_applies_text_cleanup(self):
        output = io.StringIO()
        with redirect_stdout(output):
            betterfunc.print(
                "link https://example.com id 123",
                rm_url=True,
                rm_number=True,
                block_offen_words=False,
            )
        self.assertEqual(output.getvalue(), "link https://******.com/ id ######\n")

    def test_input_applies_cleanup_to_prompt_and_response(self):
        output = io.StringIO()
        with patch.object(betterfunc_module, "old_input", return_value=" answer 123 "):
            with redirect_stdout(output):
                answer = betterfunc.input(
                    " question 123 ",
                    clean_extra_space=True,
                    rm_number=True,
                    block_offen_words=False,
                )
        self.assertEqual(output.getvalue(), "question ######")
        self.assertEqual(answer, "answer ######")


if __name__ == "__main__":
    unittest.main()
