"""A7 (advanced session 7) vector content: PM agent, 1부 practice mockups, orchestration concepts.

Reuses the A5/A6 illuskit vocabulary. Text is outlined with the installed Pretendard font so <img> SVGs never
depend on browser font loading. Run: python tools/illus/a7_art.py
Rows and names drawn here are teaching examples, never claimed as live server results.
"""
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from fontTools.pens.svgPathPen import SVGPathPen

sys.path.insert(0, str(Path(__file__).resolve().parent))
from a6_art import *          # illuskit * + rect/rule/grid/arrow + FONTS
from a6_notion_mockups import chrome as notion_chrome


def write(name, body, title, w=1792, h=840):
    raw = svg_sized(body, w, h, title) if (w, h) != (1792, 840) else svg(body, title)
    root = ET.fromstring(raw)
    ns = '{http://www.w3.org/2000/svg}'
    ET.register_namespace('', ns[1:-1])
    root.set('role', 'img')
    root.set('aria-label', title)
    root.insert(0, ET.Element(ns + 'title'))
    root[0].text = title
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag != ns + 'text':
                continue
            value = ''.join(child.itertext())
            weight = int(child.get('font-weight', '600'))
            font = FONTS[800 if weight >= 700 else 600 if weight >= 500 else 400]
            cmap, gs = font.getBestCmap(), font.getGlyphSet()
            size = float(child.get('font-size', '30'))
            scale = size / font['head'].unitsPerEm
            advances = [font['hmtx'][cmap.get(ord(c), '.notdef')][0] for c in value]
            total = sum(advances) * scale
            x, y = float(child.get('x', '0')), float(child.get('y', '0'))
            anchor = child.get('text-anchor', 'start')
            if anchor == 'middle':
                x -= total / 2
            elif anchor == 'end':
                x -= total
            group = ET.Element(ns + 'g', {'aria-label': value})
            if child.get('transform'):
                group.set('transform', child.get('transform'))
            for c, advance in zip(value, advances):
                glyph = cmap.get(ord(c), '.notdef')
                pen = SVGPathPen(gs)
                gs[glyph].draw(pen)
                if pen.getCommands():
                    ET.SubElement(group, ns + 'path', {'d': pen.getCommands(), 'fill': child.get('fill', INK),
                                                       'transform': f'translate({x:.3f} {y:.3f}) scale({scale:.6f} {-scale:.6f})'})
                x += advance * scale
            idx = list(parent).index(child)
            parent.remove(child)
            parent.insert(idx, group)
    target = Path(OUT_DIR) / name
    target.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(target, encoding='utf-8', xml_declaration=True)
    return target


def tile(x, y, label, sub=None, icon=None, w=300, h=96, hi=False, size=30):
    """A labelled tool tile: brand/logo icon at the left, label (+ small sub line)."""
    out = rect(x, y, w, h, '#fff', ACCENT if hi else LINE2, 3 if hi else 2, 14, shadow=True)
    if icon:
        out += icon(x + 18, y + (h - 56) / 2, 56)
    tx = x + (92 if icon else w / 2)
    anchor = 'start' if icon else 'middle'
    if sub:
        out += text(tx, y + h / 2 - 4, label, size, 800, anchor=anchor) + text(tx, y + h / 2 + 30, sub, 23, 600, MUTED, anchor=anchor)
    else:
        out += text(tx, y + h / 2 + size * .35, label, size, 800, anchor=anchor)
    return out


def ico_brand(n):
    return lambda x, y, s: brand_icon(n, x, y, s)


def ico_logo(n):
    return lambda x, y, s: logo_svg(n, x, y, s)


def ico_chart(x, y, s):
    k = s / 56
    return (f'<g transform="translate({x} {y}) scale({k})"><rect width="56" height="56" rx="12" fill="{ACCENT_TINT}" stroke="{ACCENT}" stroke-width="3"/>'
            f'<rect x="11" y="28" width="9" height="18" fill="{ACCENT}"/><rect x="24" y="16" width="9" height="30" fill="{ACCENT}"/>'
            f'<rect x="37" y="23" width="9" height="23" fill="{ACCENT}"/></g>')


def ico_image(x, y, s):
    k = s / 56
    return (f'<g transform="translate({x} {y}) scale({k})"><rect width="56" height="56" rx="12" fill="#fff" stroke="{LINE2}" stroke-width="3"/>'
            f'<circle cx="19" cy="19" r="6" fill="{MASCOT}"/><path d="M6 46L20 30L30 40L38 32L50 46Z" fill="{ACCENT_TINT}" stroke="{ACCENT}" stroke-width="2.5" stroke-linejoin="round"/></g>')


def avatar(x, y, s=1.0, label=None):
    """The student: head and shoulders, (x, y) = top-left of a 150 x 190 box."""
    out = (f'<g transform="translate({x} {y}) scale({s})"><circle cx="75" cy="58" r="46" fill="#fff" stroke="{INK}" stroke-width="6"/>'
           f'<path d="M6 190C6 130 40 112 75 112C110 112 144 130 144 190Z" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>')
    if label:
        out += text(x + 75 * s, y + 190 * s + 44, label, 34, 800)
    return out


def chip(x, y, label, kind='todo', w=None, size=24):
    fill, dot = {'todo': ('#e8e8e8', MUTED), 'doing': ('#d3e5ef', ACCENT), 'done': ('#dbeddb', GREEN)}[kind]
    w = w or (len(label) * size + 62)
    return (rect(x, y, w, 40, fill, fill, 0, 20) + f'<circle cx="{x + 22}" cy="{y + 20}" r="7" fill="{dot}"/>' +
            text(x + 40, y + 28, label, size, 600, anchor='start'))


def type_chip(x, y, label, size=24):
    w = len(label) * size + 28
    return rect(x, y, w, 36, '#e8e8e8', '#e8e8e8', 0, 6) + text(x + 14, y + 27, label, size, 500, anchor='start')


# ---------------------------------------------------------------- PART 1 : PM 에이전트란

def before():
    b = [avatar(70, 330, 1.15, '나')]
    rows = [('일정 넣어줘', '구글 캘린더', ico_brand('googlecalendar')),
            ('시장 조사해줘', '보고서 docx', ico_logo('word.svg')),
            ('표 만들어줘', '구글 시트', ico_logo('excel.svg')),
            ('메일 보내줘', '지메일', ico_brand('gmail'))]
    for i, (said, tool, ic) in enumerate(rows):
        y = 200 + i * 150
        b += [bubble(520, y, 360, 84, said, 36, tail_x=None),
              arrow(f'M900 {y + 42}H1130', 1010, y + 42, 1130, y + 42),
              tile(1150, y - 6, tool, None, ic, w=420, h=96, size=34),
              arrow(f'M300 {470}C380 {470} 400 {y + 42} 506 {y + 42}', 440, y + 42, 506, y + 42, INK)]
    b += [badge(500, 190, 1), badge(1130, 190, 2), badge(60, 330, 3)]
    write('a7-before.svg', b, '사람이 캘린더 조사 시트 메일 네 가지 일을 스킬마다 따로 시키는 방식')


def pm_flow():
    b = []
    # 1 task table
    b += [window(50, 230, 520, 400), text(310, 288, 'Task DB · 노션', 32),
          rect(78, 320, 464, 56, '#fff', LINE, 1, 4), text(100, 357, '시장 동향 조사', 26, 600, anchor='start'),
          type_chip(380, 328, '리서치', 24), chip(440, 336, '', 'todo', 74) if False else '',
          rect(78, 384, 464, 56, '#fff', LINE, 1, 4), text(100, 421, '거래처 미팅', 26, 600, anchor='start'), type_chip(380, 392, '미팅', 24),
          rect(78, 448, 464, 56, '#fff', LINE, 1, 4), text(100, 485, '안내 메일 발송', 26, 600, anchor='start'), type_chip(380, 456, '이메일', 24),
          chip(78, 540, '시작 전', 'todo', 150), badge(46, 218, 1)]
    # 2 PM judges the type
    b += [mascot(700, 425, .9), desk(655, 560, 420, 'PM 에이전트', body_h=120, label_size=32),
          bubble(690, 290, 270, 78, '유형이 뭐지?', 34, text_color=ACCENT), badge(1000, 325, 2),
          arrow('M590 490H690', 640, 490, 690, 490)]
    # 3 skills by type
    skills = [('미팅', '캘린더', ico_brand('googlecalendar')), ('리서치', '조사 + docx', ico_logo('word.svg')),
              ('문서', 'xlsx', ico_logo('excel.svg')), ('이메일', '지메일', ico_brand('gmail'))]
    for i, (t, s, ic) in enumerate(skills):
        y = 200 + i * 116
        b += [tile(1230, y, t, s, ic, w=450, h=100, size=32),
              arrow(f'M930 490C1080 490 1100 {y + 50} 1214 {y + 50}', 1100, y + 50, 1214, y + 50)]
    b += [badge(1214, 190, 3)]
    # 4 return arrow: status done
    b += [path('M1455 678C1455 790 310 790 310 650', ACCENT, dotted=False, arrow=False),
          arrow_head(310, 648, -90, 22, ACCENT),
          chip(520, 760, '완료', 'done', 120), text(660, 790, '결과 링크를 메모에 남김', 28, 700, ACCENT, anchor='start'),
          badge(430, 770, 4)]
    write('a7-pm-flow.svg', b, 'PM 에이전트가 할 일 표를 읽고 유형을 판단해 맞는 스킬을 실행한 뒤 상태를 완료로 바꾸는 흐름')


def routing():
    b = []
    # SKILL.md = signboard
    b += [rect(60, 215, 600, 520, shadow=True), text(100, 285, 'SKILL.md', 42, 800, anchor='start', family=MONO),
          text(100, 330, '길 안내만 적힌 파일', 27, 600, MUTED, anchor='start'), badge(60, 215, 1)]
    types = ['미팅', '리서치', '문서', '이메일']
    files = ['meeting.md', 'research.md', 'document.md', 'mail.md']
    for i, (t, f) in enumerate(zip(types, files)):
        y = 380 + i * 82
        hi = i == 1
        b += [rule(100, y + 52, 620, y + 52, LINE, 1),
              text(100, y + 36, f'유형이 {t}이면', 31, 800 if hi else 600, ACCENT if hi else INK, anchor='start'),
              text(620, y + 36, f'reference/{f}', 26, 600, ACCENT if hi else MUTED, anchor='end', family=MONO)]
    # reference folder with 4 manuals
    b += [rect(1000, 215, 730, 520, '#fff', LINE2, 2, 20), text(1040, 280, 'reference', 40, 800, anchor='start', family=MONO),
          text(1040, 322, '처리 방법은 유형별 파일에', 27, 600, MUTED, anchor='start'), badge(1000, 215, 2)]
    tools = ['캘린더', '조사 + docx', 'xlsx', '지메일']
    for i, (f, tl) in enumerate(zip(files, tools)):
        x = 1040 + (i % 2) * 340
        y = 360 + (i // 2) * 175
        hi = i == 1
        b += [rect(x, y, 310, 150, '#fff', ACCENT if hi else LINE, 4 if hi else 2, 14, shadow=hi),
              doc(x + 18, y + 22, 52, accent=ACCENT if hi else LINE2, shadow=False),
              text(x + 86, y + 62, f, 27, 800, anchor='start', family=MONO),
              text(x + 86, y + 104, tl, 29, 600, MUTED, anchor='start')]
    # route arrow SKILL.md -> the one manual, mascot reading
    b += [arrow('M670 495C770 495 850 450 990 440', 800, 470, 990, 440),
          mascot(760, 655, .5), bubble(685, 545, 300, 62, '이 파일만 열어 본다', 25, text_color=ACCENT), badge(960, 410, 3)]
    write('a7-routing.svg', b, 'SKILL.md의 길 안내를 보고 reference 폴더의 유형별 매뉴얼 중 해당 파일 하나만 여는 라우팅')


# ---------------------------------------------------------------- PART 3 : 오케스트레이션

def pm_role():
    b = []
    # meeting-minutes Google Doc
    b += [doc(70, 215, 230, accent=ACCENT), text(185, 330, '회의록', 40, 800, ACCENT),
          rule(105, 365, 265, 365, LINE, 3), rule(105, 395, 265, 395, LINE, 3), rule(105, 425, 220, 425, LINE, 3),
          brand_icon('googledrive', 100, 520, 56), text(172, 560, '구글 문서 링크', 28, 700, anchor='start'), badge(70, 215, 1),
          arrow('M300 400H430', 360, 400, 430, 400)]
    # PM
    b += [mascot(480, 410, .85), desk(410, 524, 330, None, body_h=60), text(575, 589, 'PM 에이전트', 30, 800),
          bubble(440, 300, 290, 70, '액션아이템 5건', 32, text_color=ACCENT)]
    # Task DB
    b += [window(880, 205, 860, 330, 'app'), text(1310, 262, 'Task DB · 노션', 30),
          arrow('M750 420C800 420 820 390 868 390', 820, 400, 868, 390)]
    heads = [('task', 900, 270), ('담당자', 1170, 150), ('유형', 1320, 120), ('마감일', 1440, 180)]
    for h, x, w in heads:
        b.append(text(x, 322, h, 24, 600, MUTED, anchor='start'))
    b.append(rule(900, 336, 1720, 336, LINE, 1))
    rows = [('시장조사 보고서', '박부장', '리서치', '11월 28일'), ('예산안 정리', '이과장', '문서', '11월 29일'),
            ('외주업체 컨택', '정대리', '이메일', '11월 27일'), ('이사회 보고서', '김대표', '리서치', '12월 2일')]
    for i, (t, who, ty, d) in enumerate(rows):
        y = 346 + i * 44
        b += [text(900, y + 31, t, 25, 600, anchor='start'), text(1170, y + 31, who, 25, 800, ACCENT, anchor='start'),
              type_chip(1320, y + 2, ty, 22), text(1440, y + 31, d, 25, 400, anchor='start'), rule(900, y + 44, 1720, y + 44, LINE, 1)]
    b += [badge(880, 205, 2)]
    # page body + memo
    b += [rect(880, 565, 470, 215, '#fff', LINE2, 2, 14), text(910, 612, '페이지 본문 · 작업 지시', 27, 800, anchor='start')]
    for i, s in enumerate(['배경', '세부 작업', '컨셉 · 키워드', '참고']):
        b += [f'<circle cx="920" cy="{648 + i * 32}" r="6" fill="{ACCENT}"/>', text(940, 656 + i * 32, s, 25, 600, anchor='start')]
    b += [rect(1380, 565, 360, 215, '#fff', LINE2, 2, 14), text(1410, 612, '메모', 27, 800, anchor='start'),
          text(1410, 668, '봄 신제품', 27, 600, anchor='start'), text(1410, 705, '시장조사 정리', 27, 600, anchor='start'),
          text(1410, 752, '한 줄 요약', 24, 600, MUTED, anchor='start'), badge(880, 565, 3)]
    # PM's own job -> calendar directly
    b += [arrow('M575 620V690', 575, 650, 575, 690, INK),
          tile(415, 700, '다음 회의', '직접 캘린더에', ico_brand('googlecalendar'), w=330, h=96, size=30), badge(415, 700, 4)]
    write('a7-pm-role.svg', b, 'PM이 회의록 구글 문서 링크에서 액션아이템을 뽑아 담당자 유형 마감일과 함께 노션 할 일 표에 등록하는 구조')


def staff():
    people = [
        ('박부장', '마케팅', [('시장조사', '웹 + 데이터랩 + 차트', ico_logo('word.svg')), ('외부 미팅', '캘린더', ico_brand('googlecalendar'))]),
        ('이과장', '마케팅', [('예산안', 'xlsx', ico_logo('excel.svg')), ('인플루언서 조사', 'docx', ico_logo('word.svg')), ('견적 요청', '메일', ico_brand('gmail'))]),
        ('정대리', '개발', [('개발 일정표', 'xlsx', ico_logo('excel.svg')), ('외주업체 조사', 'docx', ico_logo('word.svg')), ('컨택', '메일', ico_brand('gmail'))]),
        ('최주임', '디자인', [('시안 이미지', 'Stability', ico_image), ('드라이브에 저장', '구글 드라이브', ico_brand('googledrive')), ('시안 모음', 'docx', ico_logo('word.svg'))]),
        ('김대표', '대표', [('이사회 보고서', 'docx', ico_logo('word.svg')), ('이사회 일정', '캘린더', ico_brand('googlecalendar'))]),
    ]
    b = []
    for i, (name, role, items) in enumerate(people):
        x = 36 + i * 352
        b += [rect(x, 200, 334, 590, '#fff', LINE2, 2, 20), mascot(x + 22, 226, .42),
              text(x + 140, 262, name, 40, 800, anchor='start'), text(x + 140, 296, role, 26, 600, MUTED, anchor='start'),
              rule(x + 22, 330, x + 312, 330, LINE, 2)]
        for j, (task, out, ic) in enumerate(items):
            y = 352 + j * 142
            b += [ic(x + 22, y + 8, 60), text(x + 96, y + 36, task, 29, 800, anchor='start'),
                  text(x + 96, y + 76, out, 26, 600, ACCENT, anchor='start')]
            if j < len(items) - 1:
                b.append(rule(x + 22, y + 118, x + 312, y + 118, LINE, 1))
    b += [badge(36, 200, 1), badge(388, 200, 2), badge(1092, 200, 3)]
    write('a7-staff.svg', b, '담당자 박부장 이과장 정대리 최주임 김대표의 역할과 유형별 결과물')


def monitor():
    b = []
    # left: polling
    b += [text(430, 215, '10초마다 묻기', 38, 800), badge(100, 197, 1),
          mascot(60, 330, .8), desk(30, 470, 220, None, body_h=70),
          window(600, 285, 300, 250, 'app'), text(750, 335, '노션 DB', 28),
          rect(625, 360, 250, 44, '#fff', LINE, 1, 4), rect(625, 412, 250, 44, '#fff', LINE, 1, 4), rect(625, 464, 250, 44, '#fff', LINE, 1, 4)]
    b += [bubble(268, 262, 190, 58, '일 왔어?', 28, text_color=ACCENT), arrow('M470 292H585', 520, 292, 585, 292, ACCENT),
          bubble(268, 352, 190, 58, '일 왔어?', 28, text_color=ACCENT), arrow('M470 382H585', 520, 382, 585, 382, ACCENT),
          bubble(268, 442, 190, 58, '일 왔어?', 28, text_color=ACCENT), arrow('M470 472H585', 520, 472, 585, 472, ACCENT),
          text(430, 590, '없어요 없어요 없어요', 29, 700, MUTED), text(430, 640, 'Claude 가 계속 깨어 있음', 31, 800, RED)]
    # divider
    b.append(rule(896, 205, 896, 700, LINE, 2))
    # right: monitor
    b += [text(1340, 215, '모니터 도구', 38, 800, ACCENT), badge(1000, 197, 2),
          window(1010, 285, 300, 250, 'app'), text(1160, 335, '노션 DB', 28),
          rect(1035, 360, 250, 44, '#fff', LINE, 1, 4), rect(1035, 412, 250, 44, ACCENT_TINT, ACCENT, 3, 4),
          text(1050, 443, '새 일 · 박부장', 24, 800, ACCENT, anchor='start'), rect(1035, 464, 250, 44, '#fff', LINE, 1, 4),
          arrow('M1330 434H1440', 1380, 434, 1440, 434), rect(1345, 395, 80, 0, '#fff'),
          text(1400, 405, '알림 한 줄', 26, 800, ACCENT),
          mascot(1470, 330, .8), desk(1440, 470, 330, None, body_h=70),
          text(1620, 305, 'z Z', 40, 800, MUTED) , text(1620, 590, '알림이 올 때만 깨어남', 29, 700, ACCENT) if False else '',
          text(1600, 612, '알림이 올 때만 깨어남', 31, 800, ACCENT)]
    # bottom: 30 min limit
    b += [rect(1010, 640, 730, 110, '#fff', ACCENT, 3, 16), '<circle cx="1068" cy="695" r="30" fill="#fff" stroke="#1273c4" stroke-width="5"/>',
          f'<path d="M1068 675V695L1084 705" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>',
          text(1120, 683, '감시는 한 번에 최대 30분', 31, 800, anchor='start'), text(1120, 726, '끝나면 Claude 가 다시 켬', 28, 600, MUTED, anchor='start'),
          badge(1010, 640, 3)]
    write('a7-monitor.svg', b, '10초마다 일이 왔는지 묻는 방식과 일이 생길 때만 알림 한 줄로 깨우는 모니터 도구의 차이')


def awake_flow():
    b = []
    xs = [40, 480, 920, 1360]
    for i, x in enumerate(xs):
        b.append(rect(x, 215, 392, 520, '#fff', LINE2, 2, 20))
        if i < 3:
            b.append(arrow(f'M{x + 398} 470H{xs[i + 1] - 6}', x + 400, 470, xs[i + 1] - 6, 470))
    # 1 status
    b += [text(236, 280, '상태 바꾸기', 36, 800), badge(40, 215, 1),
          chip(70, 330, '시작 전', 'todo', 180), arrow('M160 385V430', 160, 400, 160, 430, INK) if False else '',
          chip(190, 395, '진행 중', 'doing', 180), mascot(112, 505, .85), text(236, 700, '내 일이면 바로 시작', 28, 700, MUTED)]
    # 2 read body
    b += [text(676, 280, '페이지 본문 읽기', 36, 800), badge(480, 215, 2),
          rect(525, 320, 300, 340, '#fff', LINE, 2, 10)]
    for i, s in enumerate(['배경', '세부 작업', '컨셉 · 키워드', '참고']):
        b += [text(550, 378 + i * 72, s, 29, 800, anchor='start'), rule(550, 394 + i * 72, 800, 394 + i * 72, LINE, 2), rule(550, 410 + i * 72, 730, 410 + i * 72, LINE, 2)]
    
    # 3 outputs
    b += [text(1116, 280, '역할별 결과물', 36, 800), badge(920, 215, 3),
          tile(955, 325, 'docx', '구글 닥스', ico_logo('word.svg'), w=322, h=90, size=30),
          tile(955, 430, 'xlsx', '구글 시트', ico_logo('excel.svg'), w=322, h=90, size=30),
          tile(955, 535, '메일', '지메일', ico_brand('gmail'), w=322, h=90, size=30),
          text(1116, 690, '1부와 같은 방식', 28, 700, MUTED)]
    # 4 done
    b += [text(1556, 280, '완료와 링크', 36, 800), badge(1360, 215, 4),
          chip(1415, 340, '완료', 'done', 160), rect(1395, 420, 330, 150, '#fff', LINE, 2, 10),
          text(1415, 465, '메모', 26, 600, MUTED, anchor='start'),
          text(1415, 520, 'docs.google.com/…', 28, 700, ACCENT, anchor='start', family=MONO),
          check(1690, 640, 34), text(1556, 700, '결과 링크를 메모에', 28, 700, MUTED)]
    write('a7-awake-flow.svg', b, '담당자가 깨어난 뒤 상태 바꾸기 페이지 본문 읽기 역할별 결과물 완료와 링크 순서')


# ---------------------------------------------------------------- 1부 실습 목업 (shot 화면)

def notion_card_chrome(w, h, title, url='notion.so'):
    return [rect(4, 4, w - 8, h - 8, r=13), rect(5, 5, w - 10, 62, '#f7f8fa', LINE, 1, 12),
            text(40, 46, '‹  ›  ↻', 27, 600, MUTED, anchor='start'), rect(190, 17, w - 230, 38, '#fff', LINE, 1, 10),
            text(222, 44, url, 23, 600, MUTED, anchor='start'), text(46, 120, title, 0, 600)]


def shot_template():
    w, h = 900, 840
    b = [rect(4, 4, w - 8, h - 8, r=13), rect(5, 5, w - 10, 62, '#f7f8fa', LINE, 1, 12),
         text(40, 46, '‹  ›  ↻', 27, 600, MUTED, anchor='start'), rect(190, 17, w - 230, 38, '#fff', LINE, 1, 10),
         text(222, 44, 'notion.so/7회차-1부', 23, 600, MUTED, anchor='start'),
         text(50, 120, '7회차 1부 · PM 에이전트 실습', 28, 800, anchor='start'),
         rect(640, 84, 200, 54, ACCENT, ACCENT, 0, 10), text(740, 120, '복제', 30, 800, '#fff'),
         text(60, 262, '7회차 1부 · PM', 60, 800, anchor='start'), text(60, 332, '에이전트 실습', 60, 800, anchor='start')]
    # table preview
    b += [rect(60, 410, 780, 56, '#f7f8fa', LINE, 1, 4), text(80, 446, 'task', 25, 600, MUTED, anchor='start'),
          text(400, 446, '유형', 25, 600, MUTED, anchor='start'), text(560, 446, '상태', 25, 600, MUTED, anchor='start'),
          text(700, 446, '마감일', 25, 600, MUTED, anchor='start')]
    for i in range(4):
        y = 466 + i * 62
        b += [rule(60, y + 62, 840, y + 62, LINE, 1), rect(80, y + 20, 200 + (i % 2) * 40, 18, '#e8e8e8', '#e8e8e8', 0, 4),
              rect(400, y + 14, 80, 32, '#e8e8e8', '#e8e8e8', 0, 6), rect(560, y + 14, 100, 32, '#e8e8e8', '#e8e8e8', 0, 16),
              rect(700, y + 20, 100, 18, '#e8e8e8', '#e8e8e8', 0, 4)]
    write('a7-notion-template.svg', b, '노션에 공유된 7회차 1부 템플릿 페이지의 복제 버튼', w, h)


def shot_connect():
    w, h = 900, 840
    b = [rect(4, 4, w - 8, h - 8, r=13), rect(5, 5, w - 10, 62, '#f7f8fa', LINE, 1, 12),
         text(40, 46, '‹  ›  ↻', 27, 600, MUTED, anchor='start'), rect(190, 17, w - 230, 38, '#fff', LINE, 1, 10),
         text(222, 44, 'notion.so', 23, 600, MUTED, anchor='start'),
         rect(5, 68, 230, 767, '#fff', LINE, 1, 0), text(26, 112, '내 워크스페이스', 22, 800, anchor='start'),
         text(26, 190, '개인 페이지', 22, 600, MUTED, anchor='start'), doc(26, 214, 20, shadow=False),
         text(58, 234, '대시보드', 24, 600, anchor='start'), doc(26, 262, 20, accent=ACCENT, stroke=ACCENT, shadow=False),
         text(58, 282, '7회차 1부', 24, 800, ACCENT, anchor='start'),
         text(270, 120, '7회차 1부 · PM 에이전트 실습', 24, 800, anchor='start'), text(842, 124, '···', 36, 800, anchor='end'), badge(790, 150, 2),
         text(270, 330, '7회차 1부', 62, 800, anchor='start')]
    # ... menu
    b += [rect(420, 150, 300, 330, shadow=True)]
    for i, s in enumerate(['링크 복사', '복제', '이동', '연결', '페이지 기록']):
        y = 200 + i * 62
        hi = s == '연결'
        if hi:
            b.append(rect(430, y - 30, 280, 56, '#eaf3fb', ACCENT, 3, 8))
        b.append(text(452, y + 8, s, 28, 800 if hi else 600, ACCENT if hi else INK, anchor='start'))
    b += [badge(414, 354, 3)]
    # connection list
    b += [rect(520, 470, 360, 290, shadow=True), text(548, 520, '연결', 28, 800, anchor='start'),
          rect(546, 540, 308, 48, '#fff', LINE, 2, 8), text(562, 572, '연결 검색', 24, 400, MUTED, anchor='start'),
          rect(536, 600, 330, 56, '#eaf3fb', ACCENT, 3, 8), text(552, 638, 'claude', 30, 800, ACCENT, anchor='start'),
          text(548, 720, '연결 관리', 24, 600, MUTED, anchor='start'), badge(870, 628, 4)]
    write('a7-notion-menu.svg', b, '복제한 7회차 1부 페이지의 점 세 개 메뉴에서 연결을 열어 claude 연결을 고르는 화면', w, h)


def shot_done():
    w, h = 1400, 840
    b = [rect(4, 4, w - 8, h - 8, r=13), rect(5, 5, w - 10, 62, '#f7f8fa', LINE, 1, 12),
         text(40, 46, '‹  ›  ↻', 27, 600, MUTED, anchor='start'), rect(190, 17, w - 230, 38, '#fff', LINE, 1, 10),
         text(222, 44, 'notion.so', 23, 600, MUTED, anchor='start'),
         text(40, 130, '7회차 1부 · PM 에이전트 실습', 36, 800, anchor='start'), text(40, 184, 'Work DB', 30, 800, anchor='start')]
    cols = [('task', 30), ('유형', 560), ('상태', 670), ('마감일', 810), ('메모', 930)]
    b.append(rect(20, 204, 1360, 52, '#f7f8fa', LINE, 1, 4))
    for c, x in cols:
        b.append(text(x + 12, 238, c, 24, 600, MUTED, anchor='start'))
    rows = [('월간 KPI 보고서 초안 작성', '문서', 'done', '11월 22일', '완료됨 — 에이전트가 건너뜀', False),
            ('주간 팀 미팅 안건 정리', '문서', 'done', '11월 22일', '완료됨 — 에이전트가 건너뜀', False),
            ('신제품 런칭 홍보 이메일 발송', '이메일', 'done', '11월 23일', 'mail.google.com/mail/…', True),
            ('이번달 업무 성과 정리 시트 작성', '문서', 'done', '11월 23일', 'docs.google.com/spreadsheets/…', True),
            ('거래처 담당자에게 프로젝트 진행 현황 이메일 발송', '이메일', 'done', '11월 23일', 'mail.google.com/mail/…', True),
            ('경쟁사 AI 도구 도입 사례 조사', '리서치', 'done', '11월 23일', 'docs.google.com/document/…', True),
            ('신규 고객사 온보딩 미팅 일정 조율', '미팅', 'done', '11월 24일', 'calendar.google.com/…', True),
            ('팀장님과 신규 프로젝트 킥오프 미팅 일정 확인', '미팅', 'done', '11월 25일', 'calendar.google.com/…', True),
            ('파트너사 협력 제안서 이메일 발송', '이메일', 'todo', '11월 30일', '다음 주 마감 — 이번엔 처리 안 함', False)]
    for i, (t, ty, st, d, memo, link) in enumerate(rows):
        y = 256 + i * 64
        lab = {'done': '완료', 'doing': '진행 중', 'todo': '시작 전'}[st]
        tsz = 21 if len(t) > 22 else 23
        b += [rule(20, y + 64, 1380, y + 64, LINE, 1), text(42, y + 41, t, tsz, 600, anchor='start'),
              type_chip(572, y + 14, ty, 22), chip(682, y + 12, lab, st, 124, 22),
              text(822, y + 41, d, 22, 400, anchor='start')]
        if link:
            b.append(text(942, y + 40, memo, 21, 600, ACCENT, anchor='start', family=MONO))
        else:
            b.append(text(942, y + 41, memo, 22, 600, MUTED, anchor='start'))
    write('a7-notion-done.svg', b, 'Work DB 표에서 상태가 완료로 바뀌고 메모 칸에 결과 링크가 남은 화면', w, h)


def manual_card(fname, title, lines, tools, out):
    w, h = 900, 840
    b = [rect(4, 4, w - 8, h - 8, '#fff', LINE, 2, 16), rect(5, 5, w - 10, 70, '#f7f8fa', LINE, 1, 14),
         doc(28, 20, 30, accent=ACCENT, shadow=False), text(78, 52, fname, 28, 700, anchor='start', family=MONO),
         badge(850, 40, 2),
         text(46, 150, f'# {title}', 38, 800, anchor='start')]
    for i, ln in enumerate(lines):
        y = 220 + i * 74
        b += [text(46, y, f'{i + 1}', 28, 800, ACCENT, anchor='start', family=MONO), text(92, y, ln, 29, 600, anchor='start')]
    # tool strip
    ty = 640
    b += [rule(40, ty - 30, w - 40, ty - 30, LINE, 2), text(46, ty + 6, '쓰는 도구', 25, 600, MUTED, anchor='start')]
    n = len(tools)
    tw_ = (w - 80 - (n - 1) * 16) / n
    for i, (lab, sub, ic) in enumerate(tools):
        b.append(tile(40 + i * (tw_ + 16), ty + 26, lab, sub, ic, w=tw_, h=104, size=26 if n > 1 else 30))
    b.append(badge(200, ty + 1, 3))
    write(out, b, f'{fname} 유형별 매뉴얼 파일과 이 유형이 쓰는 앞 회차 도구', w, h)


def manuals():
    cal = ico_brand('googlecalendar')
    manual_card('reference/meeting.md', '미팅 유형', ['마감일 날짜로 구글 캘린더에 일정 등록', '제목에 시간이 있으면 그 시각으로', '시간이 없으면 종일 일정으로', '결과 링크를 노션 메모에 남기기', '상태를 완료로 바꾸기'],
                [('gcal-cli', '3회차 · 구글 캘린더', cal)], 'a7-manual-meeting.svg')
    manual_card('reference/research.md', '리서치 유형', ['웹 조사로 자료 모으기', '네이버 데이터랩으로 검색 트렌드 확인', 'docx 스킬로 보고서 파일 만들기', '구글 드라이브에 올려 구글 닥스로 열기', '결과 링크를 메모에 남기고 상태 완료'],
                [('데이터랩', '4회차', ico_chart), ('docx', '1회차', ico_logo('word.svg')), ('gdrive-cli', '3회차', ico_brand('googledrive'))], 'a7-manual-research.svg')
    manual_card('reference/document.md', '문서 유형', ['xlsx 스킬로 표 파일 만들기', '구글 드라이브에 올려 구글 시트로 열기', '결과 링크를 노션 메모에 남기기', '상태를 완료로 바꾸기'],
                [('xlsx', '1회차', ico_logo('excel.svg')), ('gdrive-cli', '3회차', ico_brand('googledrive'))], 'a7-manual-document.svg')
    manual_card('reference/mail.md', '이메일 유형', ['지메일로 메일 발송', '받는 사람이 불명확하면 나에게 보내기', '본문은 html 로 작성', '결과 링크를 노션 메모에 남기기', '상태를 완료로 바꾸기'],
                [('gmail-cli', '3회차 · 지메일', ico_brand('gmail'))], 'a7-manual-mail.svg')


def main():
    before(); pm_flow(); routing(); pm_role(); staff(); monitor(); awake_flow()
    shot_template(); shot_connect(); shot_done(); manuals()
    print('A7 SVGs done')


if __name__ == '__main__':
    main()
