import os
import shutil
import subprocess
import tempfile

from .log import print as _log_print

logs: bool = True # you can change it to 'False' to close the logs

def find_gpp():
    """
    找到g++.exe路径
    """
    gpp_path = shutil.which("g++")
    if gpp_path is None:
        return None
    try:
        subprocess.run([gpp_path, "--version"],
            check=True, stdout=subprocess.PIPE
            )
    except subprocess.CalledProcessError:
        raise FileNotFoundError('未找到g++编译器')
    return gpp_path


path_to_gpp = find_gpp()
    

def _log2_print(text: str):
    if logs:
        _log_print(text)

def run_complete(source_code: str):
    """
    运行完整C++程序
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        cpp_path = os.path.join(temp_dir, "complete.cpp")
        exe_path = os.path.join(temp_dir, "complete.exe")
        _log2_print(f"正在编译C++程序，源文件路径: {cpp_path}, \n可执行文件路径: {exe_path}")
        with open(cpp_path, "w") as f:
            f.write(source_code)
        subprocess.run(
            [path_to_gpp, cpp_path, "-o", exe_path],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        )
        _log2_print(f"正在运行可执行文件: {exe_path}")
        subprocess.run([exe_path], check=True)


def run_no_framework(cmd_no_framework: str, using_namespace_std: bool = True):
    """
    补全并运行C++程序
    cmd_no_framework 不包含头文件和```int main()、return 0;```
    using_namespace_std 控制是否补全```cpp using namespace std;```
    """
    ns_line = "using namespace std;" if using_namespace_std else ""
    template = f'''
#include <bits/stdc++.h>
{ns_line}
int main() {{
\t{cmd_no_framework}
\treturn 0;
}}
'''
    _log2_print(f"正在运行补全后的C++程序:\n{template}")
    run_complete(template)

def run_file(file_path: str):
    """
    运行C++文件
    """
    with open(file_path, "r") as f:
        source_code = f.read()
    run_complete(source_code)

if __name__ == '__main__':
    run_complete('''
#include <iostream>
using namespace std;
int main() {
    cout << "C++编译器测试成功" << endl;
    return 0;
}
''')
    run_no_framework("long long x;cin >> x;if(cin.fail()) cout << \"oh no!\" << endl;else cout << \"hello world\" << endl << x << endl;")
    run_file("./test.cpp/config/test.cpp")
