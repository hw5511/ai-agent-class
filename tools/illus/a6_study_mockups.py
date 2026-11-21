"""Study-note demo screens drawn from actual Sonnet output and local DOM."""
from a6_art import *
from a6_notion_mockups import chrome,notion_table

def frame(title):
 return [rect(270,4,1252,832,r=10),rect(271,5,1250,48,'#f7f8fa',LINE,1,10),text(297,37,title,24,600,anchor='start'),text(1490,37,'−  □  ×',24,600,anchor='end')]

def folder_scene():
 b=frame('samples')
 b += [text(315,110,'새로 만들기    정렬    보기',27,600,anchor='start'),rect(315,140,1160,55,r=6),text(340,178,'notion-class  ›  study-note  ›  samples',26,600,MUTED,anchor='start'),
       text(323,258,'이름',25,600,MUTED,anchor='start'),text(1210,258,'유형',25,600,MUTED,anchor='start'),rule(315,280,1475,280),
       doc(330,316,36,shadow=False),text(394,351,'파이썬_리스트vs딕셔너리_강의메모_1121.txt',29,600,anchor='start'),text(1220,351,'텍스트 문서',25,400,MUTED,anchor='start')]
 write_svg('a6-study-folder.svg',b,'샘플 강의 메모 TXT가 있는 samples 폴더 열기 목업')

def note_scene():
 b=frame('파이썬_리스트vs딕셔너리_강의메모_1121.txt - 메모장')
 b += [text(310,100,'파일    편집    보기',26,500,anchor='start')]
 lines=['11/21 파이썬 기초 3주차?? 4주차?? 아무튼 자료구조',
        '오늘 리스트 vs 딕트',
        '리스트 = [] 대괄호, 순서있음 인덱스로 접근 a[0]',
        '딕트 = {} 중괄호 key:value 쌍. 키로 꺼냄 d["name"]',
        '',
        'pop(0) 느리다는데 왜지? 다 밀어야 해서? deque??',
        'sort() vs sorted() 어느 게 원본 바꾸는 거였지',
        '',
        '딕트 키는 리스트 안 됨. hashable 정확히 뭔지 모르겠음',
        '딕트 순서 유지 3.6? 3.7? -> 확인필요',
        '',
        'TODO 복습: hashable, pop(0), sort vs sorted, 딕트 순서']
 for i,line in enumerate(lines):b.append(text(310,171+i*47,line,28,400,anchor='start'))
 write_svg('a6-study-source.svg',b,'불확실한 기억과 질문 및 짧은 메모가 섞인 샘플 수업 필기 발췌')

def upload():
 b=frame('Study Note Organizer')
 b += [text(310,111,'Study Note Organizer',41,800,anchor='start'),text(310,153,'수업 필기(.txt)를 올리면 마크다운 노트로 정리합니다.',25,400,MUTED,anchor='start'),
       rect(310,184,1160,85,r=6),text(330,219,'웹검색 차단됨 · 직접 참고 자료 사용',27,700,anchor='start'),text(330,252,'리허설에서는 알려진 공식 문서 URL 직접 읽기',24,400,MUTED,anchor='start'),
       rect(310,303,1160,195,r=8),text(890,358,'여기에 .txt / .md 파일을 끌어다 놓거나 아래 버튼으로 선택하세요',27,400),
       rect(777,397,230,55,r=6),text(892,435,'파일 선택',28),
       text(310,547,'선택한 파일: 파이썬_리스트vs딕셔너리_강의메모_1121.txt',27,600,anchor='start'),
       rect(310,583,180,58,r=6),text(400,623,'정리하기',29),text(310,705,'진행 상태',32,800,anchor='start'),
       text(310,759,'파일 읽기 · 참고 자료 · Sonnet 정리 · 검증 · Notion 저장',26,400,MUTED,anchor='start')]
 write_svg('a6-study-upload.svg',b,'Electron Study Note Organizer에서 실제 샘플 TXT 선택 후 정리하기 실행')

def bulb(x,y):
 return f'<g transform="translate({x} {y})"><path d="M0-19a19 19 0 1 1 0 38c-5-8-12-12-12-21a19 19 0 0 1 12-17Z" fill="#fff" stroke="#101113" stroke-width="3"/><path d="M-4 19H9M-3 25H7" stroke="#101113" stroke-width="3"/></g>'

def organized(notion=False):
 b=chrome('study') if notion else frame('Study Note Organizer')
 x=350 if notion else 310
 if notion:b += [text(x,210,'파이썬 자료구조: 리스트 vs 딕셔너리 (11/21)',45,800,anchor='start')]
 else:b += [text(x,118,'정리 결과',34,800,anchor='start'),text(x,185,'파이썬 자료구조: 리스트 vs 딕셔너리 (11/21)',41,800,anchor='start')]
 b += [text(x,275,'리스트 메서드',36,800,anchor='start'),text(x,327,'• append: 맨 뒤에 추가',29,400,anchor='start'),text(x,374,'• pop(0): 맨 앞 요소 · 느린 이유 확인 필요',29,400,anchor='start'),
       rule(x,420,x,649,LINE2,4),bulb(x+47,458),text(x+88,463,'추가 정보 · 직접 참고 자료',29,800,anchor='start'),
       text(x+32,520,'리스트 맨 앞에서 insert/pop을 하면 나머지 요소를 옮겨야 해서 느립니다.',28,400,anchor='start'),
       text(x+32,566,'양쪽 끝에서 추가·제거하는 큐에는 collections.deque를 안내합니다.',28,400,anchor='start'),
       text(x+32,616,'출처: Python Tutorial · Data Structures',27,600,ACCENT,anchor='start'),
       text(x,719,'정렬: sort() vs sorted()',36,800,anchor='start'),text(x,774,'• 어느 쪽이 원본을 바꾸는지 나중에 확인 (학생 메모)',28,400,anchor='start')]
 write_svg('a6-study-'+('notion-note' if notion else 'result')+'.svg',b,'정리한 수업 노트 중간에 배치한 전구 인용과 실제 참고 자료 출처')

def study_db():
 b=chrome('study');b += [text(345,240,'study',61,800,anchor='start'),text(345,355,'전체',27,800,anchor='start'),
       notion_table(335,400,[650,310,440],['Name','Subject','Source file'],[['파이썬 자료구조: 리스트 vs 딕셔너리…','파이썬 기초','파이썬_리스트vs딕셔너리…']]),text(350,570,'＋ 새 페이지',28,400,MUTED,anchor='start')]
 write_svg('a6-study-db.svg',b,'실제 study DB에 저장된 수업 노트 한 행의 제목 과목 원본 파일명')

if __name__=='__main__':
 folder_scene();note_scene();upload();organized();organized(True);study_db()
 print('A6 study mockup SVGs: 6')
