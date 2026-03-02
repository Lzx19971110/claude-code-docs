#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
抖音素材采集器 - 打包脚本
使用 PyInstaller 将应用打包为独立 exe
"""

import os
import sys
import subprocess
import shutil

# 配置
APP_NAME = "抖音素材采集器"
MAIN_SCRIPT = "desktop_app.py"
ICON_FILE = "resources/icon.ico"  # 应用图标

# 需要包含的数据文件
DATA_FILES = [
    ('templates', 'templates'),
    ('static', 'static'),
    ('resources', 'resources'),
]

# 需要隐藏导入的模块
HIDDEN_IMPORTS = [
    'flask',
    'flask_cors',
    'whisper',
    'playwright',
    'playwright.sync_api',
    'webview',
    'requests',
    'yaml',
]

# 需要排除的模块
EXCLUDE_MODULES = [
    'matplotlib',
    'tkinter',
    'unittest',
    'pytest',
    'jupyter',
    'notebook',
    'IPython',
]


def check_dependencies():
    """检查打包依赖"""
    print("检查依赖...")

    try:
        import PyInstaller
        print("  ✅ PyInstaller 已安装")
    except ImportError:
        print("  ❌ 需要安装 PyInstaller: pip install pyinstaller")
        return False

    return True


def build_exe():
    """构建 exe"""
    print(f"\n构建 {APP_NAME}...")

    # 构建 PyInstaller 命令
    cmd = [
        'pyinstaller',
        '--onefile',           # 单文件模式
        '--windowed',          # 无控制台窗口
        '--name', APP_NAME,    # 应用名称
        '--clean',             # 清理临时文件
    ]

    # 添加图标
    if ICON_FILE and os.path.exists(ICON_FILE):
        cmd.extend(['--icon', ICON_FILE])

    # 添加数据文件
    for src, dst in DATA_FILES:
        if os.path.exists(src):
            cmd.extend(['--add-data', f'{src};{dst}'])

    # 添加隐藏导入
    for module in HIDDEN_IMPORTS:
        cmd.extend(['--hidden-import', module])

    # 排除模块
    for module in EXCLUDE_MODULES:
        cmd.extend(['--exclude-module', module])

    # 主脚本
    cmd.append(MAIN_SCRIPT)

    print(f"执行命令: {' '.join(cmd)}")

    # 执行打包
    result = subprocess.run(cmd)

    if result.returncode == 0:
        print(f"\n✅ 构建成功!")
        print(f"   输出文件: dist/{APP_NAME}.exe")

        # 复制 assets 文件夹到 dist
        if os.path.exists('assets'):
            shutil.copytree('assets', f'dist/assets', dirs_exist_ok=True)
            print(f"   已复制 assets 文件夹")
    else:
        print(f"\n❌ 构建失败")
        return False

    return True


def create_dist_package():
    """创建分发包"""
    print("\n创建分发包...")

    dist_dir = 'dist'
    package_dir = f'dist/{APP_NAME}_package'

    if os.path.exists(package_dir):
        shutil.rmtree(package_dir)

    os.makedirs(package_dir)

    # 复制 exe
    exe_file = f'{dist_dir}/{APP_NAME}.exe'
    if os.path.exists(exe_file):
        shutil.copy(exe_file, package_dir)

    # 复制 assets
    if os.path.exists('assets'):
        shutil.copytree('assets', f'{package_dir}/assets')

    # 创建使用说明
    readme = f"""# {APP_NAME}

## 使用方法

1. 双击运行 `{APP_NAME}.exe`
2. 粘贴抖音分享链接
3. 点击"获取素材"
4. 等待处理完成，文件保存在 `assets` 文件夹

## 输出文件

- 视频: `assets/video/*.mp4`
- 音频: `assets/audio/*.mp3`
- 文案: `assets/text/*.txt`

## 首次运行

首次运行时会自动下载 Whisper 模型（约 150MB），请耐心等待。

## 系统要求

- Windows 10/11
- 无需安装 Python

---
版本: 1.0
"""

    with open(f'{package_dir}/README.md', 'w', encoding='utf-8') as f:
        f.write(readme)

    print(f"✅ 分发包已创建: {package_dir}")


if __name__ == '__main__':
    print("=" * 50)
    print(f"  {APP_NAME} - 打包工具")
    print("=" * 50)

    if not check_dependencies():
        sys.exit(1)

    if build_exe():
        create_dist_package()
