"""A6 pipeline concepts and realistic app mockups. No browser capture needed.

Pass --frames-dir to embed actual keyframes from the local Sonnet rehearsal.
The lecture stores only three small test-pattern frames, never a completed app.
"""
import argparse,base64,json
from a6_art import *
from a6_notion_mockups import chrome

def stage(x,title,body,n):
 return [window(x,285,495,400),text(x+247,342,title,36),badge(x+22,272,n),body]

def etl():
 b=[]
 b+=stage(45,'Extract · 추출',doc(135,385,110)+doc(285,432,110)+text(292,623,'진입점',38),1)
 b+=stage(648,'Transform · 변환',mascot(690,400,.55)+laptop(895,457,200)+text(895,623,'처리 로직',38),2)
 b+=stage(1250,'Load · 적재',folder(1400,406,200)+text(1497,623,'저장고',38),3)
 b += [arrow('M550 488H626',590,488,626,488),arrow('M1152 488H1228',1190,488,1228,488)]
 write_svg('a6-etl.svg',b,'진입점에서 데이터를 추출해 로직으로 변환하고 저장고에 적재하는 ETL')

def etl_shorts():
 b=[]
 b+=stage(45,'북마크한 쇼츠 링크',phone(218,362,125)+text(292,660,'URL 입력',34),1)
 b+=stage(648,'수집 · 프레임 · AI',laptop(685,407,210)+mascot(980,412,.47)+text(895,623,'영상 분석 · 요약',34),2)
 b+=stage(1250,'메모 DB',grid(1275,400,[205,225],[['제목','요약'],['영상 A','분석 내용'],['영상 B','분석 내용']],rh=67,size=27),3)
 b += [arrow('M550 488H626',590,488,626,488),arrow('M1152 488H1228',1190,488,1228,488)]
 write_svg('a6-etl-shorts.svg',b,'쇼츠 북마크 링크를 입력해 영상과 주요 프레임을 분석하고 메모 DB에 적재')

def print_mode():
 b=[window(60,260,500,420),text(310,320,'Electron 앱',37),rect(92,390,435,82,r=7),text(310,440,'영상 링크',32),
    rect(178,525,260,70,r=7),text(308,572,'분석하기',32),badge(40,248,1),
    arrow('M585 470H750',690,470,750,470),text(665,418,'요청',31,700,ACCENT),
    mascot(850,300,.9),desk(795,530,520,None,body_h=160),laptop(1030,427,230),
    text(1070,254,'claude -p',48,family=MONO),badge(1310,255,2),
    arrow('M1330 470H1460',1400,470,1460,470),doc(1500,365,180),
    text(1588,680,'응답 출력 후 종료',34),badge(1708,361,3)]
 write_svg('a6-print.svg',b,'Electron 앱이 claude -p를 호출해 요청하고 응답을 받은 뒤 후속 작업 실행')

def wrapper():
 b=[window(55,300,510,380),text(310,360,'호출 프로그램',38),text(310,460,'GWS · Claude Code',34),text(310,555,'입력 전달 · 응답 받기',29,600),badge(36,280,1),
    arrow('M590 485H710',650,485,710,485),
    laptop(755,350,380),text(950,280,'CLI 래핑',40),text(950,650,'--output-format json',30,800,family=MONO),badge(1165,350,2),
    folder(1370,320,250),text(1490,480,'JSON 결과',36),
    rect(1280,575,460,165),text(1510,630,'개발 · 개인: 구독 로그인',29),text(1510,698,'프로덕션: API',32),badge(1260,558,3)]
 write_svg('a6-wrapper.svg',b,'CLI 래핑으로 프로그램에 연결하는 Claude의 JSON 출력과 호출 환경 선택')

def structured():
 b=[window(55,240,760,455),text(435,300,'정형 데이터',42),badge(32,220,1),
    grid(95,350,[260,160,260],[['제목','길이','날짜'],['영상 A','9초','11월 21일'],['영상 B','15초','11월 22일']],rh=80,size=30),
    text(435,642,'코드의 추출 · 필터 · 정렬',34),
    window(980,240,760,455),text(1360,300,'비정형 데이터',42),badge(960,220,2),
    rect(1020,350,380,235,'#fff',LINE,2,8),
    '<circle cx="1125" cy="408" r="30" fill="#fff" stroke="#1273c4" stroke-width="4"/>',
    '<path d="M1040 565L1152 443L1245 530L1315 463L1380 564Z" fill="#cfe3f5" stroke="#1273c4" stroke-width="3"/>',
    mascot(1480,377,.65),text(1360,642,'AI의 이미지 해석 · 내용 요약',34)]
 write_svg('a6-structured.svg',b,'코드로 처리하는 정형 데이터와 AI로 해석하는 이미지 등 비정형 데이터')

def multimodal():
 b=[rect(55,230,465,280),text(285,285,'주요 프레임',36),
    rect(85,328,195,135,r=8),rect(305,328,185,135,r=8),
    '<path d="M100 444L163 362L223 420L255 382L267 444Z" fill="#cfe3f5" stroke="#1273c4" stroke-width="3"/>',
    text(396,412,'장면 2',30),badge(35,210,1),
    doc(120,580,125),doc(335,580,125),text(270,760,'메타데이터 · 자막',31),badge(35,585,2),
    arrow('M560 470H740',650,470,740,470),mascot(845,300,.9),desk(790,555,500,None,body_h=150),laptop(1010,460,240),
    arrow('M1300 475H1430',1380,475,1430,475),doc(1480,330,210),text(1585,680,'제목 · 요약 · 장면 설명',30),badge(1715,320,3)]
 write_svg('a6-multimodal.svg',b,'Sonnet이 주요 프레임을 하나씩 읽고 메타데이터와 자막을 함께 해석하는 영상 분석')

def image_frag(path,x,y,w,h):
 uri=base64.b64encode(Path(path).read_bytes()).decode()
 return rect(x,y,w,h,'#fff',LINE,1,2)+f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/jpeg;base64,{uri}" preserveAspectRatio="xMidYMid meet"/>'

def frames_panel(frames,result=None):
 b=[window(20,40,820,760),text(430,102,'주요 프레임',38)]
 for i,p in enumerate(frames):
  x=60+(i%2)*385;y=145+(i//2)*300
  timestamp=result['scenes']['frames'][i]['t'] if result else i*3
  b += [image_frag(p,x,y,350,205),text(x+175,y+248,f'{timestamp}초',30)]
 b += [window(900,40,870,760),text(1335,102,'Sonnet JSON 결과',38)]
 lines=['{','  "title": "합성 테스트 영상",','  "summary": "세 구간의 테스트 패턴",','  "scenes": [','    { "timestamp_sec": 0,','      "description": "컬러바" },','    { "timestamp_sec": 3,','      "description": "테스트 패턴" },','    { "timestamp_sec": 6,','      "description": "초록 배경과 도형" }','  ],','  "transcript_used": false','}']
 if result:
  subset={'scenes':[{'frame':x['frame'],'timestamp_sec':x['timestamp_sec']} for x in result['analysis']['scenes']],'transcript_used':result['analysis']['transcript_used']}
  lines=json.dumps(subset,ensure_ascii=False,indent=2).splitlines()
 for i,line in enumerate(lines):b.append(text(930,151+i*35,line,26,600,anchor='start'))
 write_svg('a6-pipeline-frames.svg',b,'실제 공개 영상의 세 주요 프레임과 Sonnet 구조화 출력 발췌 · Big Buck Bunny © Blender Foundation · CC BY 3.0 · https://peach.blender.org/')

def app(result=False,frames=None,run=None,saved=False):
 # The real rehearsal app uses ONE column, not an invented dashboard layout.
 b=[rect(300,4,1192,832,r=10),rect(301,5,1190,48,'#f7f8fa',LINE,1,10),text(326,37,'영상 분석 메모',24,600,anchor='start'),text(1460,37,'−  □  ×',24,600,anchor='end')]
 if result:
  title=run['analysis']['title'] if run else '합성 테스트 영상: 컬러바·패턴·단색 3구간'
  b += [rect(340,82,1110,548,r=8),text(366,134,'3. 분석 결과',35,800,anchor='start'),text(366,193,title,30,800,anchor='start')]
  for i,p in enumerate(frames):
   timestamp=run['scenes']['frames'][i]['t'] if run else i*3
   b += [image_frag(p,366+i*351,225,330,190),text(530+i*351,443,f't={timestamp}s',25,400,MUTED)]
  summary=['12초 분량의 짧은 영상으로, 흰 화면에서 시작해 초원에 서 있는','커다란 회색 토끼 캐릭터의 3D 애니메이션 장면으로 넘어갑니다.'] if run else ['9초 길이의 합성 테스트 영상입니다. 컬러바, 원색 줄무늬와 테스트 패턴,','초록 배경 위 노란 사각형으로 구성됩니다. 자막은 없습니다.']
  for i,line in enumerate(summary):b.append(text(366,500+i*43,line,28,400,anchor='start'))
  b += [rect(340,652,1110,144,r=8),text(366,703,'4. Notion 저장 상태',32,800,anchor='start'),text(366,759,'저장됨 · 서버 응답 확인' if saved else 'DB 연결 대기 · 저장 안 됨',28,700,MUTED,anchor='start')]
 else:
  b += [text(340,121,'영상 분석 메모',43,800,anchor='start'),rect(340,150,1110,318,r=8),text(366,196,'1. 영상 링크',32,800,anchor='start'),text(366,237,'YouTube / Shorts URL',25,600,anchor='start'),
       rect(366,251,1058,45,r=6),text(384,281,'https://www.youtube.com/watch?v=…',24,400,MUTED,anchor='start'),
       text(366,333,'테스트용 로컬 영상 경로',25,600,anchor='start'),rect(366,349,1058,42,r=6),
       rect(366,408,210,42,'#fff',ACCENT,2,6),text(471,438,'분석하기',25),rect(600,408,290,42,r=6),text(745,438,'최근 결과 불러오기',24),
       rect(340,490,1110,306,r=8),text(366,539,'2. 진행 상태',32,800,anchor='start')]
  labels=['영상 다운로드 / 메타데이터 / 자막','영상 파일 검사 (ffprobe)','장면 전환 감지 / 주요 프레임','Sonnet 분석 (claude -p)','Notion 메모 DB 저장','결과 파일 기록']
  for i,label in enumerate(labels):
   yy=580+i*36;b += [text(366,yy,label,24,600,anchor='start'),text(1420,yy,'대기',24,600,MUTED,anchor='end'),rule(366,yy+10,1424,yy+10,LINE,1)]
 write_svg('a6-electron-'+('result' if result else 'app')+'.svg',b,'Electron 영상 분석 메모 앱의 '+('실제 로컬 분석 결과와 저장 대기 상태' if result else 'URL 입력과 단계별 진행 화면'))

def memo(saved=False):
 b=chrome();b += [text(345,240,'대시보드',61,800,anchor='start'),text(345,326,'메모',39,800,anchor='start'),text(345,386,'전체',27,800,anchor='start'),
 grid(335,420,[610,360,440],[['제목','영상URL','요약'],['3D 애니메이션 토끼 장면…','download.blender.org/…','흰 화면에서 초원의 토끼…'] if saved else ['','','']],rh=82,size=25),text(350,670,'＋ 새 페이지',28,400,MUTED,anchor='start')]
 write_svg('a6-notion-memo.svg',b,'메모 DB의 공개 영상 분석 저장 행' if saved else '메모 DB 저장을 확인할 노션 표의 빈 레이아웃 예시')

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--frames-dir',required=True);parser.add_argument('--result-json');parser.add_argument('--saved',action='store_true');a=parser.parse_args()
 frames=sorted(Path(a.frames_dir).glob('frame_*.jpg'))[:3]
 assert len(frames)==3
 run=json.loads(Path(a.result_json).read_text(encoding='utf-8')) if a.result_json else None
 etl();etl_shorts();print_mode();wrapper();structured();multimodal();frames_panel(frames,run);app(False,frames,run,a.saved);app(True,frames,run,a.saved);memo(a.saved)
 print('A6 pipeline SVGs: 10')
