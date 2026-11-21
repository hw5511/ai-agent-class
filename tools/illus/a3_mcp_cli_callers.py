"""Classroom MCP path and CLI callable by AI or the student's own program."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from illuskit import *
from a3_svg_export import save

b = [text(435, 155, 'MCP · AI 앱과 도구의 연결 방식', 38),
     text(1330, 155, 'CLI · 프로그램을 실행하는 명령', 38)]
# Left: the actual AI/browser tool path used in class.
b += [desk(70, 660, 710, None, body_h=52), mascot(85, 510, 1.0),
      bubble(64, 335, 230, 100, '책 검색 요청', 30), badge(75, 315, 1)]
body = text(190, 80, 'Claude', 37) + text(190, 140, 'browser_navigate', 24, 600, MUTED)
body += text(190, 186, 'browser_click', 24, 600, MUTED)
b += [window(370, 360, 385, 295, 'app', 'MCP 도구', body),
      path('M258 530C295 530 310 530 340 530'),
      text(435, 775, '수업에서 쓰는 MCP · AI에게 요청', 29, 700)]
# Right: two different callers reaching the same executable.
b += [mascot(950, 325, .9), text(1060, 295, 'AI', 34),
      window(940, 570, 260, 160, 'browser', '나의 웹 앱', text(130, 62, '파일 추가', 30)),
      icon_cursor(1105, 685, 40), badge(940, 555, 2)]
cmd = text(185, 70, 'gws drive', 40, 800, '#fff', family=MONO)
cmd += text(185, 130, 'files list', 30, 600, '#d7dbe0', family=MONO)
b += [window(1335, 400, 380, 240, 'terminal', '같은 CLI', cmd),
      path('M1175 410C1240 410 1235 465 1300 465'),
      path('M1220 650C1265 650 1255 580 1300 580'),
      text(1330, 775, 'AI도 호출 · 내 도구도 호출', 31, 700)]
print(save('a3-mcp-cli-callers.svg', b))
