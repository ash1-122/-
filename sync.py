"""
同步脚本：扫描文件夹，自动更新网页配置
用法：python sync.py
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))

# ========== 1. 图片 → js/preset.js ==========
IMAGES_DIR = os.path.join(BASE, 'images')
SKIP_IMAGES = {'菲比思考.webp', '菲比下坠.avif'}

image_files = sorted([f for f in os.listdir(IMAGES_DIR) if f not in SKIP_IMAGES])

lines = [
    '/**',
    ' * 教主表情包预设列表（自动生成）',
    f' * 共 {len(image_files)} 张',
    ' */',
    'var PRESET_PHOTOS = [',
]
for i, f in enumerate(image_files):
    comma = ',' if i < len(image_files) - 1 else ''
    lines.append(f"    '{f}'{comma}")
lines.append('];')

with open(os.path.join(BASE, 'js', 'preset.js'), 'w', encoding='utf-8') as out:
    out.write('\n'.join(lines) + '\n')
print(f'[OK] preset.js — {len(image_files)} 张图片')

# ========== 2. 视频 → js/videos.js ==========
VIDEOS_DIR = os.path.join(BASE, 'videos2')

video_names = {
    '菲比下坠.mp4': '菲比下坠',
    '菲比下坠 2- Trim.mp4': '菲比下坠 2',
    '出场动画 - Trim.mp4': '出场动画',
    '菲比啾比语言.mp4': '菲比啾比语言',
}

video_files = sorted([f for f in os.listdir(VIDEOS_DIR) if '出场动画' not in f])
lines = [
    '/**',
    ' * 教主视频列表（自动生成）',
    f' * 共 {len(video_files)} 个',
    ' */',
    'var VIDEO_LIST = [',
]
for i, f in enumerate(video_files):
    name = video_names.get(f, f.rsplit('.', 1)[0])
    # URL encode spaces
    src = 'videos2/' + f.replace(' ', '%20')
    comma = ',' if i < len(video_files) - 1 else ''
    lines.append(f"    {{ name: '{name}', file: '{src}' }}{comma}")
lines.append('];')

with open(os.path.join(BASE, 'js', 'videos.js'), 'w', encoding='utf-8') as out:
    out.write('\n'.join(lines) + '\n')
print(f'[OK] videos.js — {len(video_files)} 个视频')

# ========== 3. 语音 → js/sounds.js ==========
SOUNDS_DIR = os.path.join(BASE, 'feibijiubi')

if os.path.isdir(SOUNDS_DIR):
    sound_files = sorted([f for f in os.listdir(SOUNDS_DIR)])
    lines = [
        '/**',
        ' * 菲比啾比语音列表（自动生成）',
        f' * 共 {len(sound_files)} 个',
        ' */',
        'var SOUND_LIST = [',
    ]
    for i, f in enumerate(sound_files):
        src = 'feibijiubi/' + f.replace(' ', '%20')
        comma = ',' if i < len(sound_files) - 1 else ''
        lines.append(f"    '{src}'{comma}")
    lines.append('];')

    with open(os.path.join(BASE, 'js', 'sounds.js'), 'w', encoding='utf-8') as out:
        out.write('\n'.join(lines) + '\n')
    print(f'[OK] sounds.js — {len(sound_files)} 个语音')
else:
    print('⚠️  feibijiubi 文件夹不存在，跳过')

print('\nSync done! Refresh page to see changes')
