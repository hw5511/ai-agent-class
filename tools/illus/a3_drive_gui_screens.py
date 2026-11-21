"""Realistic mockups of the Sonnet 2026-11-21 rehearsal, not executable app code.

GUI reference: work/gui-1440-initial.png, gui-note-input.png, gui-note-saved.png,
gui-drive-change.png. Drive rows: work/drive-list-before.json and drive-rename.json.
Drive visual reference: work/drive-real-folder.png (same authenticated folder).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from illuskit import *
from a3_svg_export import save_sized

BASE = [('하위폴더', '-'), ('api.txt', '15 B'), ('메모.txt', '15 B'), ('외부생성.txt', '15 B'), ('한글 파일.txt', '6 B')]
GUI_NAME = '화면에서 만든 메모.txt'
DRIVE_NAME = '드라이브에서 바꾼 메모.txt'

def t(x,y,s,size=22,weight=500,fill=INK):
    return text(x,y,s,size,weight,fill,anchor='start')
def rect(x,y,w,h,r=12,fill='#fff',stroke='#e0e0e0'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def button(x,y,w,label,black=False,disabled=False):
    return rect(x,y,w,38,8,'#909090' if disabled else '#171717' if black else '#fff') + t(x+14,y+26,label,18,600,'#fff' if black or disabled else INK)
def field(x,y,w,label,filled=False):
    return rect(x,y,w,40,8) + t(x+14,y+27,label,18,500,INK if filled else '#858585')
def file_icon(x,y,isfolder=False):
    if isfolder: return f'<path d="M{x} {y}h10l5 5h13v20h-28z" fill="none" stroke="#737373" stroke-width="2"/>'
    return f'<path d="M{x} {y}h14l7 7v19h-21zM{x+14} {y}v7h7" fill="none" stroke="#737373" stroke-width="2"/>'
def bin_icon(x,y):
    return f'<g fill="none" stroke="#333" stroke-width="2"><path d="M{x} {y+5}h18m-13-5h8m-11 5v20h14V{y+5}m-10 5v10m6-10v10"/></g>'
def download(x,y):
    return f'<path d="M{x+9} {y}v16m-6-6 6 6 6-6m-15 3v8h18v-8" fill="none" stroke="#333" stroke-width="2"/>'

def gui(mode='initial'):
    rows = list(BASE)
    if mode == 'saved': rows.append((GUI_NAME,'36 B'))
    if mode == 'renamed': rows.insert(2,(DRIVE_NAME,'36 B'))
    b = [rect(0,0,1200,820,0), rect(35,18,1130,140,16),
         t(60,57,'구글 드라이브 「테스트」 폴더',24,700),
         t(60,95,'드라이브에서 바뀐 내용이 몇 초 안에 이 화면에 반영됩니다.',20,500,MUTED),
         t(60,134,f'마지막 확인 2026. 11. 21. 오후 11:10 · 항목 {len(rows)}개',18,500,MUTED),
         button(838,36,135,'실시간 연결',True), button(985,36,155,'드라이브에서 열기')]
    b += [rect(35,174,1130,360,16), t(60,213,'파일 목록',24,700),
          t(60,244,'삭제하면 휴지통으로 이동하며 드라이브에서 복구할 수 있습니다.',18,500,MUTED),
          button(991,194,149,'파일 올리기',True),
          t(70,286,'이름',20,600), t(650,286,'크기',20,600), t(790,286,'수정 시각',20,600), t(1082,286,'작업',20,600)]
    for i,(name,size) in enumerate(rows):
        y=302+i*36
        b += [f'<path d="M60 {y}H1140" stroke="#e5e5e5"/>', file_icon(72,y+8,name=='하위폴더'),
              t(115,y+27,name,20),t(650,y+27,size,18,500,MUTED),t(790,y+27,'오후 11:10',18,500,MUTED),bin_icon(1107,y+8)]
        if name!='하위폴더': b += [download(1063,y+8)]
    b += [rect(35,550,552,240,16), t(60,591,'새 폴더',23,700),
          t(60,624,'「테스트」 안에 하위 폴더를 만듭니다.',18,500,MUTED),
          field(60,651,370,'폴더 이름'), button(445,652,116,'만들기',disabled=True),
          rect(603,550,562,240,16),t(628,591,'새 텍스트 파일',23,700),
          t(628,624,'이름과 내용을 적으면 바로 드라이브에 저장합니다.',18,500,MUTED),
          field(628,642,512,GUI_NAME if mode=='input' else '파일 이름 (예: 메모.txt)',mode=='input'),
          field(628,690,512,'GUI에서 저장한 동기화 확인' if mode=='input' else '내용',mode=='input'),
          button(628,738,512,'저장',mode=='input',mode!='input')]
    return b

def drive(mode='initial'):
    rows=[('한글 파일.txt','6 B'),('메모.txt','15 B'),('api.txt','15 B'),('외부생성.txt','15 B')]
    if mode in ('saved','rename'): rows.insert(0,(GUI_NAME,'36 B'))
    if mode=='renamed': rows.insert(0,(DRIVE_NAME,'36 B'))
    b=[rect(0,0,1200,820,0, '#f8fafd'),
       logo_svg('googledrive.svg',24,25,45),
       t(78,57,'드라이브',28,500),rect(215,10,740,52,26,'#e9eef6','#e9eef6'),t(260,44,'Drive에서 답변 받기',21,500,MUTED),
       rect(17,77,110,54,18),t(38,112,'＋ 신규',22,500)]
    for y,s in [(170,'홈'),(218,'내 드라이브'),(282,'공유 문서함'),(330,'최근 문서함'),(378,'중요 문서함'),(449,'스팸'),(497,'휴지통'),(545,'저장용량')]:
        b += [t(45,y,s,21,500)]
    b += [rect(215,76,970,724,20),t(244,142,'테스트',28,500),t(244,182,'Date modified ↓',18,500,MUTED),
          rect(241,205,228,50,12,'#f0f4f9','#f0f4f9'),file_icon(255,217,True),t(295,238,'하위폴더',20)]
    for i,(name,size) in enumerate(rows):
        x=241+(i%4)*232
        y=282+(i//4)*243
        b += [rect(x,y,220,228,12,'#f0f4f9','#f0f4f9'),
              file_icon(x+14,y+16),t(x+47,y+36,name,14,600),
              f'<circle cx="{x+208}" cy="{y+23}" r="2" fill="#333"/><circle cx="{x+208}" cy="{y+29}" r="2" fill="#333"/><circle cx="{x+208}" cy="{y+35}" r="2" fill="#333"/>',
              rect(x+8,y+53,204,166,3,'#fff','#fff')]
        b += [f'<g transform="translate({x+84} {y+103})"><path d="M0 0h34l20 20v55a5 5 0 0 1-5 5H5a5 5 0 0 1-5-5z" fill="#3484ff"/><path d="M34 0v20h20M13 40h28M13 51h28M13 62h18" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>']
    if mode=='rename':
        b += ['<rect width="1200" height="820" fill="#000" opacity=".22"/>',rect(355,260,540,270,20),
              t(385,312,'이름 바꾸기',30,500),field(385,346,480,DRIVE_NAME,True),
              button(652,457,90,'취소'),button(758,457,107,'확인',True)]
    return b

for mode in ('initial','input','saved','renamed'):
    print(save_sized('a3-drive-gui-'+mode+'.svg',gui(mode),1200,820))
for mode in ('initial','saved','renamed'):
    print(save_sized('a3-drive-folder-'+mode+'.svg',drive(mode),1200,820))
