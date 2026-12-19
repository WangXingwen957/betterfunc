import importlib
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch


with patch("shutil.which", return_value="g++"), patch("subprocess.run"):
    cpp_module = importlib.import_module("betterfunc.cpp")


class CppTests(unittest.TestCase):
    def test_cpp_compilation_directory_is_in_system_temp(self):
        expected_dir = os.path.join(
            tempfile.gettempdir(), "betterfunc", "config", "cpp-compilation"
        )

        self.assertEqual(cpp_module.cpp_compilation_dir, expected_dir)
        self.assertTrue(os.path.isdir(expected_dir))

    def test_run_complete_uses_temporary_directory(self):
        with patch.object(cpp_module.subprocess, "run") as run:
            cpp_module.run_complete("int main() {}")

        compile_args = run.call_args_list[0].args[0]
        source_path = compile_args[1]
        executable_path = compile_args[3]
        expected_dir = os.path.join(
            os.path.dirname(cpp_module.__file__), "config", "cpp-compilation"
        )

        self.assertNotEqual(os.path.dirname(source_path), expected_dir)
        self.assertEqual(os.path.dirname(source_path), os.path.dirname(executable_path))
        self.assertFalse(os.path.exists(source_path))
        self.assertFalse(os.path.exists(executable_path))


if __name__ == "__main__":
    unittest.main()
