#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
抖音素材采集器 - 桌面应用入口
使用 PyWebView 将 Flask 应用封装为桌面窗口
"""

import sys
import os
import threading
import time

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def get_resource_path(relative_path):
    """获取资源文件路径（兼容PyInstaller打包）"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


def start_flask_server():
    """启动Flask服务器"""
    from app import app
    # 关闭调试模式和重载器，避免多线程问题
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)


def check_dependencies():
    """检查依赖是否完整"""
    missing = []

    # 检查 FFmpeg
    try:
        import subprocess
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True)
        if result.returncode != 0:
            missing.append('FFmpeg')
    except:
        missing.append('FFmpeg')

    # 检查 Playwright
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        missing.append('Playwright')

    # 检查 Whisper
    try:
        import whisper
    except ImportError:
        missing.append('Whisper')

    return missing


def ensure_playwright_browsers():
    """确保 Playwright 浏览器已安装，使用系统缓存"""
    from pathlib import Path
    import os

    # 设置 Playwright 使用系统缓存目录
    playwright_cache = Path.home() / 'AppData' / 'Local' / 'ms-playwright'
    os.environ['PLAYWRIGHT_BROWSERS_PATH'] = str(playwright_cache)

    # 检查浏览器是否已安装
    chromium_exists = False
    if playwright_cache.exists():
        for item in playwright_cache.iterdir():
            if 'chromium' in item.name.lower():
                chromium_exists = True
                break

    if not chromium_exists:
        print("⚠️  未检测到浏览器组件")
        print("   请先运行一次: playwright install chromium")
        print("   或安装 Playwright 后运行本程序")
        return False

    return True


def main():
    """主入口"""
    print("=" * 50)
    print("  抖音素材采集器 v1.0")
    print("=" * 50)

    # 检查依赖
    missing = check_dependencies()
    if missing:
        print(f"⚠️  缺少依赖: {', '.join(missing)}")
        print("   请运行安装脚本进行安装")
        return

    print("✅ 依赖检查通过")

    # 确保 Playwright 浏览器已安装
    if not ensure_playwright_browsers():
        input("按回车键退出...")
        return

    # 后台启动Flask服务器
    print("🚀 启动服务...")
    server_thread = threading.Thread(target=start_flask_server, daemon=True)
    server_thread.start()

    # 等待服务器启动
    time.sleep(1)

    # 创建桌面窗口
    print("🖥️  打开窗口...")
    try:
        import webview

        window = webview.create_window(
            '抖音素材采集器',
            'http://127.0.0.1:5000',
            width=1000,
            height=700,
            resizable=True,
            min_size=(800, 600)
        )

        webview.start()

    except ImportError:
        print("❌ 需要安装 pywebview: pip install pywebview")
        # 回退到浏览器模式
        import webbrowser
        print("🌐 使用浏览器打开...")
        webbrowser.open('http://127.0.0.1:5000')

        # 保持服务器运行
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 再见！")


if __name__ == '__main__':
    main()
