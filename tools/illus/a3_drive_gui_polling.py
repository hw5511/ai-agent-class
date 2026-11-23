"""Drive is read every four seconds; a changed list is pushed to the open GUI."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from illuskit import *
from a3_svg_export import save

b = [text(320, 215, '드라이브의 테스트 폴더', 40),
     text(910, 215, '내 컴퓨터의 서버', 40), text(1510, 215, '열어 둔 웹 GUI', 40)]
b += [cloud(310, 490, .68, shadow=False), folder(205, 410, 210, '테스트', mono=False),
      doc(280, 474, 65)]
cmd = text(180, 68, 'gws drive files list', 26, 700, '#fff', family=MONO)
cmd += text(180, 133, '4초마다 다시 읽기', 31, 700, '#fff')
b += [window(715, 375, 390, 255, 'terminal', '폴더 목록 확인', cmd), badge(715, 360, 1),
      path('M690 465C635 465 590 465 530 465'),
      path('M530 570C590 570 630 570 685 570', color=GREEN)]
body = text(180, 70, '파일 목록', 34) + doc(35, 105, 50)
body += text(215, 145, '수정된 이름', 29)
b += [window(1315, 375, 390, 285, 'browser', 'localhost', body), badge(1315, 360, 2),
      path('M1135 510C1180 510 1210 510 1275 510', color=GREEN),
      text(1200, 455, '변경 알림', 28, 700, MUTED),
      text(895, 760, '짧은 간격으로 계속 확인하는 방식의 실시간', 39)]
print(save('a3-drive-gui-polling.svg', b))
