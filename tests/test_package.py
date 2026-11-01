import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import betterfunc
import betterfunc.betterfunc as betterfunc_module
import betterfunc.log as log_module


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

    def test_split_list_of_delimiters_honors_maxsplit(self):
        self.assertEqual(
            betterfunc.split("a,b;c", [",", ";"], maxsplit=1),
            ["a", "b;c"],
        )

    def test_split_list_supports_multi_character_delimiters(self):
        self.assertEqual(
            betterfunc.split("a||b::c", ["||", "::"]),
            ["a", "b", "c"],
        )

    def test_split_list_rejects_empty_delimiter(self):
        with self.assertRaises(ValueError):
            betterfunc.split("abc", [""])

    def test_text_length_limit_applies_after_cleanup(self):
        output = io.StringIO()
        with redirect_stdout(output):
            betterfunc.print(
                "123",
                limit_text_length=2,
                rm_number=True,
                block_offen_words=False,
            )
        self.assertEqual(output.getvalue(), "##\n")

    def test_failed_set_file_does_not_change_logging_state(self):
        previous_file, previous_path = log_module.file, log_module.pathf
        previous_cwd = os.getcwd()
        try:
            with tempfile.TemporaryDirectory() as directory:
                os.chdir(directory)
                log_module.file = False
                log_module.pathf = "previous.log"
                with self.assertRaises(FileNotFoundError):
                    log_module.set_file("missing.log")
                self.assertFalse(log_module.file)
                self.assertEqual(log_module.pathf, "previous.log")
                with redirect_stdout(io.StringIO()):
                    log_module.print("still writes to stdout")
                self.assertFalse(os.path.exists("NoFile"))
                os.chdir(previous_cwd)
        finally:
            os.chdir(previous_cwd)
            log_module.file, log_module.pathf = previous_file, previous_path


if __name__ == "__main__":
    unittest.main()
