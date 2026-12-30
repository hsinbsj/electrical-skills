# -*- coding: utf-8 -*-
"""Generate a terminal-style demo GIF for electrical-skills README (accurate layout).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1360, 900
BG      = (13, 17, 23)
PANEL   = (22, 27, 34)
BORDER  = (48, 54, 61)
USER_C  = (166, 227, 161)
AI_C    = (137, 180, 250)
LOAD_C  = (249, 226, 175)
TXT_C   = (205, 214, 244)
DIM_C   = (148, 158, 182)
RED_C   = (243, 139, 168)
CYAN_C  = (148, 226, 213)

def _load_font(candidates, size):
    """按候选列表依次尝试加载字体，跨平台 fallback；全部失败则明确报错。
    Load the first available font from candidates; raise a clear error if none exists."""
    import os
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise SystemExit(
        "错误: 找不到可用中文字体，请在 make_demo_gif.py 顶部 FONT_CN/FONT_CN_BOLD/FONT_MONO 候选列表中加入本机字体路径 | "
        "Error: no CJK font found; add your local font path to FONT_CN/FONT_CN_BOLD/FONT_MONO candidates."
    )

# 中文字体候选：Windows / macOS / Linux 常见路径 | Font candidates: Windows / macOS / Linux
FONT_CN = [
    "C:/Windows/Fonts/msyh.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc",
]
FONT_CN_BOLD = [
    "C:/Windows/Fonts/msyhbd.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
]
FONT_MONO = [
    "C:/Windows/Fonts/consola.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
]

f_cn   = _load_font(FONT_CN, 40)
f_big  = _load_font(FONT_CN_BOLD, 42)
f_mid  = _load_font(FONT_CN, 34)
f_foot = _load_font(FONT_CN, 30)
f_code = _load_font(FONT_MONO, 32)

MARGIN_X = 56
LINE_H   = 64
TOP      = 132
ACC       = 14  # gap after prefix

USER_LINES = [
    ("$ you", USER_C, "星三角降压启动怎么接？S7-1200 报 I/O 访问错误，师傅退休没人会了", TXT_C),
]
LOAD_LINES = [
    ("» skills", LOAD_C, "contactor-wiring √  motor-control √  plc-vfd-troubleshooting √", LOAD_C),
]
AI_LINES = [
    ("assistant", AI_C, "按排查顺序来——先安全，再接线，后查故障：", TXT_C),
    ("  1) ", RED_C, "断电 → 挂牌上锁 → 验电（LOTO），确认无余电再动手", RED_C),
    ("  2) ", CYAN_C, "KM1 主接触器 → KM3 星接起动(5~15s) → KM2 角接，KM2/KM3 互锁", CYAN_C),
    ("  3) ", AI_C, "判据：三相阻值平衡 ≤2%｜热继：相绕组侧 0.58×In / 进线侧 1.0×In", AI_C),
    ("  4) ", TXT_C, "I/O 访问错误：访问地址未组态或模块缺失/故障，先核对组态与接线", TXT_C),
]
# chunks per AI line (mid frames per line = chunks-1)
CHUNKS = [3, 4, 4, 5, 5]
FOOTER = "每项技能内置安全红线：停电→挂牌上锁→验电；高压/配电改造须持证单位实施"

def tw(draw, text, font):
    return draw.textlength(text, font=font)

def assert_glyphs():
    """渲染前检查：所有出现在画面里的字符在对应字体中都有字形（防止方框/豆腐块）。
    Fail fast if any rendered character lacks a glyph (prevents tofu boxes in the GIF)."""
    tofu = f_big.getmask("\uE000")
    tofu_b = bytes(tofu)
    texts = [t for _, _, t, _ in USER_LINES + AI_LINES] + [t for _, _, t, _ in LOAD_LINES] + [FOOTER]
    for font in (f_big, f_mid, f_foot):
        for s in texts:
            for ch in s:
                if ch.isspace():
                    continue
                m = font.getmask(ch)
                if m.size == tofu.size and bytes(m) == tofu_b:
                    raise SystemExit("缺字形(missing glyph): %r in %s — text: %s" % (ch, font.getname(), s))

def draw_base(d):
    d.rectangle([0, 0, W, H], fill=BG)
    d.rectangle([0, 0, W, 88], fill=PANEL)
    d.line([(0, 88), (W, 88)], fill=BORDER, width=2)
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        cx = 46 + i * 46
        d.ellipse([cx - 15, 44 - 15, cx + 15, 44 + 15], fill=col)
    d.text((190, 16), "electrical-skills · demo", font=f_code, fill=DIM_C)
    d.text((190, 54), "claude-code / codex / cursor — offline agent skills", font=f_code, fill=(88, 99, 120))

def render_lines(d, entries, base_y, cursor_idx=-1):
    y = base_y
    for i, (pfx, pfc, body, bdc) in enumerate(entries):
        x = MARGIN_X
        if pfx:
            d.text((x, y + 2), pfx, font=f_big, fill=pfc)
            x += tw(d, pfx, f_big) + ACC
        if body:
            assert x + tw(d, body, f_mid) + 30 <= W - MARGIN_X, ("text overflow", body, x + tw(d, body, f_mid))
            d.text((x, y + 10), body, font=f_mid, fill=bdc if bdc else TXT_C)
        if i == cursor_idx:
            xc = x + tw(d, body, f_mid) + 12
            d.rectangle([xc, y + 12, xc + 18, y + LINE_H - 6], fill=TXT_C)
        y += LINE_H
    return y

def build_frame(entries, base_y, cursor_idx=-1, footer=None, footer_c=None):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_base(d)
    render_lines(d, entries, base_y, cursor_idx)
    if footer:
        y0, y1 = H - 126, H - 68
        d.rectangle([MARGIN_X, y0, W - MARGIN_X, y1], outline=footer_c or RED_C, width=3)
        fw = tw(d, footer, f_foot)
        assert fw <= (W - 2 * MARGIN_X) - 32, ("footer overflow", fw)
        bb = d.textbbox((0, 0), footer, font=f_foot)
        ty = y0 + ((y1 - y0) - (bb[3] - bb[1])) // 2 - bb[1]
        d.text((MARGIN_X + 16, ty), footer, font=f_foot, fill=footer_c or RED_C)
    return img

def partial(text, k, n):
    if k >= n:
        return text
    step = max(1, math.ceil(len(text) / n))
    return text[: k * step]

def user_partial(k, n):
    return partial(USER_LINES[0][2], k, n)

def load_partial(k, n):
    return partial(LOAD_LINES[0][2], k, n)

assert_glyphs()
frames = []

# stage 1: user typing (6 steps) + hold
for k in range(1, 7):
    u = user_partial(k, 6)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_base(d)
    render_lines(d, [(USER_LINES[0][0], USER_LINES[0][1], u, USER_LINES[0][3])], TOP, cursor_idx=0)
    frames.append(img)
for _ in range(3):
    frames.append(build_frame([USER_LINES[0]], TOP))

# stage 2: skill loading (5 steps) + hold
for k in range(1, 6):
    u = load_partial(k, 5)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_base(d)
    render_lines(d, [USER_LINES[0]], TOP)
    render_lines(d, [(LOAD_LINES[0][0], LOAD_LINES[0][1], u, LOAD_LINES[0][3])], TOP + LINE_H, cursor_idx=0)
    frames.append(img)
for _ in range(3):
    frames.append(build_frame([USER_LINES[0], LOAD_LINES[0]], TOP))

# stage 3: AI replies line by line
current = [USER_LINES[0], LOAD_LINES[0]]
for i, (pfx, pfc, body, bdc) in enumerate(AI_LINES):
    n = CHUNKS[i]
    for k in range(1, n + 1):
        u = partial(body, k, n) if body else body
        entries = current + [(pfx, pfc, u, bdc)]
        img = build_frame(entries, TOP, cursor_idx=len(current))
        frames.append(img)
    current.append((pfx, pfc, body, bdc))
    frames.append(build_frame(current, TOP))

# full answer hold
for _ in range(12):
    frames.append(build_frame(current, TOP))

# safety footer pulse
for i in range(4):
    frames.append(build_frame(current, TOP, footer=FOOTER, footer_c=RED_C if i % 2 else DIM_C))

# durations: typing 130ms, holds 220ms, ai-ish 150ms, footer 260ms
durations = []
# stage1: 6 typing + 3 hold
durations += [130] * 6 + [220] * 3
# stage2: 5 typing + 3 hold
durations += [130] * 5 + [220] * 3
# ai lines: 5 lines * (chunks + 1 final) frames
for c in CHUNKS:
    durations += [150] * (c + 1)
# hold + footer
durations += [320] * 12 + [300] * 4
assert len(durations) == len(frames), (len(durations), len(frames))

out = "assets/demo.gif"
# palette-optimize: quantize every frame to 128 colors to shrink size
frames[0].save(out, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True)
print("frames:", len(frames), "saved:", out)
import os
print("bytes:", os.path.getsize(out))