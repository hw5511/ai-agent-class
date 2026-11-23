"""A web app's button invokes gws on the local server, which operates on Drive."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from illuskit import *
from a3_svg_export import save

b = [text(370, 215, '내가 누르는 웹 화면', 43),
     text(1000, 215, '내 컴퓨터의 서버', 39), text(1530, 215, 'Google Drive', 39)]
app = text(200, 65, '테스트', 37) + folder(45, 120, 95)
app += text(260, 168, '파일 업로드', 28)
app += icon_cursor(300, 180, 50)
b += [window(120, 350, 490, 360, 'browser', 'localhost', app), badge(110, 340, 1),
      desk(95, 720, 560, None, body_h=50)]
cmd = text(200, 80, 'gws drive', 41, 800, '#fff', family=MONO)
cmd += text(200, 145, '+upload', 33, 700, '#fff', family=MONO)
b += [window(780, 400, 430, 250, 'terminal', '버튼에 연결한 명령', cmd), badge(780, 386, 2),
      path('M640 540C680 540 695 540 740 540')]
b += [cloud(1530, 505, .72, shadow=False), folder(1415, 435, 225, '테스트', mono=False),
      doc(1500, 495, 65), badge(1675, 375, 3),
      path('M1235 540C1280 540 1300 540 1365 540'),
      text(1000, 775, '래핑 · CLI 명령을 실행하는 앱 만들기', 37)]
print(save('a3-mcp-cli-wrapping.svg', b))
