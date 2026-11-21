"""A6 vector content, reusing the approved A5 illuskit vocabulary.

Text is outlined with the installed Pretendard font so img SVGs never depend
on browser font loading. Editable source text stays in the generator.
"""
import os
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from illuskit import *
from a5_parts import rect, rule, grid, arrow

FONT_DIR = Path(os.environ.get('A6_FONT_DIR', str(Path.home()/'AppData/Local/Microsoft/Windows/Fonts')))
FONTS = {}
for weight, name in [(400, 'Regular'), (600, 'SemiBold'), (800, 'Bold')]:
    FONTS[weight] = TTFont(FONT_DIR / f'Pretendard-{name}.ttf')

def write_svg(name, body, title):
    raw = svg(body, title)
    root = ET.fromstring(raw)
    ns = '{http://www.w3.org/2000/svg}'
    ET.register_namespace('', ns[1:-1])
    root.set('role', 'img')
    root.set('aria-label', title)
    root.insert(0, ET.Element(ns+'title'))
    root[0].text = title
    # Outlines are artwork, not a redistributed font file.
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag != ns+'text':
                continue
            value = ''.join(child.itertext())
            weight = int(child.get('font-weight', '600'))
            font = FONTS[800 if weight >= 700 else 600 if weight >= 500 else 400]
            cmap, gs = font.getBestCmap(), font.getGlyphSet()
            size = float(child.get('font-size', '30'))
            scale = size / font['head'].unitsPerEm
            advances = [font['hmtx'][cmap.get(ord(c), '.notdef')][0] for c in value]
            total = sum(advances)*scale
            x, y = float(child.get('x','0')), float(child.get('y','0'))
            anchor = child.get('text-anchor','start')
            if anchor == 'middle': x -= total/2
            elif anchor == 'end': x -= total
            group = ET.Element(ns+'g', {'aria-label':value})
            if child.get('transform'): group.set('transform', child.get('transform'))
            for c, advance in zip(value, advances):
                glyph = cmap.get(ord(c), '.notdef')
                pen = SVGPathPen(gs)
                gs[glyph].draw(pen)
                if pen.getCommands():
                    ET.SubElement(group, ns+'path', {'d':pen.getCommands(), 'fill':child.get('fill', INK),
                        'transform':f'translate({x:.3f} {y:.3f}) scale({scale:.6f} {-scale:.6f})'})
                x += advance*scale
            idx = list(parent).index(child)
            parent.remove(child)
            parent.insert(idx, group)
    target = Path(OUT_DIR)/name
    target.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(target, encoding='utf-8', xml_declaration=True)
    return target

def note_sheet(x,y,title,lines,w=560):
    b = rect(x,y,w,360,shadow=True)+text(x+36,y+59,title,37,800,anchor='start')
    for i,line in enumerate(lines):
        b += rule(x+32,y+90+i*64,x+w-32,y+90+i*64,LINE,1)
        b += text(x+38,y+132+i*64,line,29,600,anchor='start')
    return b

def purpose():
    b = [mascot(98,368,.72),desk(60,590,700,None,body_h=130),
         laptop(250,455,250),folder(555,482,140),text(625,585,'개인',28),
         note_sheet(260,124,'개인 할일',['장보기 · 운동 · 병원 예약','상태 · 마감일 · 분류','내 생활의 일정']),badge(213,154,1),
         mascot(978,368,.72),desk(940,590,760,None,body_h=130),
         laptop(1118,455,250),folder(1470,482,140),text(1540,585,'업무',28),
         note_sheet(1130,124,'업무 할일',['제안서 · 견적서 · 주간 보고','프로젝트 · 요청자 · 검토 중','업무별 진행 상황']),badge(1083,154,2)]
    write_svg('a6-purpose.svg',b,'개인 일정과 업무 진행에 따라 달라지는 DB 속성')

def schema():
    b=[mascot(80,385,.8),desk(45,620,510,None,body_h=120),laptop(280,468,240),
       note_sheet(580,130,'개인할일 스키마',['할일  제목','상태  상태  할 일 / 진행 중 / 완료','마감일  날짜'],w=800),badge(550,160,1),
       arrow('M1100 510C1100 560 1100 570 1100 610',1100,570,1100,610),
       grid(580,625,[360,275,275],[['할일','상태','마감일'],['병원 예약','할 일','11월 24일']],rh=64,size=29),badge(1530,656,2),
       text(755,560,'속성 이름 · 타입 · 선택값',34,800,ACCENT)]
    write_svg('a6-schema.svg',b,'스키마의 속성 이름과 타입 및 선택값으로 작성하는 데이터 한 행')

def schema_data():
    b=[rect(100,180,700,165,shadow=True),text(450,235,'스키마',38),
       grid(125,263,[260,200,190],[['할일 · 제목','상태 · 상태','마감일 · 날짜']],rh=64,size=27),badge(70,218,1),
       folder(300,520,220,'개인할일',mono=False),
       arrow('M820 290C865 290 865 290 920 290',865,290,920,290),
       grid(940,230,[340,210,190],[['할일','상태','마감일'],['병원 예약','할 일','11월 24일'],['장보기','진행 중','11월 22일'],['독서','완료','11월 20일']],rh=92,size=30),badge(915,188,2),
       doc(1040,655,90),doc(1170,655,90),doc(1300,655,90),text(1430,716,'행마다 다른 값',32,600,anchor='start')]
    write_svg('a6-schema-data.svg',b,'같은 스키마에 서로 다른 할일 데이터를 기록한 세 행')

def types_basic():
    b=[]
    data=[('제목','할일','병원 예약'),('텍스트','메모','오전 진료'),('숫자','예상 시간','30'),('날짜','마감일','11월 24일')]
    for i,(kind,prop,value) in enumerate(data):
        x=52+i*440
        b += [window(x,205,410,490),text(x+205,267,kind,40),badge(x+27,196,i+1),
              text(x+32,335,prop,28,600,MUTED,anchor='start')]
        if kind=='날짜':
            b += [rect(x+26,365,358,252,r=8),text(x+205,407,'2026년 11월',29)]
            for j in range(21):
                xx=x+55+(j%7)*48; yy=450+(j//7)*57
                if j==16: b.append(rect(xx-19,yy-29,39,40,'#fff',ACCENT,3,4))
                b.append(text(xx,yy,str(j+8),25,600))
        elif kind=='숫자':
            b += [rect(x+26,365,358,100,r=8),text(x+352,431,value,56,800,anchor='end'),
                  text(x+205,552,'합계 · 비교 · 정렬',30,600,MUTED)]
        else:
            b += [rect(x+26,365,358,100,r=8),text(x+49,430,value,37,800,anchor='start'),
                  text(x+205,552,'DB 항목 이름' if kind=='제목' else '자유롭게 적는 내용',30,600,MUTED)]
    write_svg('a6-types-basic.svg',b,'노션의 제목 텍스트 숫자 날짜 속성에 맞는 입력값')

def types_options():
    b=[]
    for i,(title,prop) in enumerate([('선택','우선순위'),('상태','진행 단계'),('체크박스','완료 여부')]):
        x=65+i*575
        b += [window(x,210,515,490),text(x+257,276,title,42),badge(x+25,200,i+1),text(x+32,345,prop,30,600,MUTED,anchor='start')]
        if i<2:
            options=['높음','보통','낮음'] if i==0 else ['할 일','진행 중','완료']
            for j,label in enumerate(options):
                b += [rect(x+32,376+j*82,450,64,r=7),text(x+72,419+j*82,label,33,700,anchor='start')]
                if j==1: b.append(check(x+440,408+j*82,18))
        else:
            b += [rect(x+48,405,52,52,r=6),text(x+135,444,'미완료',35,700,anchor='start'),
                  rect(x+48,520,52,52,'#fff',ACCENT,3,6),check(x+74,546,23),text(x+135,559,'완료',35,700,anchor='start')]
    write_svg('a6-types-options.svg',b,'정해진 값 하나를 고르는 선택과 진행 단계를 나타내는 상태 및 체크박스')

if __name__=='__main__':
    purpose(); schema(); schema_data(); types_basic(); types_options()
    print('A6 concept SVGs: 5')
