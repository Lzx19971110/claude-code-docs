#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
抖音视频快速收集器 - 成功版本
从分享页面提取视频URL，不需要Cookie
单次运行生成完整三件套：视频 + 音频 + 文案
"""

import os
import sys
import re
import time
import requests
import subprocess
from datetime import datetime
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False


# ==================== 配置 ====================
class Config:
    OUTPUT_DIR = Path("assets")
    AUDIO_QUALITY = "192k"
    FFMPEG_PATH = None

    @classmethod
    def setup(cls):
        cls.OUTPUT_DIR.mkdir(exist_ok=True)
        (cls.OUTPUT_DIR / "video").mkdir(exist_ok=True)
        (cls.OUTPUT_DIR / "audio").mkdir(exist_ok=True)
        (cls.OUTPUT_DIR / "text").mkdir(exist_ok=True)
        cls.FFMPEG_PATH = cls._find_ffmpeg()

    @staticmethod
    def _find_ffmpeg():
        path = shutil.which('ffmpeg') if 'shutil' in dir() else None
        if path:
            return path
        win_path = r"C:\Users\zexian_LEE\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin\ffmpeg.exe"
        return win_path if os.path.exists(win_path) else 'ffmpeg'


import shutil


# ==================== 抖音解析器 ====================
class DouyinParser:
    """从分享页面提取视频信息（不需要Cookie）"""

    @staticmethod
    def extract_url(user_input):
        """从用户输入中提取抖音链接"""
        if not user_input:
            return None

        patterns = [
            r'https://v\.douyin\.com/[a-zA-Z0-9/_-]+',
            r'https://www\.douyin\.com/video/\d+',
            r'https://iesdouyin\.com/share/video/\d+',
        ]

        for pattern in patterns:
            match = re.search(pattern, user_input)
            if match:
                return match.group(0).rstrip('/')

        return user_input.strip()

    def get_video_id(self, url):
        """从URL提取视频ID"""
        # 直接匹配
        match = re.search(r'video/(\d+)', url)
        if match:
            return match.group(1)

        # 短链接需要访问获取
        try:
            r = requests.get(url, allow_redirects=True, timeout=30,
                headers={'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)'})
            match = re.search(r'video/(\d+)', r.url)
            if match:
                return match.group(1)
        except:
            pass

        return None

    def parse_video(self, url):
        """从分享页面提取视频信息"""
        if not PLAYWRIGHT_AVAILABLE:
            print("⚠️  需要安装 playwright: pip install playwright && playwright install chromium")
            return None

        video_id = self.get_video_id(url)
        if not video_id:
            print("❌ 无法提取视频ID")
            return None

        share_page_url = f'https://www.iesdouyin.com/share/video/{video_id}/'

        print(f"   视频ID: {video_id}")
        print(f"   分享页面: {share_page_url}")

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1'
            )
            page = context.new_page()

            page.goto(share_page_url, wait_until='networkidle', timeout=60000)

            scripts = page.evaluate('''() => {
                const scripts = document.querySelectorAll('script');
                return Array.from(scripts).map(s => s.textContent || s.innerHTML);
            }''')

            browser.close()

            for script in scripts:
                if 'play_addr' in script and len(script) > 1000:
                    # 提取视频URL
                    play_match = re.search(r'"play_addr":\s*\{[^}]+"url_list":\s*\["([^"]+)"', script)
                    if play_match:
                        raw_url = play_match.group(1)
                        video_url = raw_url.encode('utf-8').decode('unicode_escape')

                        # 提取标题
                        title_match = re.search(r'"desc":\s*"([^"]+)"', script)
                        title = title_match.group(1) if title_match else '未知标题'

                        # 提取作者
                        author_match = re.search(r'"nickname":\s*"([^"]+)"', script)
                        author = author_match.group(1) if author_match else '未知作者'

                        return {
                            'video_url': video_url,
                            'title': title,
                            'author': author,
                            'video_id': video_id,
                            'share_url': url,
                        }

            return None


# ==================== 下载器 ====================
class VideoDownloader:
    @staticmethod
    def download(video_url, filepath):
        """下载视频"""
        headers = {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15',
            'Referer': 'https://www.iesdouyin.com/',
        }

        try:
            r = requests.get(video_url, headers=headers, stream=True, timeout=180)
            if r.status_code == 200:
                with open(filepath, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                size = os.path.getsize(filepath) / 1024 / 1024
                print(f"      ✅ 下载完成: {size:.2f}MB")
                return True
            else:
                print(f"      ❌ 下载失败: HTTP {r.status_code}")
                return False
        except Exception as e:
            print(f"      ❌ 下载失败: {e}")
            return False


# ==================== 音频提取器 ====================
class AudioExtractor:
    @staticmethod
    def extract(video_path, base_name):
        """提取音频"""
        output_path = Config.OUTPUT_DIR / "audio" / f"{base_name}.mp3"
        if not Config.FFMPEG_PATH:
            return None

        try:
            subprocess.run([
                Config.FFMPEG_PATH, '-i', str(video_path),
                '-vn', '-acodec', 'libmp3lame', '-b:a', Config.AUDIO_QUALITY,
                '-y', str(output_path)
            ], check=True, capture_output=True,
               creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)

            size = os.path.getsize(output_path) / 1024 / 1024
            print(f"      ✅ 音频: {size:.2f}MB")
            return output_path
        except Exception as e:
            print(f"      ⚠️  音频失败: {e}")
            return None


# ==================== 语音转写器 ====================
class Transcriber:
    """使用Whisper进行语音转文字"""

    @staticmethod
    def transcribe(audio_path):
        """将音频转写为文字"""
        try:
            import whisper
        except ImportError:
            print(f"      ⚠️  需要安装 whisper: pip install openai-whisper")
            return None

        print(f"      🎤 语音转写中...")

        try:
            # 使用base模型，平衡速度和准确度
            model = whisper.load_model("base")
            result = model.transcribe(
                str(audio_path),
                language="zh",
                task="transcribe",
                word_timestamps=False
            )

            full_text = result.get("text", "").strip()
            segments = result.get("segments", [])

            if full_text:
                word_count = len(full_text)
                print(f"      ✅ 转写完成: {word_count}字")
                return {
                    "full_text": full_text,
                    "segments": segments,
                    "language": result.get("language", "zh")
                }
            return None

        except Exception as e:
            print(f"      ⚠️  转写失败: {e}")
            return None


# ==================== 文案生成器 ====================
class TextGenerator:
    @staticmethod
    def generate(video_info, base_name, video_size_mb, transcript=None):
        """生成文案文件，包含语音转写内容"""

        # 构建基础信息
        content = f"""{'='*60}
【抖音视频】{video_info['title']}
{'='*60}

📌 标题
{video_info['title']}

👤 作者
{video_info['author']}

🔗 视频ID
{video_info['video_id']}

📺 文件信息
├── 视频大小: {video_size_mb:.2f}MB
└── 文件名: {base_name}.mp4

📅 收集时间
{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

"""

        # 如果有转写内容，添加到文案中
        if transcript and transcript.get("full_text"):
            content += f"""{'='*60}

📝 视频文案（语音转写）
{'─'*60}

"""
            # 添加带时间戳的段落
            if transcript.get("segments"):
                for seg in transcript["segments"]:
                    start = seg.get("start", 0)
                    end = seg.get("end", 0)
                    text = seg.get("text", "").strip()
                    if text:
                        start_min, start_sec = int(start // 60), int(start % 60)
                        end_min, end_sec = int(end // 60), int(end % 60)
                        content += f"[{start_min:02d}:{start_sec:02d} - {end_min:02d}:{end_sec:02d}] {text}\n"

            content += f"""
{'─'*60}

📄 纯文本
{transcript['full_text']}

"""
            content += f"转写字数: {len(transcript['full_text'])}字\n"

        content += f"\n{'='*60}\n"

        output_path = Config.OUTPUT_DIR / "text" / f"{base_name}.txt"
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"      ✅ 文案已保存")
            return output_path
        except Exception as e:
            print(f"      ❌ 文案失败: {e}")
            return None


# ==================== 主收集器 ====================
class DouyinCollector:
    """供Web界面和命令行使用的收集器"""

    def __init__(self):
        self.parser = DouyinParser()

    def collect(self, url):
        """收集单个视频，返回结果对象"""
        clean_url = DouyinParser.extract_url(url)
        if not clean_url:
            print("   ❌ 无法识别链接")
            return None

        Config.setup()

        print(f"\n📦 开始收集: {clean_url}")

        # 1. 解析视频
        video_info = self.parser.parse_video(clean_url)
        if not video_info:
            print("   ❌ 解析失败")
            return None

        print(f"   标题: {video_info['title'][:50]}")
        print(f"   作者: {video_info['author']}")

        # 2. 下载视频
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        safe_author = re.sub(r'[\\/*?:"<>|]', '_', video_info['author'][:20])
        base_name = f"{safe_author}_{timestamp}"
        video_path = Config.OUTPUT_DIR / "video" / f"{base_name}.mp4"

        print(f"   📥 下载中...")
        success = VideoDownloader.download(video_info['video_url'], video_path)

        if not success:
            return None

        video_size = os.path.getsize(video_path) / 1024 / 1024

        # 3. 提取音频
        audio_path = AudioExtractor.extract(video_path, base_name)

        # 4. 语音转写（如果有音频）
        transcript = None
        has_transcript = False
        if audio_path:
            transcript = Transcriber.transcribe(audio_path)
            has_transcript = transcript is not None

        # 5. 生成文案（包含转写内容）
        text_path = TextGenerator.generate(video_info, base_name, video_size, transcript)

        print(f"   ✅ 完成！")

        return {
            'title': video_info['title'],
            'author': video_info['author'],
            'base_name': base_name,
            'video_path': str(video_path),
            'audio_path': str(audio_path) if audio_path else None,
            'text_path': str(text_path) if text_path else None,
            'video_size_mb': round(video_size, 2),
            'has_transcript': has_transcript,
        }


# ==================== 命令行入口 ====================
def main():
    import argparse

    parser = argparse.ArgumentParser(
        description='抖音视频快速收集器 - 不需要Cookie',
    )
    parser.add_argument('url', nargs='?', help='抖音分享链接')
    parser.add_argument('--file', '-f', help='批量链接文件')

    args = parser.parse_args()

    urls = []
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        print(f"📄 从 {args.file} 读取了 {len(urls)} 个链接")
    elif args.url:
        urls = [args.url]
    else:
        parser.print_help()
        return

    collector = DouyinCollector()
    success_count = 0

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}]")
        result = collector.collect(url)
        if result:
            success_count += 1

    print(f"\n{'='*50}")
    print(f"完成: 成功 {success_count}/{len(urls)}")
    print(f"{'='*50}")


if __name__ == "__main__":
    main()
