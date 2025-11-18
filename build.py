#!/usr/bin/env python3
import os
import sys
import subprocess
import shutil

def check_dependencies():
    """检查系统依赖"""
    print("检查系统依赖...")
    
    # 检查 Python3
    try:
        subprocess.check_call(['python3', '--version'], stdout=subprocess.DEVNULL)
        print("✓ Python3 已安装")
    except:
        print("✗ 未找到 Python3，请安装: sudo apt install python3")
        return False
    
    # 检查 pip3
    try:
        subprocess.check_call(['pip3', '--version'], stdout=subprocess.DEVNULL)
        print("✓ pip3 已安装")
    except:
        print("正在安装 pip3...")
        try:
            subprocess.check_call(['sudo', 'apt', 'install', '-y', 'python3-pip'])
            print("✓ pip3 安装成功")
        except:
            print("✗ pip3 安装失败")
            return False
    
    return True

def install_python_deps():
    """安装 Python 依赖"""
    print("\n安装 Python 依赖...")
    
    deps = ['PyQt6', 'PyQt6-WebEngine', 'pyinstaller']
    
    for dep in deps:
        try:
            print(f"安装 {dep}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install','--break-system-packages', dep])
            print(f"✓ {dep} 安装成功")
        except subprocess.CalledProcessError:
            print(f"✗ {dep} 安装失败")
            return False
    
    return True

def install_system_deps():
    """安装系统依赖"""
    print("\n安装系统依赖...")
    
    deps = [
        'libxcb-icccm4', 'libxcb-image0', 'libxcb-keysyms1', 
        'libxcb-randr0', 'libxcb-render-util0', 'libxcb-xinerama0', 
        'libxcb-xfixes0', 'libgl1-mesa-dev', 'libegl1', 'libopengl0'
    ]
    
    try:
        subprocess.check_call(['sudo', 'apt', 'install', '-y'] + deps)
        print("✓ 系统依赖安装成功")
        return True
    except subprocess.CalledProcessError:
        print("✗ 系统依赖安装失败")
        return False

def build_app():
    """构建应用程序"""
    print("\n开始构建应用程序...")
    
    # 构建命令
    cmd = [
        'pyinstaller',
        '--name=SimpleFirefox',
        '--windowed',
        '--onefile',
        '--hidden-import=PyQt6.QtWebEngineWidgets',
        '--hidden-import=PyQt6.QtWebEngineCore',
        '--hidden-import=PyQt6.QtPrintSupport',
        '--hidden-import=PyQt6.sip',
        '--clean',  # 清理之前的构建
    ]
    
    # 添加数据文件（如果存在）
    if os.path.exists('browser_data'):
        cmd.append('--add-data=browser_data:browser_data')
    
    cmd.append('simple.py')
    
    try:
        print("执行打包命令...")
        subprocess.check_call(cmd)
        print("✓ 应用程序构建成功！")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ 应用程序构建失败: {e}")
        return False

def main():
    print("=" * 50)
    print("简易版 Firefox 浏览器构建脚本")
    print("=" * 50)
    
    # 检查依赖
    if not check_dependencies():
        sys.exit(1)
    
    # 安装系统依赖
    if not install_system_deps():
        print("警告: 系统依赖安装失败，继续尝试构建...")
    
    # 安装 Python 依赖
    if not install_python_deps():
        sys.exit(1)
    
    # 构建应用
    if build_app():
        print("\n" + "=" * 50)
        print("构建完成！")
        print("可执行文件位置: dist/SimpleFirefox")
        print("运行命令: ./dist/SimpleFirefox")
        print("=" * 50)
    else:
        print("\n构建失败！")
        sys.exit(1)

if __name__ == "__main__":
    main()