"""A7 2부 (a7-prep, a7-rehearsal): screen mockups drawn as SVG. One function per slide.
Run: python tools/illus/a7_slides_b.py  -> web/public/illustrations/a7-prep-*.svg, a7-reh-*.svg
Prints badge anchors in percent (x, y) of each canvas for the `shot` badges in the part JSON.
No real logos: product names are text marks. Terminal Korean falls back to Malgun Gothic in an <img>."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from illuskit import *

SANS = "Pretendard, 'Pretendard Variable', 'Malgun Gothic', sans-serif"
DARK = "#1e1f22"
DARK2 = "#2b2d31"
DARKLINE = "#3a3d42"
TERM_TXT = "#d7dadc"
TERM_DIM = "#8b9095"
GREEN_T = "#4ad07a"
BLUE_T = "#8fd0ff"
anchors = {}
BS = chr(92)


def T(x, y, s, size=22, weight=500, fill=INK, anchor="start", mono=False):
    return text(x, y, s, size, weight, fill, anchor, MONO if mono else None)


def R(x, y, w, h, r=8, fill="#fff", stroke=None, sw=2, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st} {extra}/>'


def L(x1, y1, x2, y2, c=LINE, w=2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>'


def anchor(name, cx, cy, w=W, h=H):
    anchors[name] = (round(cx / w * 100, 1), round(cy / h * 100, 1))


def browser(x, y, w, h, url):
    """light browser window; page area starts at (x, y+62)."""
    return [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="#fff" stroke="#c9ccd1" stroke-width="2"/>',
        f'<path d="M{x + 1} {y + 62}V{y + 14}a13 13 0 0 1 13-13h{w - 28}a13 13 0 0 1 13 13V{y + 62}z" fill="#f7f8fa"/>',
        L(x + 1, y + 62, x + w - 1, y + 62, "#c9ccd1", 1),
        f'<circle cx="{x + 30}" cy="{y + 31}" r="7" fill="#ff5f57"/><circle cx="{x + 52}" cy="{y + 31}" r="7" fill="#febc2e"/><circle cx="{x + 74}" cy="{y + 31}" r="7" fill="#28c840"/>',
        R(x + 110, y + 14, w - 150, 36, 18, "#fff", "#c9ccd1", 1.5),
        T(x + 134, y + 39, url, 20, 500, MUTED, mono=True),
    ]


def toggle(x, y, on):
    if on:
        return R(x, y, 64, 34, 17, ACCENT) + f'<circle cx="{x + 47}" cy="{y + 17}" r="13" fill="#fff"/>'
    return R(x, y, 64, 34, 17, "#c9ccd1") + f'<circle cx="{x + 17}" cy="{y + 17}" r="13" fill="#fff"/>'


# ============================================================ 16 Stability signup
def stability():
    PG, CARD, BORD, TXT, MUT, PUR = "#1f1f1f", "#2a2a2a", "#454545", "#ececec", "#9a9a9a", "#7c5cff"
    b = [panel()]
    # dark browser frame
    b += [f'<rect x="4" y="4" width="1784" height="832" rx="13" fill="{PG}" stroke="#555" stroke-width="2"/>',
          f'<path d="M5 66V18a13 13 0 0 1 13-13h1756a13 13 0 0 1 13 13V66z" fill="#2d2d2d"/>',
          f'<circle cx="34" cy="35" r="7" fill="#ff5f57"/><circle cx="56" cy="35" r="7" fill="#febc2e"/><circle cx="78" cy="35" r="7" fill="#28c840"/>',
          R(114, 18, 1640, 36, 18, "#3a3a3a"), T(138, 43, "platform.stability.ai/account/keys", 20, 500, "#bdbdbd", mono=True)]
    # header
    hy = 67
    b += [L(5, hy + 72, 1787, hy + 72, BORD, 1.5)]
    b += [T(36, hy + 47, "stability.ai", 30, 800, TXT), T(206, hy + 47, "|", 30, 300, MUT), T(226, hy + 47, "platform", 28, 500, MUT)]
    for nx, n in [(880, "Pricing"), (1010, "Docs"), (1110, "Community"), (1270, "Changelog")]:
        b += [T(nx, hy + 46, n, 22, 500, MUT)]
    b += [R(1488, hy + 14, 270, 46, 23, CARD, BORD, 1.5), f'<circle cx="1514" cy="{hy + 37}" r="14" fill="#5a5a5a"/>', T(1540, hy + 45, "me@gmail.com", 21, 500, TXT)]
    # sidebar
    sy = hy + 72
    b += [L(265, sy, 265, 833, BORD, 1.5)]
    for i, n in enumerate(["Account", "API Keys", "Billing"]):
        iy = sy + 30 + i * 62
        if n == "API Keys":
            b += [R(5, iy, 4, 50, 0, PUR), T(40, iy + 34, n, 26, 800, TXT)]
        else:
            b += [T(40, iy + 34, n, 26, 500, MUT)]
    b += [L(30, sy + 30 + 3 * 62 + 4, 240, sy + 30 + 3 * 62 + 4, BORD, 1.5), T(40, sy + 30 + 3 * 62 + 46, "Logout", 26, 500, MUT)]
    # main: API Keys
    b += [T(320, 250, "API Keys", 44, 800, TXT)]
    b += [R(1480, 214, 260, 56, 28, PUR), T(1610, 250, "+  Create API Key", 24, 700, "#fff", "middle")]
    anchor("create", 1470, 214)
    b += [L(320, 330, 1740, 330, BORD, 1.5), T(340, 322, "Key", 20, 700, MUT), T(1090, 322, "Date Created", 20, 700, MUT)]
    b += [R(320, 346, 1420, 92, 10, CARD, PUR, 2.5)]
    b += [T(340, 402, "sk-0aF3kQ9xLm2Vr7TnB8Ke1Hc6Wd5Yp4ZsJgU3iOa9Nv1Xb", 22, 500, TXT, mono=True), T(1090, 402, "2026-11-25", 22, 500, TXT, mono=True)]
    # three icon buttons: copy (ringed), eye, trash
    cx = 1520
    b += [R(cx - 26, 366, 52, 52, 10, "none", PUR, 3.5), R(cx - 11, 380, 16, 20, 3, "none", TXT, 2.5), R(cx - 5, 386, 16, 20, 3, CARD, TXT, 2.5)]
    ex = 1606
    b += [f'<path d="M{ex - 15} 392 Q{ex} 374 {ex + 15} 392 Q{ex} 410 {ex - 15} 392Z" fill="none" stroke="{TXT}" stroke-width="2.5"/>', f'<circle cx="{ex}" cy="392" r="4.5" fill="{TXT}"/>']
    tx = 1690
    b += [f'<path d="M{tx - 12} 380h24M{tx - 8} 380l2 24h12l2-24M{tx - 4} 376h8" fill="none" stroke="{TXT}" stroke-width="2.5" stroke-linecap="round"/>']
    anchor("copy", cx, 362)
    # billing inset
    bx, by, bw, bh = 1000, 468, 770, 362
    b += [f'<g filter="url(#sh)"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="{PG}" stroke="#666" stroke-width="2"/></g>',
          f'<path d="M{bx + 1} {by + 46}V{by + 15}a14 14 0 0 1 14-14h{bw - 30}a14 14 0 0 1 14 14V{by + 46}z" fill="#2d2d2d"/>',
          T(bx + 22, by + 31, "platform.stability.ai/account/billing", 18, 500, "#bdbdbd", mono=True)]
    cy_ = by + 66
    b += [R(bx + 20, cy_, 430, 276, 12, CARD, BORD, 1.5), T(bx + 44, cy_ + 42, "Credits", 22, 700, MUT), T(bx + 44, cy_ + 112, "25", 68, 800, TXT),
          T(bx + 44, cy_ + 156, "Purchase credits for API usage", 20, 500, MUT)]
    b += [R(bx + 44, cy_ + 178, 200, 52, 10, PG, BORD, 1.5), T(bx + 64, cy_ + 214, "0", 24, 600, TXT, mono=True),
          R(bx + 258, cy_ + 178, 96, 52, 26, PUR), T(bx + 306, cy_ + 213, "Buy", 24, 700, "#fff", "middle"),
          T(bx + 44, cy_ + 258, "$1 = 100 credits", 19, 500, MUT)]
    anchor("credits", bx + 200, cy_ + 90)
    anchor("buy", bx + 380, cy_ + 156)
    b += [R(bx + 470, cy_, 280, 276, 12, CARD, BORD, 1.5), T(bx + 494, cy_ + 42, "Charges", 22, 700, MUT), T(bx + 494, cy_ + 100, "No charges yet.", 21, 500, TXT)]
    return b


# ============================================================ 17 Notion duplicate + connection
def notion():
    b = [panel()]
    b += browser(4, 4, 1784, 832, "notion.so")
    py = 66
    # sidebar
    b += [R(5, py, 330, 836 - py - 3, 0, "#fbfbfa"), L(335, py, 335, 833)]
    b += [R(26, py + 22, 36, 36, 9, INK), T(44, py + 49, "내", 22, 800, "#fff", "middle"), T(76, py + 49, "내 워크스페이스", 24, 700)]
    b += [T(30, py + 112, "개인 페이지", 20, 700, MUTED)]
    pages = [("에이전트 연습", False), ("7회차 1부 · PM 에이전트 실습", False), ("7회차 2부 · 리허설 시뮬레이션", True), ("대시보드", False)]
    for i, (n, hit) in enumerate(pages):
        iy = py + 130 + i * 56
        if hit:
            b += [R(16, iy, 306, 48, 8, "#fff", ACCENT, 3)]
            anchor("copied", 322, iy + 24)
        b += [T(34, iy + 32, "▫  " + n, 21, 700 if hit else 500, INK if hit else "#3d4650")]
    # top bar
    b += [L(336, py + 64, 1787, py + 64)]
    b += [T(364, py + 42, "🎬 7회차 2부 · 리허설 시뮬레이션 — 마케팅 회의", 22, 500, MUTED)]
    b += [T(1480, py + 42, "공유", 22, 600, "#3d4650"), T(1560, py + 42, "☆", 26, 500, "#3d4650"),
          R(1618, py + 8, 56, 48, 10, "#fff", ACCENT, 3), T(1646, py + 44, "···", 28, 800, ACCENT, "middle")]
    anchor("dots", 1700, py + 32)
    # body
    b += [T(420, 258, "🎬 7회차 2부 · 리허설 시뮬레이션", 52, 800), T(420, 322, "— 마케팅 회의", 52, 800)]
    b += [T(420, 384, "사용 방법", 26, 700, MUTED), R(420, 404, 520, 14, 6, "#eceef0"), R(420, 428, 460, 14, 6, "#eceef0"), T(420, 462, "담당자별 Claude가 모니터 도구로 Task DB를 지켜보다가,", 20, 500, MUTED), T(420, 490, "내 이름으로 새 일이 생기면 깨어나 자동 처리", 20, 500, MUTED)]
    b += [T(420, 544, "Task DB", 28, 800), L(420, 562, 1250, 562, "#c9ccd1", 1.5)]
    cols = [(420, "task"), (620, "유형"), (720, "담당자"), (840, "마감일"), (970, "상태"), (1090, "메모")]
    for cx, h in cols:
        b += [T(cx, 592, h, 20, 700, MUTED)]
    for i in range(3):
        b += [L(420, 608 + i * 58, 1250, 608 + i * 58, "#e5e5e5", 1.5)]
        b += [R(420, 624 + i * 58, 200 - i * 24, 16, 6, "#eceef0")]
    # menu (the "..." menu) and connection submenu
    mx, my, mw = 1390, 140, 380
    b += [f'<g filter="url(#sh)">{R(mx, my, mw, 410, 14, "#fff", "#c9ccd1", 1.5)}</g>']
    rows = [("링크 복사", False), ("페이지 잠금", False), ("텍스트 크기", False), ("연결", True), ("버전 기록", False), ("휴지통으로 이동", False)]
    for i, (n, hit) in enumerate(rows):
        iy = my + 18 + i * 62
        if hit:
            b += [R(mx + 12, iy, mw - 24, 54, 8, "#fff", ACCENT, 3)]
            b += [T(mx + 34, iy + 36, n, 24, 800, ACCENT), T(mx + mw - 44, iy + 36, "›", 28, 800, ACCENT, "middle")]
            anchor("conn", mx + 12, iy + 27)
        else:
            b += [T(mx + 34, iy + 36, n, 24, 500, "#3d4650")]
    sx, sy_, sw = 960, 280, 400
    b += [f'<g filter="url(#sh)">{R(sx, sy_, sw, 230, 14, "#fff", "#c9ccd1", 1.5)}</g>']
    b += [R(sx + 20, sy_ + 20, sw - 40, 48, 8, "#f7f8fa", "#c9ccd1", 1.5), T(sx + 38, sy_ + 52, "연결 검색…", 21, 500, MUTED)]
    b += [T(sx + 22, sy_ + 108, "내 연결", 18, 700, MUTED)]
    b += [R(sx + 14, sy_ + 124, sw - 28, 60, 8, "#fff", ACCENT, 3), R(sx + 30, sy_ + 138, 32, 32, 8, INK),
          T(sx + 46, sy_ + 162, "c", 20, 800, "#fff", "middle"), T(sx + 78, sy_ + 164, "claude", 24, 800), T(sx + sw - 34, sy_ + 164, "추가", 20, 700, ACCENT, "end")]
    anchor("claude", sx + 14, sy_ + 154)
    return b


# ============================================================ 18 unzip outside the agent folder
def folder_ico(x, y, s=1.0, c="#e8b84a"):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0 8a6 6 0 0 1 6-6h14l6 7h30a6 6 0 0 1 6 6v30a6 6 0 0 1-6 6H6a6 6 0 0 1-6-6z" fill="{c}"/>')


def file_ico(x, y, s=1.0):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M4 0h24l12 12v34a4 4 0 0 1-4 4H4a4 4 0 0 1-4-4V4a4 4 0 0 1 4-4z" fill="#fff" stroke="{LINE}" stroke-width="2.5"/>'
            f'<path transform="translate({x} {y}) scale({s})" d="M28 0v12h12" fill="none" stroke="{LINE}" stroke-width="2.5"/>')


def unzip():
    b = [panel()]
    # left: extract dialog
    dx, dy, dw, dh = 30, 140, 800, 560
    b += [f'<g filter="url(#sh)">{R(dx, dy, dw, dh, 12, "#fff", "#c9ccd1", 1.5)}</g>']
    b += [R(dx + 1, dy + 1, dw - 2, 58, 11, "#f7f8fa"), T(dx + 24, dy + 38, "압축(Zip) 폴더 풀기", 22, 700),
          T(dx + dw - 30, dy + 40, "✕", 22, 500, MUTED, "end")]
    b += [T(dx + 40, dy + 130, "파일을 다음 폴더에 압축 풀기:", 24, 600)]
    b += [R(dx + 40, dy + 160, dw - 80, 70, 10, "#fff", ACCENT, 4), T(dx + 62, dy + 206, r"C:\Users\내이름\Documents\rehearsal_shared", 24, 600, INK, mono=True)]
    anchor("path", dx + 40, dy + 195)
    b += [R(dx + dw - 190, dy + 262, 150, 52, 10, "#f7f8fa", "#c9ccd1", 1.5), T(dx + dw - 115, dy + 296, "찾아보기…", 22, 600, "#3d4650", "middle")]
    b += [R(dx + 40, dy + 280, 26, 26, 5, ACCENT), T(dx + 53, dy + 301, "✓", 20, 900, "#fff", "middle"),
          T(dx + 80, dy + 302, "완료되면 압축 푼 파일 표시", 21, 500)]
    b += [R(dx + dw - 330, dy + dh - 90, 160, 54, 10, ACCENT), T(dx + dw - 250, dy + dh - 54, "압축 풀기", 24, 800, "#fff", "middle"),
          R(dx + dw - 150, dy + dh - 90, 110, 54, 10, "#f7f8fa", "#c9ccd1", 1.5), T(dx + dw - 95, dy + dh - 54, "취소", 24, 600, "#3d4650", "middle")]
    # zip chip above dialog
    b += [file_ico(dx + 40, 34, 1.6), T(dx + 130, 82, "rehearsal_shared.zip", 28, 800, INK, mono=True),
          T(dx + 130, 114, "다운로드 폴더", 20, 500, MUTED)]
    anchor("zip", dx + 24, 74)
    # right: explorer window
    ex, ey, ew, eh = 880, 30, 880, 780
    b += [f'<g filter="url(#sh)">{R(ex, ey, ew, eh, 12, "#fff", "#c9ccd1", 1.5)}</g>']
    b += [R(ex + 1, ey + 1, ew - 2, 58, 11, "#f7f8fa"), folder_ico(ex + 20, ey + 16, 0.6), T(ex + 66, ey + 38, "문서", 22, 700)]
    b += [R(ex + 20, ey + 70, ew - 40, 44, 8, "#fff", "#c9ccd1", 1.5), T(ex + 40, ey + 100, r"내 PC  ›  Documents", 21, 500, MUTED)]
    # agent folder row (wrong)
    ry = ey + 140
    b += [R(ex + 30, ry, ew - 60, 164, 12, "#fff", RED, 3)]
    b += [folder_ico(ex + 50, ry + 18, 0.9), T(ex + 130, ry + 52, "agent", 28, 800), T(ex + 130, ry + 88, "지금 쓰는 에이전트 폴더", 21, 500, MUTED)]
    b += [folder_ico(ex + 90, ry + 106, 0.5, "#cbd0d6"), T(ex + 130, ry + 140, ".claude", 20, 600, MUTED, mono=True),
          T(ex + 250, ry + 140, "설정이 이미 들어 있는 폴더", 20, 500, MUTED)]
    b += [cross(ex + ew - 90, ry + 82, 30)]
    anchor("wrong", ex + ew - 90, ry + 82)
    # rehearsal folder row (right)
    ry2 = ry + 190
    b += [R(ex + 30, ry2, ew - 60, 430, 12, "#fff", GREEN, 3)]
    b += [folder_ico(ex + 50, ry2 + 16, 0.9), T(ex + 130, ry2 + 52, "rehearsal_shared", 28, 800), T(ex + 130, ry2 + 86, "압축을 푼 폴더", 21, 500, MUTED)]
    b += [check(ex + ew - 90, ry2 + 56, 30)]
    anchor("right", ex + ew - 90, ry2 + 56)
    kids = [("guide.md", False), ("PM", True), ("박부장", True), ("이과장", True), ("정대리", True), ("최주임", True), ("김대표", True), ("_공용", True)]
    for i, (n, f) in enumerate(kids):
        col, row = i % 4, i // 4
        kx = ex + 70 + col * 200
        ky = ry2 + 130 + row * 130
        b += [folder_ico(kx, ky, 0.7) if f else file_ico(kx + 4, ky - 2, 0.9), T(kx + 62 if f else kx + 66, ky + 34, n, 22, 700, INK)]
    anchor("tree", ex + 60, ry2 + 130)
    return b


# ============================================================ VS Code pieces (dark)
def vs_window(x, y, w, h, title="rehearsal_shared - Visual Studio Code"):
    return [f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{DARK}" stroke="{DARKLINE}" stroke-width="2"/></g>',
            f'<path d="M{x + 1} {y + 46}V{y + 15}a14 14 0 0 1 14-14h{w - 30}a14 14 0 0 1 14 14V{y + 46}z" fill="{DARK2}"/>',
            f'<circle cx="{x + 26}" cy="{y + 23}" r="7" fill="#ff5f57"/><circle cx="{x + 48}" cy="{y + 23}" r="7" fill="#febc2e"/><circle cx="{x + 70}" cy="{y + 23}" r="7" fill="#28c840"/>',
            T(x + w / 2, y + 30, title, 19, 600, "#c9ccd1", "middle")]


def explorer(x, y, w, h, root, kids, hit=None, size=21):
    out = [R(x, y, w, h, 0, "#252629"), T(x + 18, y + 34, "탐색기", 16, 700, TERM_DIM),
           T(x + 18, y + 68, "▾ " + root, size, 800, TERM_TXT)]
    for i, k in enumerate(kids):
        ky = y + 98 + i * 36
        if k == hit:
            out.append(R(x + 6, ky - 6, w - 12, 34, 5, "#094771", BLUE_T, 1.5))
        out.append(T(x + 40, ky + 20, ("▸ " if k != "guide.md" else "  ") + k, size - 1, 600 if k == hit else 500, TERM_TXT))
    return out


def term_lines(x, y, lines, size=20, lh=30):
    out = []
    for i, ln in enumerate(lines):
        if isinstance(ln, str):
            ln = (ln, TERM_TXT, 500)
        out.append(T(x, y + i * lh, ln[0], size, ln[2], ln[1], mono=True))
    return out


STAFF = ["박부장", "이과장", "정대리", "최주임", "김대표"]
KIDS = ["PM", "박부장", "이과장", "정대리", "최주임", "김대표", "_공용", "guide.md"]


# ============================================================ 20 split terminal
def split_terminal():
    b = [panel()]
    b += vs_window(4, 4, 1784, 832)
    b += [R(5, 50, 62, 784, 0, "#2b2d31")]
    for i in range(4):
        b += [R(22, 74 + i * 62, 28, 28, 6, "#5b6068")]
    b += explorer(67, 50, 330, 784, "rehearsal_shared", KIDS)
    # editor
    ex = 397
    b += [R(ex, 50, 1390, 56, 0, "#252629"), R(ex, 50, 190, 56, 0, DARK), T(ex + 24, 86, "guide.md", 21, 600, TERM_TXT)]
    b += [T(ex + 40, 164, "# 리허설 세팅 가이드", 24, 800, TERM_TXT, mono=True), T(ex + 40, 204, "1. 키 옮기기   2. 노션 연결   3. Monitor 점검", 21, 500, TERM_DIM, mono=True)]
    # terminal panel
    ty = 290
    b += [R(ex, ty, 1390, 544, 0, DARK), L(ex, ty, ex + 1390, ty, DARKLINE, 2)]
    for i, n in enumerate(["문제", "출력", "디버그 콘솔", "터미널"]):
        tx = ex + 28 + i * 130 if i < 3 else ex + 28 + 3 * 130
        b += [T(tx, ty + 38, n, 19, 800 if n == "터미널" else 500, TERM_TXT if n == "터미널" else TERM_DIM)]
    b += [R(ex + 28 + 3 * 130 - 4, ty + 46, 76, 3, 0, BLUE_T)]
    # toolbar icons (right)
    ix = ex + 1390 - 330
    b += [T(ix, ty + 38, "+", 30, 700, TERM_TXT), T(ix + 34, ty + 36, "⌄", 20, 700, TERM_DIM)]
    sx_ = ix + 92
    b += [R(sx_ - 14, ty + 8, 52, 44, 8, "none", BLUE_T, 3), R(sx_, ty + 20, 22, 20, 3, "none", TERM_TXT, 2.5), L(sx_ + 11, ty + 20, sx_ + 11, ty + 40, TERM_TXT, 2.5)]
    anchor("split", sx_ + 12, ty + 30)
    tx_ = ix + 168
    b += [f'<path d="M{tx_} {ty + 24}h24M{tx_ + 4} {ty + 24}l2 18h12l2-18M{tx_ + 8} {ty + 21}h8" fill="none" stroke="{TERM_TXT}" stroke-width="2.5" stroke-linecap="round"/>']
    anchor("trash", tx_ + 12, ty + 32)
    b += [T(ix + 232, ty + 42, "···", 24, 800, TERM_DIM), T(ix + 276, ty + 40, "✕", 20, 500, TERM_DIM)]
    # panes
    px, py, pw, ph = ex, ty + 64, 1070, 480
    half = pw // 2
    b += [L(px + half, py, px + half, py + ph, DARKLINE, 3)]
    # left pane (claude, active)
    b += [R(px + 4, py + 4, half - 8, ph - 8, 0, "none", BLUE_T, 3)]
    b += [R(px + 30, py + 26, half - 60, 150, 10, "none", "#b4855b", 2),
          T(px + 52, py + 62, "✻ Welcome to Claude Code", 22, 800, "#e0956a", mono=True),
          T(px + 52, py + 98, "Sonnet 5", 19, 500, TERM_DIM, mono=True), T(px + 52, py + 130, r"…\rehearsal_shared\PM", 19, 500, TERM_DIM, mono=True)]
    b += [R(px + 30, py + 210, half - 60, 56, 8, "none", DARKLINE, 2), T(px + 50, py + 247, ">", 22, 800, TERM_DIM, mono=True)]
    b += [T(px + 30, py + ph - 24, "PM", 22, 800, BLUE_T)]
    # right pane (new shell)
    rx = px + half
    b += term_lines(rx + 30, py + 54, [("PS C:\\…\\rehearsal_shared> ", TERM_TXT, 500)], 21)
    b += [R(rx + 30 + 330, py + 36, 12, 26, 0, "#cfd2d4")]
    b += [T(rx + 30, py + ph - 24, "새 칸", 22, 700, TERM_DIM)]
    anchor("pane", rx + half - 70, py + 160)
    # terminal list (right strip)
    lx = px + pw + 14
    b += [R(lx, py, 1390 - pw - 14, ph, 0, "#252629"), L(lx, py, lx, py + ph, DARKLINE, 2)]
    b += [R(lx + 8, py + 10, 1390 - pw - 30, 50, 6, "#37373d"), T(lx + 18, py + 44, "▮  claude", 20, 700, TERM_TXT),
          R(lx + 8, py + 70, 1390 - pw - 30, 50, 6, "none"), T(lx + 18, py + 104, "▮  powershell", 20, 500, TERM_DIM)]
    return b


# ============================================================ 21/22 step frames
def frame(x, y, w, h, n, label):
    out = [R(x, y, w, h, 14, "#fff", "#c9ccd1", 2)]
    out += [f'<circle cx="{x + 38}" cy="{y + 40}" r="24" fill="{ACCENT}"/>', T(x + 38, y + 49, str(n), 26, 800, "#fff", "middle"),
            T(x + 80, y + 49, label, 28, 800)]
    return out


def mini_vs(x, y, w, h, kids, hit=None, term=None, panes=None, ghost=None, keycap=None, explorer_on=True, term_h=170, hl_cd=False, tsize=18, esize=18, erow=31):
    """small dark VS Code: explorer (left) + terminal (bottom). term = lines, or panes = [lines, lines]."""
    out = [R(x, y, w, h, 8, DARK, DARKLINE, 2)]
    ew = 168 if explorer_on else 0
    if explorer_on:
        out += [R(x + 1, y + 1, ew, h - 2, 7, "#252629"), T(x + 14, y + 30, "▾ rehearsal_shared", 15, 800, TERM_TXT)]
        for i, k in enumerate(kids):
            ky = y + 46 + i * erow
            if k == hit:
                out += [R(x + 6, ky, ew - 12, erow - 3, 4, "#094771", BLUE_T, 1.5)]
            out += [T(x + 18, ky + erow * 0.68, "▸ " + k, esize, 600 if k == hit else 500, TERM_TXT)]
    th = term_h
    ty = y + h - th
    tx = x + ew
    out += [L(tx, ty, x + w, ty, DARKLINE, 2), T(tx + 14, ty + 26, "터미널", 15, 700, TERM_DIM)]
    if panes:
        pw = (w - ew) / len(panes)
        for i, lines in enumerate(panes):
            if i:
                out += [L(tx + pw * i, ty + 8, tx + pw * i, y + h - 4, DARKLINE, 2)]
            out += term_lines(tx + pw * i + 14, ty + 58, lines, tsize - 1 if tsize == 18 else tsize, round(tsize * 1.5))
    else:
        out += term_lines(tx + 14, ty + 58, term or [], tsize, round(tsize * 1.55))
    if ghost:
        gx, gy = ghost
        out += [R(gx, gy, 130, 38, 6, "#094771", BLUE_T, 2), T(gx + 12, gy + 28, "▸ " + hit, 21, 700, "#fff")]
    if keycap:
        kx = x + w - 20
        for i, kk in enumerate(reversed(keycap)):
            kw = 22 + len(kk) * 17
            kx -= kw
            out += [R(kx, y + 14, kw, 38, 7, "#fff", INK, 2.5), T(kx + kw / 2, y + 41, kk, 19, 800, INK, "middle")]
            kx -= 10
    return out


def steps_first():
    b = [panel()]
    fw, fh = 576, 316
    xs = [20, 608, 1196]
    y1 = 8
    kids = KIDS[:6]
    PP = "PS C:" + BS + "…" + BS + "rehearsal_shared>"
    PP2 = "PS C:" + BS + "…" + BS + "rehearsal_shared" + BS + "PM>"
    # 1 open folder + terminal
    x = xs[0]
    b += frame(x, y1, fw, fh, 1, "폴더 열기 · 터미널 열기")
    b += mini_vs(x + 20, y1 + 76, fw - 40, 220, kids, term=[(PP + " ", TERM_TXT, 500)], keycap=["Ctrl", "`"], term_h=110, tsize=17, esize=17, erow=28)
    # 2 cd + drag + Enter
    x = xs[1]
    b += frame(x, y1, fw, fh, 2, "cd · PM 폴더 · Enter")
    x0, y0 = x + 20, y1 + 76
    b += mini_vs(x0, y0, fw - 40, 220, kids, hit="PM", term=[(PP + " cd ", TERM_TXT, 700)], keycap=["Enter"], ghost=(x0 + 290, y0 + 66), term_h=110, tsize=17, esize=17, erow=28)
    b += [path("M" + str(x0 + 150) + " " + str(y0 + 58) + " C" + str(x0 + 190) + " " + str(y0 + 48) + " " + str(x0 + 240) + " " + str(y0 + 70) + " " + str(x0 + 286) + " " + str(y0 + 84), ACCENT, True, True, 4)]
    # 3 claude
    x = xs[2]
    b += frame(x, y1, fw, fh, 3, "claude 입력")
    b += mini_vs(x + 20, y1 + 76, fw - 40, 220, kids, hit="PM", term=[("PS …" + BS + "PM> claude", TERM_TXT, 700)], term_h=110, tsize=17, esize=17, erow=28)
    # 4 trust screen
    x, y, w, h = 20, 340, 1752, 492
    b += frame(x, y, w, h, 4, "신뢰 확인 · ↓ 한 번 후 Enter")
    tx, ty, tw, th = x + 24, y + 84, 1120, h - 108
    b += [R(tx, ty, tw, th, 8, DARK, DARKLINE, 2)]
    lines = [
        ("Accessing workspace:", TERM_TXT, 800),
        ("C:" + BS + "Users" + BS + "내이름" + BS + "Documents" + BS + "rehearsal_shared" + BS + "PM", TERM_DIM, 500),
        ("", TERM_TXT, 500),
        ("Quick safety check: Is this a project you created or one you trust?", TERM_TXT, 700),
        ("", TERM_TXT, 500),
        ("⚠ This folder pre-approves 12 tool permissions in .claude/settings.json:", "#e0b050", 700),
        ("WebSearch, WebFetch, Bash(python ../_공용/notion_poller.py *), … and 4 more.", TERM_DIM, 500),
        ("These will apply without asking. Only proceed if you trust this configuration.", TERM_DIM, 500),
        ("", TERM_TXT, 500),
        ("❯ No, exit", "#fff", 800),
        ("  Yes, I trust this folder", TERM_TXT, 700),
        ("", TERM_TXT, 500),
        ("Enter to confirm · Esc to cancel", TERM_DIM, 500),
    ]
    lh = 26
    for i, (t_, c_, w_) in enumerate(lines):
        b.append(T(tx + 22, ty + 30 + i * lh, t_, 20, w_, c_, mono=True))
    # option rows: selected default (No) and the target (Yes)
    oy = ty + 30 + 9 * lh
    b += [R(tx + 10, oy - 20, 330, 28, 6, "none", RED, 2.5), R(tx + 10, oy + lh - 20, 420, 28, 6, "none", BLUE_T, 3)]
    b += [path("M" + str(tx + 480) + " " + str(oy - 10) + " L" + str(tx + 480) + " " + str(oy + lh - 2), ACCENT, True, True, 4)]
    # keys and result
    kx = x + 1190
    b += [R(kx, y + 100, 84, 64, 12, "#fff", INK, 3), T(kx + 42, y + 146, "↓", 40, 800, INK, "middle"),
          T(kx + 108, y + 146, "+", 34, 600, MUTED, "middle"),
          R(kx + 140, y + 100, 150, 64, 12, "#fff", INK, 3), T(kx + 215, y + 146, "Enter", 32, 800, INK, "middle")]
    b += [path("M" + str(kx + 150) + " " + str(y + 186) + " L" + str(kx + 150) + " " + str(y + 250), ACCENT, True, True, 5)]
    rx, ry, rw, rh = kx, y + 262, 540, 190
    b += [R(rx, ry, rw, rh, 8, DARK, DARKLINE, 2),
          R(rx + 20, ry + 20, rw - 40, 100, 8, "none", "#b4855b", 2),
          T(rx + 40, ry + 58, "✻ Welcome to Claude Code", 22, 800, "#e0956a", mono=True),
          T(rx + 40, ry + 90, "Sonnet 5", 18, 500, TERM_DIM, mono=True),
          R(rx + 20, ry + 134, rw - 40, 40, 6, "none", DARKLINE, 2), T(rx + 38, ry + 162, ">", 20, 800, TERM_DIM, mono=True)]
    return b


def steps_repeat():
    b = [panel()]
    fw, fh = 868, 400
    x1, x2 = 20, 904
    y1, y2 = 8, 428
    kids = KIDS[:7]
    PMCWD = "…" + BS + "PM"
    KDCWD = "…" + BS + "김대표"
    banner = ("✻ Claude Code", "#e0956a", 800)
    # 1 split
    b += frame(x1, y1, fw, fh, 1, "터미널 분할")
    ix, iy, iw, ih = x1 + 24, y1 + 84, fw - 48, fh - 108
    b += mini_vs(ix, iy, iw, ih, kids, term=[banner, (PMCWD, TERM_DIM, 500), ("> ", TERM_TXT, 700)], term_h=170, tsize=22, esize=20, erow=34)
    sx_ = ix + iw - 76
    b += [R(sx_ - 10, iy + 10, 62, 52, 9, "#fff", ACCENT, 4), R(sx_ + 6, iy + 24, 26, 24, 4, "none", INK, 3), L(sx_ + 19, iy + 24, sx_ + 19, iy + 48, INK, 3)]
    # 2 cd + drag
    b += frame(x2, y1, fw, fh, 2, "cd  +  김대표 폴더 끌어다 놓기")
    ix, iy = x2 + 24, y1 + 84
    b += mini_vs(ix, iy, iw, ih, kids, hit="김대표", panes=[[banner, (PMCWD, TERM_DIM, 500)], [("PS> cd ", TERM_TXT, 700)]],
                 ghost=(ix + 640, iy + 96), term_h=170, tsize=22, esize=20, erow=34)
    b += [path("M" + str(ix + 162) + " " + str(iy + 214) + " C" + str(ix + 168) + " " + str(iy + 60) + " " + str(ix + 500) + " " + str(iy + 30) + " " + str(ix + 636) + " " + str(iy + 108), ACCENT, True, True, 4)]
    # 3 claude + trust
    b += frame(x1, y2, fw, fh, 3, "claude  +  ↓ · Enter")
    ix, iy = x1 + 24, y2 + 84
    b += mini_vs(ix, iy, iw, ih, kids, hit="김대표", panes=[[banner, (PMCWD, TERM_DIM, 500)], [("> claude", TERM_TXT, 700), ("Quick safety check", TERM_DIM, 500), ("  No, exit", TERM_TXT, 500), ("❯ Yes, I trust", GREEN_T, 800)]],
                 keycap=["↓", "Enter"], term_h=170, tsize=22, esize=20, erow=34)
    # 4 more (small)
    px, py = x2, y2
    b += [R(px, py, fw, fh, 14, "#fff", "#c9ccd1", 2)]
    b += [T(px + 40, py + 84, "같은 순서로", 34, 800), T(px + 40, py + 128, "4번 더", 34, 800, ACCENT)]
    for i, n in enumerate(["박부장", "이과장", "정대리", "최주임"]):
        fx = px + 40 + (i % 2) * 400
        fy = py + 170 + (i // 2) * 110
        b += [folder(fx, fy, 70, None), T(fx + 90, fy + 38, n, 26, 800), T(fx + 90, fy + 68, "분할 → cd → claude → ↓ Enter", 18, 600, MUTED)]
    return b


# ============================================================ 23 / 25 six panes
def six_panes(mode):
    """mode 'watch' (slide 23) or 'work' (slide 25: terminal part only, shorter height)."""
    names = ["PM"] + STAFF
    if mode == "watch":
        top, hh = 4, 832
    else:
        top, hh = 4, 436
    b = vs_window(4, top, 1784, hh, "rehearsal_shared - Visual Studio Code")
    b += [R(5, top + 48, 1782, 44, 0, "#252629"), T(28, top + 78, "터미널", 19, 800, TERM_TXT), R(24, top + 88, 76, 3, 0, BLUE_T),
          T(1740, top + 76, "▮ ×6", 19, 700, TERM_DIM, "end")]
    pw = 1782 / 6
    py = top + 92
    ph = hh - 94
    for i, n in enumerate(names):
        x = 5 + pw * i
        if i:
            b += [L(x, py, x, py + ph, DARKLINE, 3)]
        staff = i > 0
        b += [R(x + 14, py + 14, pw - 28, 50, 8, "#37373d"), T(x + pw / 2, py + 49, n, 28, 800, BLUE_T if not staff else TERM_TXT, "middle")]
        if mode == "watch":
            if staff:
                lines = [("✻ Claude Code", "#e0956a", 800), ("> 감시 시작", TERM_TXT, 700), ("", TERM_TXT, 500), ("⏺ Monitor 실행", TERM_TXT, 700),
                         ("  notion_poller.py", TERM_DIM, 500), ("  " + n, TERM_DIM, 500), ("", TERM_TXT, 500), ("● " + n + " 감시 중", GREEN_T, 800), ("  최대 30분", TERM_DIM, 500)]
            else:
                lines = [("✻ Claude Code", "#e0956a", 800), ("> ", TERM_TXT, 700), ("", TERM_TXT, 500), ("회의록 링크를", TERM_DIM, 500), ("기다리는 중", TERM_DIM, 500)]
        else:
            work = {
                "박부장": [("선케어 시장 조사", TERM_TXT, 700), ("docx → Drive", TERM_DIM, 500), ("✓ 완료", GREEN_T, 800)],
                "이과장": [("협찬 견적 메일", TERM_TXT, 700), ("나에게 HTML", TERM_DIM, 500), ("● 처리 중", BLUE_T, 800)],
                "정대리": [("랜딩 일정표", TERM_TXT, 700), ("xlsx → Drive", TERM_DIM, 500), ("✓ 완료", GREEN_T, 800)],
                "최주임": [("시안 2종", TERM_TXT, 700), ("Stability 이미지", TERM_DIM, 500), ("● 처리 중", BLUE_T, 800)],
                "김대표": [("이사회 보고서", TERM_TXT, 700), ("docx → Drive", TERM_DIM, 500), ("✓ 완료", GREEN_T, 800)],
                "PM": [("할 일 5건 등록", TERM_TXT, 700), ("다음 회의 일정", TERM_DIM, 500), ("대기 중", TERM_DIM, 700)],
            }[n]
            lines = [("✻ Claude Code", "#e0956a", 800), ("", TERM_TXT, 500)] + work
        for j, ln in enumerate(lines):
            b.append(T(x + 28, py + 112 + j * 42, ln[0], 21, ln[2], ln[1], mono=True))
    return b


# ============================================================ 24 right: Task DB with 5 rows ; 25 bottom: board
def task_db():
    w, h = 1000, 840
    b = [panel_sized(w, h)]
    b += browser(4, 4, w - 8, h - 8, "notion.so/7회차-2부")
    b += [T(44, 148, "Task DB", 34, 800), T(250, 146, "5건", 22, 700, ACCENT)]
    cols = [(44, "task"), (318, "유형"), (410, "담당자"), (546, "마감일"), (668, "상태"), (790, "메모")]
    b += [L(30, 190, w - 30, 190, "#c9ccd1", 1.5)]
    for cx, hh in cols:
        b += [T(cx, 180, hh, 20, 700, MUTED)]
    rows = [("선케어 시장 조사 보고서", "박부장", "리서치", "11월 27일"), ("인플루언서 협찬 견적 메일", "이과장", "이메일", "11월 26일"),
            ("랜딩페이지 개발 일정표", "정대리", "문서", "11월 28일"), ("패키지 디자인 시안 2종", "최주임", "디자인", "11월 28일"),
            ("이사회 런칭 계획 보고서", "김대표", "문서", "12월 1일")]
    for i, (t, who, ty, due) in enumerate(rows):
        ry = 200 + i * 86
        b += [T(44, ry + 52, t, 21, 700)]
        b += [R(404, ry + 22, 40 + len(who) * 22, 42, 21, "#fff", ACCENT, 2.5), T(424, ry + 52, who, 21, 800, ACCENT)]
        b += [T(318, ry + 52, ty, 21, 500, "#3d4650"), T(546, ry + 52, due, 21, 500, "#3d4650")]
        b += [R(662, ry + 22, 104, 42, 8, "#eceef0"), T(714, ry + 52, "시작 전", 20, 700, MUTED, "middle"), R(790, ry + 36, 150, 14, 6, "#f0f1f3")]
        b += [L(30, ry + 86, w - 30, ry + 86, "#e5e5e5", 1.5)]
    anchor("rows", 44, 200 + 52 - 8, w, h)
    b += [R(44, 650, 900, 150, 12, "#fff", "#c9ccd1", 1.5), T(70, 696, "선케어 시장 조사 보고서", 24, 800)]
    b += [T(70, 740, "배경", 21, 700, MUTED), T(180, 740, "세부 작업", 21, 700, MUTED), T(340, 740, "컨셉", 21, 700, MUTED), T(450, 740, "참고", 21, 700, MUTED),
          R(70, 764, 700, 14, 6, "#eceef0")]
    return b, w, h


def reh_work():
    b = [panel()]
    b += six_panes("work")
    by = 452
    b += [R(4, by, 1784, 384, 13, "#fff", "#c9ccd1", 2)]
    b += [T(36, by + 46, "Task DB", 26, 800), T(150, by + 45, "보드", 20, 600, MUTED), L(4, by + 62, 1788, by + 62, "#e5e5e5", 1.5)]
    colw = 580
    cols = [("시작 전", "0", []),
            ("진행 중", "2", [("이과장", "인플루언서 협찬 견적 메일", "메모: 나에게 보내는 HTML 메일 작성 중"), ("최주임", "패키지 디자인 시안 2종", "메모: Stability 이미지 생성 중")]),
            ("완료", "3", [("박부장", "선케어 시장 조사 보고서", "docx · Drive 링크"), ("정대리", "랜딩페이지 개발 일정표", "xlsx · Drive 링크"), ("김대표", "이사회 런칭 계획 보고서", "docx · Drive 링크")])]
    for i, (name, cnt, cards) in enumerate(cols):
        cx = 36 + i * (colw + 14)
        b += [T(cx, by + 104, name, 24, 800, GREEN if name == "완료" else INK), T(cx + 110 if name != "시작 전" else cx + 114, by + 104, cnt, 22, 700, MUTED)]
        if not cards:
            b += [R(cx, by + 124, colw - 20, 100, 10, "#fff", "#e5e5e5", 1.5, extra='stroke-dasharray="8 7"')]
        for j, (who, task, memo) in enumerate(cards):
            cy = by + 124 + j * 84
            hit = name == "완료"
            b += [R(cx, cy, colw - 20, 76, 10, "#fff", GREEN if hit else "#c9ccd1", 2.5 if hit else 1.5)]
            b += [T(cx + 20, cy + 34, task, 22, 800), T(cx + 20, cy + 62, memo, 19, 600, ACCENT if hit else MUTED),
                  T(cx + colw - 40, cy + 34, who, 20, 700, MUTED, "end")]
    return b


def main():
    save("a7-prep-01-stability.svg", stability())
    save("a7-prep-02-notion.svg", notion())
    save("a7-prep-03-unzip.svg", unzip())
    save("a7-prep-05-split.svg", split_terminal())
    save("a7-prep-06-first-pane.svg", steps_first())
    save("a7-prep-07-repeat.svg", steps_repeat())
    save("a7-reh-01-watch.svg", [panel()] + six_panes("watch"))
    body, w, h = task_db()
    save_sized("a7-reh-02-taskdb.svg", body, w, h)
    save("a7-reh-03-work.svg", reh_work())
    for k, v in anchors.items():
        print(k, v)


if __name__ == "__main__":
    main()
