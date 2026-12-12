# -*- coding: utf-8 -*-
"""B2048 底图改造：人物背景 + 按原版 CSS 坐标重绘棋盘格。
棋盘几何完全取自原仓库 index.ux：
  .game-board left4 top170 padding4  .square 44x44 margin-left4 margin-top5
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = '/home/user/Doubao/chats/38458693128937730/mdzs2048/design/raw'
OUT = os.path.join(ROOT, 'src', 'common')
W, H = 212, 520
SS = 3

# 方块真实位置（CSS: board left4 top170 padding 4/4, square 44 + margin 4/5）
# 列: 12, 60, 108, 156  → 右端 200 ；行: 179, 228, 277, 326 → 下端 370
CELL, STEP_X, STEP_Y = 44, 48, 49
COL0, ROW0 = 12, 179
# 棋盘底板：围绕格子区域四周各留 6px，保证在 212 宽屏上严格居中（6..206）
BOARD_X, BOARD_Y = COL0 - 6, ROW0 - 6                      # 6, 173
BOARD_W = CELL * 4 + (STEP_X - CELL) * 3 + 12               # 200
BOARD_H = CELL * 4 + (STEP_Y - CELL) * 3 + 12               # 203


def cover(im, w, h, zoom=1.0, oy=0.42):
    r = w / h
    sw, sh = im.size
    if sw / sh > r:
        nw = int(sh * r)
        im = im.crop(((sw - nw) // 2, 0, (sw - nw) // 2 + nw, sh))
    else:
        nh = int(sw / r)
        y = int((sh - nh) * oy)
        im = im.crop((0, y, sw, y + nh))
    return im.resize((int(w * zoom), int(h * zoom)), Image.LANCZOS)


def build(dark):
    if dark:
        src = Image.open(os.path.join(RAW, 'jAQSBkTU1u.jpg')).convert('RGB')
        src = src.crop((0, 0, src.width, int(src.height * 0.93)))
        base = (8, 18, 32)
        zoom, oy = 1.28, 0.26
        wash, wash_a = (9, 20, 36), 0.34
        board_fill = (6, 14, 26, 62)
        cell_fill = (160, 200, 235, 30)
        cell_line = (175, 212, 245, 46)
    else:
        src = Image.open(os.path.join(RAW, 'chufHgzi0g.jpg')).convert('RGB')
        base = (196, 182, 168)
        zoom, oy = 1.18, 0.28
        wash, wash_a = (198, 184, 169), 0.46
        board_fill = (245, 236, 226, 52)
        cell_fill = (255, 252, 246, 42)
        cell_line = (115, 92, 74, 58)

    im = cover(src, W, H, zoom=zoom, oy=oy).filter(ImageFilter.GaussianBlur(0.8))
    im = ImageEnhance.Color(im).enhance(1.06 if dark else 1.10)

    canvas = Image.new('RGB', (W, H), base)
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2 - (26 if dark else 16)))
    canvas = Image.blend(canvas, Image.new('RGB', (W, H), wash), wash_a)

    top = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(top)
    tc = (7, 15, 27) if dark else (190, 176, 162)
    for y in range(H):
        if y < 172:
            a = int((190 if dark else 175) * (1 - y / 172) ** 1.15)
        elif y > 396:
            a = int((150 if dark else 130) * ((y - 396) / 124) ** 1.15)
        else:
            a = 0
        td.line([(0, y), (W, y)], fill=tc + (a,))
    canvas = Image.alpha_composite(canvas.convert('RGBA'), top)

    lay = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([BOARD_X * SS, BOARD_Y * SS, (BOARD_X + BOARD_W) * SS, (BOARD_Y + BOARD_H) * SS],
                        radius=18 * SS, fill=board_fill)
    for j in range(4):
        for i in range(4):
            x = (COL0 + i * STEP_X) * SS
            y = (ROW0 + j * STEP_Y) * SS
            d.rounded_rectangle([x, y, x + CELL * SS, y + CELL * SS],
                                radius=13 * SS, fill=cell_fill,
                                outline=cell_line, width=SS)
    canvas = Image.alpha_composite(canvas, lay.resize((W, H), Image.LANCZOS))
    return canvas.convert('RGB')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    build(False).save(os.path.join(OUT, 'bg1_v9.png'))
    build(True).save(os.path.join(OUT, 'bg2_v9.png'))
    print('bg1/bg2 ok')