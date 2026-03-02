#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
抖音视频三件套收集系统 - Web界面
符合00后审美的现代化界面
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import asyncio
import os
import sys
from datetime import datetime
from pathlib import Path

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from quick_collect import DouyinCollector, Config

app = Flask(__name__)
CORS(app)

# 全局任务状态
tasks = {}


@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/api/collect', methods=['POST'])
def collect():
    """收集视频接口"""
    data = request.json
    url = data.get('url', '').strip()
    enable_transcript = data.get('enable_transcript', True)  # 默认开启语音转写

    if not url:
        return jsonify({'success': False, 'error': '请输入抖音链接'}), 400

    # 生成任务ID
    task_id = f"task_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    # 初始化任务状态
    tasks[task_id] = {
        'status': 'pending',
        'progress': 0,
        'message': '任务已创建',
        'result': None,
        'error': None
    }

    # 异步执行收集任务
    def run_collect():
        try:
            tasks[task_id]['status'] = 'running'
            tasks[task_id]['message'] = '正在解析视频信息...'

            # 修改Config的转录设置
            Config.ENABLE_TRANSCRIPT = enable_transcript

            # 创建收集器并执行
            collector = DouyinCollector()
            result = collector.collect(url)

            if result:
                tasks[task_id]['status'] = 'completed'
                tasks[task_id]['progress'] = 100
                tasks[task_id]['message'] = '收集完成！'
                tasks[task_id]['result'] = {
                    'title': result['title'],
                    'author': result['author'],
                    'video_path': result['video_path'],
                    'audio_path': result['audio_path'],
                    'text_path': result['text_path'],
                    'video_size_mb': result['video_size_mb'],
                    'has_transcript': result.get('has_transcript', False)
                }
            else:
                tasks[task_id]['status'] = 'failed'
                tasks[task_id]['error'] = '收集失败，请检查链接是否正确'

        except Exception as e:
            tasks[task_id]['status'] = 'failed'
            tasks[task_id]['error'] = str(e)

    # 在后台线程中执行
    import threading
    thread = threading.Thread(target=run_collect)
    thread.daemon = True
    thread.start()

    return jsonify({'success': True, 'task_id': task_id})


@app.route('/api/task/<task_id>', methods=['GET'])
def get_task_status(task_id):
    """获取任务状态"""
    task = tasks.get(task_id)
    if not task:
        return jsonify({'success': False, 'error': '任务不存在'}), 404

    return jsonify({
        'success': True,
        'task': task
    })


@app.route('/api/assets', methods=['GET'])
def get_assets():
    """获取已收集的资产列表"""
    try:
        assets_dir = Path(Config.OUTPUT_DIR)
        video_dir = assets_dir / 'video'

        assets = []
        if video_dir.exists():
            for video_file in video_dir.glob('*.mp4'):
                # 获取文件信息
                stat = video_file.stat()
                size_mb = round(stat.st_size / (1024 * 1024), 2)

                # 检查对应的音频和文案文件
                base_name = video_file.stem
                audio_path = assets_dir / 'audio' / f'{base_name}.mp3'
                text_path = assets_dir / 'text' / f'{base_name}.txt'

                # 读取文案文件获取标题
                title = base_name
                author = '未知作者'
                transcript_length = 0

                if text_path.exists():
                    try:
                        with open(text_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                            # 简单解析获取标题和作者
                            for line in content.split('\n'):
                                if '标题' in line and not line.startswith('═'):
                                    title = line.split('标题')[-1].strip()
                                elif '作者' in line and not line.startswith('═'):
                                    author = line.split('作者')[-1].strip()
                                elif '转写字数' in line or '字' in line:
                                    # 尝试获取字数
                                    pass

                            # 计算转写字数（粗略估计）
                            transcript_start = content.find('视频文案（语音转写）')
                            if transcript_start > 0:
                                transcript_section = content[transcript_start:]
                                transcript_end = transcript_section.find('═')
                                if transcript_end > 0:
                                    transcript_text = transcript_section[:transcript_end]
                                    transcript_length = len(transcript_text.replace('─', '').strip())
                    except:
                        pass

                assets.append({
                    'title': title,
                    'author': author,
                    'base_name': base_name,
                    'video_size_mb': size_mb,
                    'has_audio': audio_path.exists(),
                    'has_text': text_path.exists(),
                    'transcript_length': transcript_length,
                    'created_time': datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d %H:%M')
                })

        # 按创建时间倒序排列
        assets.sort(key=lambda x: x['created_time'], reverse=True)

        return jsonify({'success': True, 'assets': assets})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/assets/video/<filename>')
def serve_video(filename):
    """提供视频文件"""
    return send_from_directory(
        Path(Config.OUTPUT_DIR) / 'video',
        filename,
        mimetype='video/mp4'
    )


@app.route('/assets/audio/<filename>')
def serve_audio(filename):
    """提供音频文件"""
    return send_from_directory(
        Path(Config.OUTPUT_DIR) / 'audio',
        filename,
        mimetype='audio/mpeg'
    )


@app.route('/assets/text/<filename>')
def serve_text(filename):
    """提供文本文件"""
    return send_from_directory(
        Path(Config.OUTPUT_DIR) / 'text',
        filename,
        mimetype='text/plain'
    )


@app.route('/api/open-folder', methods=['POST'])
def open_folder():
    """打开输出文件夹"""
    import subprocess
    import platform

    output_dir = Path(Config.OUTPUT_DIR).absolute()

    try:
        if platform.system() == 'Windows':
            subprocess.run(['explorer', str(output_dir)])
        elif platform.system() == 'Darwin':
            subprocess.run(['open', str(output_dir)])
        else:
            subprocess.run(['xdg-open', str(output_dir)])
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


if __name__ == '__main__':
    import webbrowser
    import threading
    import time

    print('''
    ╔════════════════════════════════════════════════════════════╗
    ║          抖音视频三件套收集系统 - Web界面                    ║
    ║          二次元风格 🎀                                       ║
    ╠════════════════════════════════════════════════════════════╣
    ║  正在启动...                                                ║
    ╚════════════════════════════════════════════════════════════╝
    ''')

    # 延迟打开浏览器
    def open_browser():
        time.sleep(1.5)
        webbrowser.open('http://localhost:5000')

    threading.Thread(target=open_browser, daemon=True).start()

    app.run(host='0.0.0.0', port=5000, debug=True)
