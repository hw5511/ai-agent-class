"""Static Notion mockups, drawn from the session 5 reference captures.

Rows are explicitly teaching examples, never claimed as live server results.
No browser automation is used by this worker.
"""
from a6_art import *

def chrome(title='대시보드'):
    return [rect(4,4,1784,832,r=13),rect(5,5,1782,62,'#f7f8fa',LINE,1,12),
        text(46,46,'‹  ›  ↻',27,600,MUTED,anchor='start'),
        rect(235,17,1300,38,'#fff',LINE,1,10),text(270,44,'notion.so',24,600,MUTED,anchor='start'),
        rect(5,68,274,767,'#fff',LINE,1,0),text(30,112,'N  WOOHEE',26,800,anchor='start'),
        text(30,168,'검색',26,600,MUTED,anchor='start'),text(30,218,'홈',26,600,MUTED,anchor='start'),
        text(30,302,'개인 페이지',24,600,MUTED,anchor='start'),
        doc(30,334,20,shadow=False),text(64,356,'테스트 페이지',25,600,anchor='start'),doc(30,388,20,shadow=False),text(64,410,'대시보드',25,800,anchor='start'),
        text(30,470,'＋ 새 페이지',25,600,MUTED,anchor='start'),
        text(315,111,title,24,600,anchor='start'),text(1748,111,'···',34,800,anchor='end')]

def new_page():
    b=chrome('새 페이지')
    b += [rect(300,160,720,410,shadow=True),text(340,218,'추가',30,800,anchor='start'),
          text(340,295,'페이지',36,800,anchor='start'),text(340,365,'채팅',30,600,anchor='start'),
          text(340,435,'AI 노트',30,600,anchor='start'),text(340,505,'데이터베이스',30,600,anchor='start')]
    write_svg('a6-notion-new-page.svg',b,'노션 개인 페이지에서 새 페이지 추가 메뉴')

def dashboard():
    b=chrome()
    b += [text(500,300,'대시보드',76,800,anchor='start'),text(500,375,'비어 있는 페이지',28,400,MUTED,anchor='start')]
    write_svg('a6-notion-dashboard.svg',b,'제목이 대시보드인 새 개인 페이지')

def connection():
    b=chrome()
    b += [text(500,300,'대시보드',76,800,anchor='start'),
        rect(1190,145,550,602,shadow=True),text(1225,205,'연결',32,800,anchor='start'),
        rect(1220,238,485,60,'#fff',ACCENT,3,7),text(1240,280,'연결 검색',27,400,MUTED,anchor='start'),
        text(1225,352,'새 연결 추가하기',26,600,MUTED,anchor='start'),
        text(1225,420,'Bardeen',30,600,anchor='start'),text(1225,489,'Census',30,600,anchor='start'),
        text(1225,559,'claude',34,800,anchor='start'),rule(1225,598,1700,598),
        text(1225,650,'연결 관리',29,600,anchor='start'),text(1225,708,'개발자 포털',29,600,anchor='start')]
    write_svg('a6-notion-connect.svg',b,'대시보드 페이지의 연결 추가 목록에서 기존 claude 연결 선택')

PERSONAL=[['주간 보고서 작성','할 일','11월 24일','높음','업무'],['영어 단어 30개 외우기','진행 중','11월 22일','보통','공부'],['장보기','할 일','11월 23일','보통','집안일'],['병원 예약 전화하기','할 일','11월 25일','높음','개인'],['서랍 정리','완료','11월 20일','낮음','집안일']]
WORK=[['분기 매출 보고서 작성','진행 중','11월 27일','마케팅팀','김팀장'],['신규 거래처 계약서 검토','검토 중','11월 25일','거래처A','법무팀'],['고객 문의 응대 매뉴얼 정리','요청됨','12월 1일','고객지원','박대리'],['웹사이트 문구 수정','진행 중','11월 24일','마케팅팀','김팀장'],['지난달 비용 정산','완료','11월 20일','경영지원','']]

def notion_table(x,y,widths,headers,rows):
    # Notion's open grid, muted type headers and compact status/select chips.
    b=[];rh=60;left=x
    for j,(cw,head) in enumerate(zip(widths,headers)):
        if j:b.append(rule(left,y,left,y+rh*(len(rows)+1),LINE,1))
        if head=='상태':
            b.append(f'<circle cx="{left+25}" cy="{y+31}" r="10" fill="none" stroke="{MUTED}" stroke-width="3"/>')
        elif head in ['마감일','시작일','Date']:
            b += [rect(left+14,y+19,23,23,'#fff',MUTED,2,3),rule(left+14,y+26,left+37,y+26,MUTED,2)]
        elif head in ['우선순위','분류','프로젝트','Tags']:
            for yy in [y+23,y+31,y+39]:b.append(rule(left+14,yy,left+35,yy,MUTED,2))
        else:b.append(text(left+14,y+40,'Aa',24,600,MUTED,anchor='start'))
        b.append(text(left+53,y+40,head,25,600,MUTED,anchor='start'))
        for i,row in enumerate(rows):
            yy=y+(i+1)*rh;v=row[j]
            if head=='상태':
                fill='#dbeddb' if v=='완료' else '#d3e5ef' if v in ['진행 중','검토 중'] else '#e8e8e8'
                chipw=135 if len(v)>2 else 102
                b.append(rect(left+12,yy+14,chipw,34,fill,fill,0,17))
                b.append(f'<circle cx="{left+28}" cy="{yy+31}" r="6" fill="{GREEN if v=="완료" else ACCENT if v in ["진행 중","검토 중"] else MUTED}"/>')
                b.append(text(left+43,yy+40,v,24,600,anchor='start'))
            elif head in ['우선순위','분류','프로젝트','Tags']:
                chipw=max(65,len(v)*26+18)
                b.append(rect(left+12,yy+14,chipw,34,'#e8e8e8','#e8e8e8',0,5))
                b.append(text(left+22,yy+40,v,24,500,anchor='start'))
            else:
                if j==0:b.append(doc(left+14,yy+16,22,shadow=False))
                b.append(text(left+(50 if j==0 else 14),yy+41,v,26,600 if j==0 else 400,anchor='start'))
        left+=cw
    for i in range(len(rows)+1):b.append(rule(x,y+(i+1)*rh,x+sum(widths),y+(i+1)*rh,LINE,1))
    return ''.join(b)

def table_scene(work=False,test=False):
    b=chrome()
    title='업무 할일' if work else '개인 할일'
    b += [text(345,240,'대시보드',61,800,anchor='start'),text(345,326,title,39,800,anchor='start'),
          rect(345,365,26,23,'#fff',MUTED,2,1),rule(345,373,371,373,MUTED,2),rule(354,365,354,388,MUTED,1),text(384,386,'전체',27,800,anchor='start'),text(490,386,'＋',30,600,MUTED),
          text(1625,386,'새로 만들기',25,800,ACCENT,anchor='middle')]
    headers=['업무명','상태','마감일','프로젝트','요청자'] if work else ['할일','상태','마감일','우선순위','분류']
    rows=list(WORK if work else PERSONAL)
    if test: rows=[['테스트 할일','완료','11월 21일','보통','개인']]+PERSONAL[:4]
    b += [notion_table(335,412,[520,220,240,220,210],headers,rows),text(350,812,'＋ 새 페이지',26,400,MUTED,anchor='start')]
    write_svg('a6-notion-'+('work' if work else 'test' if test else 'personal')+'.svg',b,title+' DB의 실제 샘플 데이터 5개를 재현한 목업')

def views():
    b=chrome()
    b += [text(345,230,'개인할일',61,800,anchor='start'),text(345,304,'전체',28,800,anchor='start'),text(470,304,'＋',32,800,ACCENT),
          rect(485,325,660,430,shadow=True),text(520,382,'새 보기',35,800,anchor='start')]
    for i,label in enumerate(['표','보드','캘린더','리스트']):
        x=520+(i%2)*305; y=416+(i//2)*145
        b += [rect(x,y,280,115,r=8),text(x+140,y+70,label,34,700)]
    write_svg('a6-notion-views.svg',b,'노션 데이터베이스에서 새 보기의 레이아웃 선택')

if __name__=='__main__':
    new_page();dashboard();connection();table_scene();table_scene(work=True);table_scene(test=True);views()
    print('A6 Notion mockup SVGs: 7')
