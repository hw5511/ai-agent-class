"""Session 3: the two book-search paths already seen in session 2."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from illuskit import *
from a3_svg_export import save

b = [text(440, 180, 'Playwright MCP', 46), text(1340, 180, 'book-search 스킬', 46)]
for x in (70, 960):
    b += [desk(x, 655, 730, None, body_h=55), mascot(x+22, 510, .95)]

page = (text(195, 60, 'Books to Scrape', 28) + doc(70, 100, 60)
        + doc(168, 100, 60) + doc(266, 100, 60)
        + text(195, 240, '카테고리 · 책 목록 · 상세', 23, 600, MUTED))
b += [window(325, 315, 460, 340, 'browser', 'books.toscrape.com', page),
      icon_cursor(620, 525, 55), badge(760, 300, 1),
      path('M210 480C240 480 260 480 295 480'),
      text(440, 770, 'AI가 도구 호출 · 브라우저 조작', 30, 700)]

rule = text(165, 60, 'SKILL.md', 30) + text(165, 114, '책 검색 명령 사용법', 25, 600, MUTED)
b += [window(1235, 275, 390, 190, 'app', 'book-search', rule), badge(1610, 264, 2)]
cmd = text(210, 65, 'book_search.py list', 25, 700, '#fff', family=MONO)
cmd += text(210, 112, 'Fiction --page 3', 25, 700, '#fff', family=MONO)
b += [window(1235, 485, 390, 170, 'terminal', 'CLI', cmd),
      path('M1100 480C1140 480 1160 555 1205 555'),
      text(1340, 770, '사용법을 읽은 AI가 CLI 실행', 30, 700)]
print(save('a3-mcp-cli-recall.svg', b))
