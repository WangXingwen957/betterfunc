import os
import shutil
import subprocess
import tempfile

if not os.path.exists(os.path.join(os.path.dirname(__file__), 'config', 'cpp-compilation')):
    os.makedirs(os.path.join(os.path.dirname(__file__), 'config', 'cpp-compilation'))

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
        return None
    return gpp_path


path_to_gpp = find_gpp()
if path_to_gpp is None:
    raise FileNotFoundError('未找到g++编译器')


def run_complete(source_code: str):
    """
    运行完整C++程序
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        cpp_path = os.path.join(temp_dir, "complete.cpp")
        exe_path = os.path.join(temp_dir, "complete.exe")
        with open(cpp_path, "w") as f:
            f.write(source_code)
        subprocess.run(
            [path_to_gpp, cpp_path, "-o", exe_path],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        )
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
    run_complete(template)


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
