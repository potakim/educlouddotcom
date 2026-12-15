#!/usr/bin/env python3
"""에듀클라우드 도트 그림 생성기.

assets/img/ 아래 SVG를 다시 만듭니다.
    python3 tools/pixelart.py

모든 그림은 이 스크립트가 직접 찍은 픽셀로 만든 독자 그림입니다.
"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img')

# 팔레트
INK = '#2d1b5e'
INK_D = '#140f33'
WHITE = '#ffffff'
PINK = '#ff6b9a'
PINK_L = '#ff8fb5'
PINK_P = '#ffd6e4'
PINK_C = '#ffe3ef'
YELLOW = '#ffd166'
CREAM = '#fff4c7'
CREAM_D = '#eed9a0'
SKY = '#7ee0ff'
SKY_D = '#4fb3e8'
BLUE = '#5b7cfa'
BLUE_D = '#3d56c9'
PURPLE = '#7a52c7'
PURPLE_D = '#4b2f8f'
LAV = '#efe9ff'
LAV_D = '#cdbff5'
GRASS = '#6ee07a'
GRASS_D = '#3fb35a'
DIRT = '#9a5a3a'
DIRT_D = '#7a4129'
DIRT_L = '#c27a4a'
SLATE = '#4a5a8a'
SLATE_D = '#33406a'
ORANGE = '#e8793a'
WOOD = '#c98b5a'
WOOD_D = '#a96d42'
WOOD_DD = '#7a4a2a'


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = [[None] * w for _ in range(h)]

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[y][x] = c

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def outline(self, x, y, w, h, c):
        self.rect(x, y, w, 1, c)
        self.rect(x, y + h - 1, w, 1, c)
        self.rect(x, y, 1, h, c)
        self.rect(x + w - 1, y, 1, h, c)

    def sprite(self, x, y, rows, pal):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and ch in pal:
                    self.set(x + i, y + j, pal[ch])

    def disc(self, cx, cy, r, c):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r * 0.6:
                    self.set(x, y, c)

    def paths(self):
        """색별로 가로 줄 단위 path를 만든다."""
        by = {}
        for y in range(self.h):
            row = self.px[y]
            x = 0
            while x < self.w:
                c = row[x]
                if c is None:
                    x += 1
                    continue
                s = x
                while x < self.w and row[x] == c:
                    x += 1
                by.setdefault(c, []).append(f'M{s} {y}h{x - s}v1h-{x - s}z')
        return ''.join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by.items())


def svg(cv, extra='', style='', title=''):
    t = f'<title>{title}</title>' if title else ''
    st = f'<style>{style}</style>' if style else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cv.w} {cv.h}" '
            f'shape-rendering="crispEdges" preserveAspectRatio="xMidYMid meet">{t}{st}'
            f'{cv.paths()}{extra}</svg>')


def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(data)
    print(name, len(data), 'bytes')


# ---------- 공용 소품 ----------
CLOUD_ROWS = [
    '......xxxx..........',
    '....xxxxxxxx........',
    '...xxxxxxxxxx.xxx...',
    '.xxxxxxxxxxxxxxxxxx.',
    'xxxxxxxxxxxxxxxxxxxx',
    'xxxxxxxxxxxxxxxxxxxx',
    '.ssssssssssssssssss.',
]


def cloud(cv, x, y, scale=1, body=PINK_C, shade='#f2c4dc'):
    for j, row in enumerate(CLOUD_ROWS):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            cv.rect(x + i * scale, y + j * scale, scale, scale, body if ch == 'x' else shade)


def island(cv, x, y, w, depth, step=2):
    """잔디 윗면 + 계단식으로 좁아지는 흙 바닥."""
    cv.rect(x, y, w, 2, GRASS)
    cv.rect(x, y + 2, w, 1, GRASS_D)
    left, right = x, x + w
    for d in range(depth):
        yy = y + 3 + d
        if d > 0 and d % 2 == 0:
            left += step
            right -= step
        if right - left <= 2:
            break
        col = DIRT if d % 3 else DIRT_D
        cv.rect(left, yy, right - left, 1, col)
        if d == 0:
            for xx in range(left + 2, right - 1, 5):
                cv.set(xx, yy, DIRT_L)
    # 섬 그림자(아래 떠 있는 느낌)
    return left, right


# ---------- 캐릭터 (헤드폰 쓴 구름 머리 '구르미') ----------
AVATAR = [
    '.....wwwwww.....',
    '...wwwwwwwwww...',
    '..yyyyyyyyyyyy..',
    '.yww......wwwy..',
    '.ywwwwwwwwwwwy..',
    'ppwwkwwwwwwkwwpp',
    'ppwwkwwwwwwkwwpp',
    'ppwwwwwwwwwwwwpp',
    'ppwrwwwmmwwwrwpp',
    '..wwwwwwwwwwww..',
    '...wwwwwwwwww...',
    '....bbbbbbbb....',
    '...bbbBBBBbbb...',
    '..wbbbBBBBbbbw..',
    '..wbbbbbbbbbbw..',
    '....bbb..bbb....',
    '....kk....kk....',
]
AV_PAL = {'w': WHITE, 'y': YELLOW, 'p': PINK, 'k': INK, 'r': '#ffb3c8', 'm': PINK,
          'b': BLUE, 'B': SKY}


def fix_avatar():
    # 3번째 줄 머리 위쪽 빈칸을 흰색으로 채움
    rows = list(AVATAR)
    rows[3] = '.ywwwwwwwwwwwy..'
    return rows


def avatar_svg():
    cv = Canvas(16, 17)
    cv.sprite(0, 0, fix_avatar(), AV_PAL)
    return svg(cv, title='헤드폰을 쓴 구름 머리 캐릭터')


def favicon_svg():
    cv = Canvas(16, 16)
    cv.rect(0, 0, 16, 16, INK)
    rows = [
        '................',
        '................',
        '................',
        '......wwww......',
        '....wwwwwwww....',
        '...wwwwwwwwww...',
        '.wwwwwwwwwwwwww.',
        '.wwwwwwwwwwwwww.',
        '.wwwkwwwwwwkwww.',
        '.wwwwwwppwwwwww.',
        '..wwwwwwwwwwww..',
        '................',
        '................',
    ]
    cv.sprite(0, 0, rows, {'w': WHITE, 'k': INK, 'p': PINK})
    cv.rect(2, 12, 2, 2, YELLOW)
    cv.rect(12, 12, 2, 2, YELLOW)
    cv.rect(3, 11, 1, 1, YELLOW)
    cv.rect(12, 11, 1, 1, YELLOW)
    return svg(cv)


# ---------- 대문 월드 ----------
BANDS = [(0, '#1b1440'), (14, '#22185a'), (28, '#2d1d6e'), (42, '#3d2585'),
         (54, '#57319a'), (66, '#7a43ad'), (76, '#a05bba'), (86, '#c77ac4'), (95, '#ec9dcb')]


def sky(cv, W, H):
    for i, (y0, c) in enumerate(BANDS):
        y1 = BANDS[i + 1][0] if i + 1 < len(BANDS) else H
        cv.rect(0, y0, W, y1 - y0, c)
        if i > 0:
            prev = BANDS[i - 1][1]
            for x in range(0, W, 2):
                cv.set(x + (y0 % 2), y0, prev)


def sky_svg():
    # 대문 양옆을 채우는 하늘 띠(가로 반복용). 월드 그림과 같은 띠 높이
    cv = Canvas(36, 102)
    sky(cv, 36, 102)
    for (x, y, c) in [(5, 8, YELLOW), (22, 20, WHITE), (14, 34, '#b8c4ff'), (30, 4, WHITE), (8, 46, YELLOW), (26, 56, WHITE)]:
        cv.set(x, y, c)
    return svg(cv).replace('preserveAspectRatio="xMidYMid meet"', 'preserveAspectRatio="none"')


def world_svg():
    W, H = 180, 102
    cv = Canvas(W, H)
    bands = [(0, '#1b1440'), (14, '#22185a'), (28, '#2d1d6e'), (42, '#3d2585'),
             (54, '#57319a'), (66, '#7a43ad'), (76, '#a05bba'), (86, '#c77ac4'), (95, '#ec9dcb')]
    for i, (y0, c) in enumerate(bands):
        y1 = bands[i + 1][0] if i + 1 < len(bands) else H
        cv.rect(0, y0, W, y1 - y0, c)
        if i > 0:  # 띠 경계 디더링
            prev = bands[i - 1][1]
            for x in range(0, W, 2):
                cv.set(x + (y0 % 2), y0, prev)

    # 달
    cv.disc(128, 14, 7, CREAM)
    cv.rect(124, 10, 4, 3, CREAM_D)
    cv.rect(131, 16, 3, 2, CREAM_D)
    cv.set(126, 18, CREAM_D)

    # 멀리 떠 있는 구름
    cloud(cv, 4, 36, 2)
    cloud(cv, 50, 30, 1)
    cloud(cv, 112, 38, 1)
    cloud(cv, 150, 52, 1)
    cloud(cv, 160, 70, 1, '#f6d0e6', '#e3add0')

    # 다리
    for x in range(56, 64):
        cv.set(x, 66, WOOD if x % 2 else WOOD_D)
        cv.set(x, 67, WOOD_DD)
    for x in range(120, 128):
        cv.set(x, 62, WOOD if x % 2 else WOOD_D)
        cv.set(x, 63, WOOD_DD)

    # 왼쪽 섬: 클라우드 타워
    island(cv, 10, 66, 46, 13)
    cv.rect(22, 44, 14, 22, SLATE)
    cv.rect(22, 44, 1, 22, SLATE_D)
    cv.rect(35, 44, 1, 22, SLATE_D)
    for k in range(5):
        yy = 47 + k * 4
        cv.rect(24, yy, 10, 2, INK_D)
        cv.set(25, yy, GRASS)
        cv.set(27, yy, YELLOW if k % 2 else GRASS)
    cv.rect(28, 30, 2, 8, LAV_D)
    cv.set(28, 29, PINK)
    cv.set(29, 29, PINK)
    cloud(cv, 18, 36, 1, WHITE, LAV_D)
    cv.rect(17, 40, 24, 3, WHITE)
    cv.rect(18, 43, 22, 1, LAV_D)

    # 가운데 섬: 뮤직 스튜디오
    island(cv, 60, 62, 60, 17)
    cv.rect(66, 44, 48, 18, PINK_P)
    cv.rect(66, 44, 48, 1, '#f7c0d4')
    cv.rect(62, 39, 56, 4, PINK)
    cv.rect(64, 37, 52, 2, PINK_L)
    cv.rect(66, 43, 48, 1, PINK_L)
    # 창문
    for wx in (70, 102):
        cv.rect(wx, 47, 8, 6, SKY)
        cv.rect(wx + 3, 47, 1, 6, WHITE)
        cv.rect(wx, 53, 8, 1, '#f7c0d4')
    # 문
    cv.rect(85, 50, 10, 12, PURPLE)
    cv.rect(86, 51, 8, 11, PURPLE_D)
    cv.rect(86, 51, 8, 1, PURPLE)
    cv.set(92, 56, YELLOW)
    # 스피커
    for sx in (56, 120):
        cv.rect(sx, 52, 5, 10, INK)
        cv.rect(sx + 1, 54, 3, 3, PURPLE)
        cv.rect(sx + 1, 58, 3, 3, PURPLE)
        cv.set(sx + 2, 59, INK_D)
    # 헤드폰 간판
    cv.rect(83, 25, 14, 2, YELLOW)
    cv.rect(81, 27, 2, 2, YELLOW)
    cv.rect(97, 27, 2, 2, YELLOW)
    cv.rect(80, 29, 2, 3, YELLOW)
    cv.rect(98, 29, 2, 3, YELLOW)
    cv.rect(79, 31, 4, 4, PINK)
    cv.rect(97, 31, 4, 4, PINK)
    cv.rect(88, 33, 4, 4, YELLOW)

    # 오른쪽 섬: 갤러리
    island(cv, 132, 60, 34, 11)
    cv.rect(138, 46, 26, 14, CREAM)
    cv.rect(135, 43, 32, 3, ORANGE)
    cv.rect(137, 41, 28, 2, '#f39a5c')
    cv.rect(141, 49, 8, 7, '#7fbfff')
    cv.rect(141, 53, 8, 3, GRASS)
    cv.outline(140, 48, 10, 9, INK)
    cv.rect(152, 49, 8, 7, '#ffb3c8')
    cv.rect(155, 51, 3, 3, YELLOW)
    cv.outline(151, 48, 10, 9, INK)

    # 오른쪽 아래 작은 섬: 방명록 우체통
    island(cv, 126, 82, 22, 7)
    cv.rect(134, 74, 6, 5, '#ff6b6b')
    cv.rect(136, 79, 2, 3, WOOD_DD)
    cv.rect(140, 73, 1, 4, WOOD_DD)
    cv.rect(141, 73, 2, 2, YELLOW)

    # 가운데 아래 발판(캐릭터 자리)
    cv.rect(78, 88, 24, 2, SKY)
    cv.rect(78, 90, 24, 1, SKY_D)
    cv.rect(79, 91, 22, 1, DIRT)
    cv.rect(81, 92, 18, 1, DIRT_D)
    cv.rect(84, 93, 12, 1, DIRT)
    for x in range(79, 101, 3):
        cv.set(x, 87, WHITE)

    # 반짝이는 별 / 떠다니는 음표는 애니메이션 레이어로 따로
    stars = [(10, 6), (30, 12), (44, 4), (62, 9), (74, 16), (88, 6), (104, 12), (118, 4),
             (112, 17), (138, 8), (166, 6), (174, 18), (8, 24), (56, 22), (110, 26),
             (170, 34), (40, 30), (124, 30), (20, 18), (96, 20), (160, 40), (6, 50)]
    st = []
    for i, (x, y) in enumerate(stars):
        c = YELLOW if i % 3 == 0 else (WHITE if i % 3 == 1 else '#b8c4ff')
        st.append(f'<rect class="tw tw{i % 4}" x="{x}" y="{y}" width="1" height="1" fill="{c}"/>')
    # 큰 반짝이(+자)
    for (x, y) in [(26, 22), (172, 26), (142, 30)]:
        st.append(f'<g class="tw tw2" fill="{WHITE}"><rect x="{x}" y="{y-1}" width="1" height="3"/>'
                  f'<rect x="{x-1}" y="{y}" width="3" height="1"/></g>')
    notes = []
    note = 'M2 0h3v1h-2v4h-1v1h-2v-2h2z'
    for i, (x, y, c) in enumerate([(70, 28, YELLOW), (106, 24, PINK_L), (112, 34, SKY),
                                   (52, 48, SKY), (128, 40, YELLOW)]):
        notes.append(f'<path class="nt nt{i % 3}" transform="translate({x} {y})" d="{note}" fill="{c}"/>')
    style = ('.tw{animation:tw 2.4s steps(2) infinite}.tw1{animation-delay:.6s}.tw2{animation-delay:1.2s}'
             '.tw3{animation-delay:1.8s}@keyframes tw{50%{opacity:.15}}'
             '.nt{animation:nt 3s steps(4) infinite}.nt1{animation-delay:1s}.nt2{animation-delay:2s}'
             '@keyframes nt{50%{transform:translate(var(--x),var(--y))}}'
             '@media (prefers-reduced-motion:reduce){.tw,.nt{animation:none}}')
    # 음표는 위아래로 1픽셀씩 움직이도록 개별 keyframes 대신 transform 속성 + CSS translate 사용
    notes_g = ''.join(notes)
    style = style.replace('.nt{animation:nt 3s steps(4) infinite}', '.nt{animation:bob 3s steps(2) infinite}')
    style += '@keyframes bob{50%{translate:0 -1px}}'
    style = style.replace('@keyframes nt{50%{transform:translate(var(--x),var(--y))}}', '')
    return svg(cv, ''.join(st) + notes_g, style,
               '밤하늘에 떠 있는 도트 섬들: 가운데 헤드폰 간판의 음악 스튜디오, 왼쪽 구름을 얹은 클라우드 타워, 오른쪽 갤러리와 우체통 섬')


# ---------- 미니홈 뮤직룸 ----------
def room_svg():
    W, H = 160, 84
    cv = Canvas(W, H)
    # 벽
    cv.rect(0, 0, W, 54, PINK_C)
    for y in range(3, 52, 6):
        for x in range(3 + (y // 6 % 2) * 3, W, 6):
            cv.set(x, y, '#f9c6dc')
    cv.rect(0, 52, W, 2, PINK_L)
    # 바닥
    cv.rect(0, 54, W, 30, WOOD)
    for y in range(54, 84, 5):
        cv.rect(0, y, W, 1, WOOD_D)
        off = (y // 5 % 2) * 10
        for x in range(off, W, 20):
            cv.rect(x, y, 1, 5, WOOD_D)
    # 러그
    cv.rect(58, 72, 40, 6, LAV_D)
    cv.rect(54, 73, 48, 4, LAV_D)
    cv.rect(62, 73, 32, 4, '#e1d7ff')

    # 파형 포스터
    cv.rect(10, 8, 26, 16, INK)
    hs = [3, 7, 5, 10, 6, 12, 4, 9, 11, 5, 8, 3]
    cols = [SKY, YELLOW, PINK_L]
    for i, h in enumerate(hs):
        cv.rect(12 + i * 2, 16 - h // 2, 1, h, cols[i % 3])

    # 창문(밤하늘)
    cv.rect(58, 3, 38, 20, WHITE)
    cv.rect(60, 5, 16, 16, '#3a2a80')
    cv.rect(78, 5, 16, 16, '#3a2a80')
    cv.set(63, 7, YELLOW)
    cv.set(90, 8, YELLOW)
    cv.set(70, 9, WHITE)
    cv.rect(62, 14, 10, 3, '#f6c9df')
    cv.rect(64, 13, 6, 1, '#f6c9df')
    cv.rect(80, 15, 11, 3, WHITE)
    cv.rect(82, 14, 6, 1, WHITE)
    cv.rect(80, 18, 11, 1, LAV_D)

    # 화분
    cv.rect(10, 44, 8, 10, ORANGE)
    cv.rect(10, 44, 8, 1, '#f39a5c')
    cv.disc(14, 38, 5, GRASS)
    cv.set(12, 36, GRASS_D)
    cv.set(16, 39, GRASS_D)

    # 스피커
    for sx in (24, 120):
        cv.rect(sx, 30, 9, 24, INK)
        cv.disc(sx + 4, 36, 2, PURPLE)
        cv.disc(sx + 4, 46, 3, PURPLE)
        cv.set(sx + 4, 46, INK_D)

    # 책상
    cv.rect(40, 42, 74, 3, WOOD_DD)
    cv.rect(40, 42, 74, 1, '#8f5a34')
    cv.rect(44, 45, 3, 14, WOOD_DD)
    cv.rect(107, 45, 3, 14, WOOD_DD)
    # 모니터
    cv.rect(62, 26, 26, 14, INK)
    cv.rect(64, 28, 22, 10, INK_D)
    for i, h in enumerate([3, 6, 4, 8, 5, 9, 6, 4, 7, 3]):
        cv.rect(65 + i * 2, 37 - h, 1, h, PINK if i % 2 else PINK_L)
    cv.rect(73, 40, 4, 2, INK)
    # 건반
    cv.rect(46, 38, 16, 4, INK)
    for x in range(47, 61, 2):
        cv.rect(x, 39, 1, 2, WHITE)
    # 신시사이저
    cv.rect(92, 36, 18, 6, PURPLE)
    for x in range(93, 109, 2):
        cv.rect(x, 39, 1, 3, WHITE)
    cv.set(94, 37, YELLOW)
    cv.set(98, 37, SKY)
    cv.set(102, 37, PINK)

    # 서버 랙 + 구름
    cv.rect(134, 26, 18, 28, SLATE)
    for k in range(5):
        yy = 28 + k * 5
        cv.rect(136, yy, 14, 3, SLATE_D)
        cv.set(137, yy + 1, GRASS)
        cv.set(139, yy + 1, YELLOW if k % 2 else GRASS)
    cloud(cv, 130, 16, 1, WHITE, LAV_D)
    cv.rect(132, 22, 22, 3, WHITE)
    cv.rect(133, 25, 20, 1, LAV_D)

    # 캐릭터(작게)
    cv.sprite(70, 56, fix_avatar(), AV_PAL)

    notes = []
    note = 'M2 0h3v1h-2v4h-1v1h-2v-2h2z'
    for i, (x, y, c) in enumerate([(42, 20, PINK), (50, 28, SKY), (110, 18, PURPLE), (100, 26, YELLOW)]):
        notes.append(f'<path class="nt nt{i % 3}" transform="translate({x} {y})" d="{note}" fill="{c}"/>')
    style = ('.nt{animation:bob 2.4s steps(2) infinite}.nt1{animation-delay:.8s}.nt2{animation-delay:1.6s}'
             '@keyframes bob{50%{translate:0 -1px}}'
             '@media (prefers-reduced-motion:reduce){.nt{animation:none}}')
    return svg(cv, ''.join(notes), style,
               '도트로 그린 음악 작업실: 건반과 모니터가 놓인 책상, 스피커, 구름을 얹은 서버 랙, 창밖 밤하늘')


def stamp_svg():
    # 방명록 편지 우표: 톱니 테두리 + 구름 + 음표
    cv = Canvas(14, 16)
    cv.rect(0, 0, 14, 16, WHITE)
    for x in range(0, 14, 2):
        cv.set(x, 0, None); cv.set(x, 15, None)
    for y in range(0, 16, 2):
        cv.set(0, y, None); cv.set(13, y, None)
    cv.rect(2, 2, 10, 12, SKY)
    cv.rect(4, 8, 6, 2, WHITE)
    cv.rect(5, 7, 3, 1, WHITE)
    cv.rect(3, 10, 8, 1, LAV_D)
    cv.rect(8, 3, 1, 4, PINK)
    cv.rect(9, 3, 2, 1, PINK)
    cv.rect(7, 5, 1, 2, PINK)
    cv.rect(3, 12, 8, 1, BLUE)
    return svg(cv)


if __name__ == '__main__':
    save('avatar.svg', avatar_svg())
    save('favicon.svg', favicon_svg())
    save('world.svg', world_svg())
    save('room.svg', room_svg())
    save('sky.svg', sky_svg())
    save('stamp.svg', stamp_svg())
