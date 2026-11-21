"""Advanced session 8 concept illustrations: UI kits, KRDS, design systems, shadcn, Remotion, earshot, agy login, parallel shorts."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from illuskit import *
from a5_parts import rect, soft_zone, arrow, rule, code


def tile(x, y, w, h, label, sub=None, fill="#fff", stroke=LINE, lsize=34, color=INK):
    out = [rect(x, y, w, h, fill, stroke, 2, 16, shadow=True)]
    if sub:
        out.append(text(x + w / 2, y + h / 2 - 4, label, lsize, 800, color))
        out.append(text(x + w / 2, y + h / 2 + 34, sub, 24, 600, MUTED))
    else:
        out.append(text(x + w / 2, y + h / 2 + lsize * 0.35, label, lsize, 800, color))
    return "".join(out)


def mini_button(x, y, w=150, label="버튼", fill=ACCENT, color="#fff"):
    return rect(x, y, w, 52, fill, fill, 0, 12) + text(x + w / 2, y + 35, label, 24, 800, color)


def mini_input(x, y, w=210, label="이름"):
    return rect(x, y, w, 52, "#fff", LINE, 2, 10) + text(x + 16, y + 34, label, 22, 600, MUTED, anchor="start")


# 1. library vs ui kit -------------------------------------------------------------------------
b = [soft_zone(35, 120, 840, 665, WARM_ZONE), soft_zone(910, 120, 845, 665)]
b += [text(95, 195, "라이브러리", 46, anchor="start"), text(965, 195, "UI 키트", 46, anchor="start")]
b += [text(95, 245, "남이 써둔 코드", 28, 600, MUTED, anchor="start"), text(965, 245, "남이 만들어둔 화면 부품", 28, 600, MUTED, anchor="start")]
b += [rect(95, 300, 720, 360, shadow=True)]
b += [code(135, 365, ["import { format } from 'date-fns'", "", "format(today, 'yyyy-MM-dd')", "// 날짜 계산은 남이 써둔 코드가 한다"], 29, 52)]
b += [mascot(560, 560, .6), badge(790, 322, 1)]
b += [rect(965, 300, 720, 360, shadow=True)]
b += [mini_button(1005, 340, 170, "저장"), rect(1195, 340, 170, 52, "#fff", INK, 3, 12) + text(1280, 375, "취소", 24, 800, INK), mini_input(1385, 340, 260, "검색")]
b += [rect(1005, 420, 300, 190, "#fff", LINE, 2, 14), text(1155, 465, "카드", 28, 800), rule(1035, 485, 1275, 485), rule(1035, 530, 1245, 530), rule(1035, 565, 1215, 565)]
b += [rect(1330, 420, 315, 190, "#fff", LINE, 2, 14)]
for i, w_ in enumerate([300, 300, 300]):
    pass
for r_ in range(1, 4):
    b.append(rule(1330, 420 + r_ * 47, 1645, 420 + r_ * 47))
b += [rule(1450, 420, 1450, 610), rule(1550, 420, 1550, 610), badge(1650, 322, 2)]
b += [text(455, 740, "코드를 가져다 쓴다", 30, 700, ACCENT), text(1325, 740, "버튼 · 입력창 · 표를 가져다 쓴다", 30, 700, ACCENT), badge(1655, 700, 3)]
save("a8-kit-library-vs-ui.svg", b, "A8 a library is code someone wrote; a UI kit is screen parts someone built")

# 2. KRDS --------------------------------------------------------------------------------------
rows = [("디자인 원칙", "디지털 정부서비스 UI/UX 의 방향성과 설계 기준", ACCENT),
        ("스타일", "색상 · 타이포그래피 · 형태 · 레이아웃 · 아이콘", ACCENT_DARK),
        ("컴포넌트", "버튼 · 입력 · 탐색 · 피드백 같은 가장 작은 화면 단위", ACCENT),
        ("기본 패턴", "입력 폼 · 오류 · 첨부파일 · 필터링처럼 반복되는 묶음", ACCENT_DARK),
        ("서비스 패턴", "로그인 · 검색 · 신청처럼 사용자 여정 기반 설계", ACCENT)]
b = []
for i, (t, s, c) in enumerate(rows):
    y = 150 + i * 118
    b += [rect(95, y, 1000, 98, "#fff", c, 4, 16, shadow=True), text(135, y + 62, t, 40, 800, c, anchor="start"), text(380, y + 60, s, 26, 600, MUTED, anchor="start")]
    b.append(badge(1070, y + 8, i + 1) if i < 4 else "")
b += [soft_zone(1170, 150, 585, 570), text(1462, 215, "개발자에게 주는 것", 36), text(1462, 255, "krds.go.kr · GitHub", 24, 600, MUTED)]
b += [rect(1215, 295, 495, 90, "#fff", LINE, 2, 14), text(1462, 352, "디자인 토큰 (코드로 정의한 값)", 26, 700)]
b += [rect(1215, 405, 495, 90, "#fff", LINE, 2, 14), text(1462, 462, "HTML 컴포넌트 키트", 28, 700)]
b += [rect(1215, 515, 495, 90, INK, INK, 0, 14), text(1462, 572, "npm install krds-uiux", 28, 700, "#fff", family=MONO)]
b += [text(1462, 665, "Figma 리소스 · 튜토리얼 · 체크리스트", 24, 600, MUTED)]
save("a8-krds-structure.svg", b, "A8 KRDS structure: principles, styles, components, patterns + developer kit")

# 3. three design systems -----------------------------------------------------------------------
cols = [("당근 SEED", "SEED", "당근 제품을 위한 통합된 디자인 언어", ["하나의 토큰 소스에서 React · iOS · Android", "Figma 연동 · CLI 로 컴포넌트 추가", "Apache-2.0"], "seed-design.io"),
        ("원티드 Montage", "Montage", "Wanted Lab Design System for Web", ["@montage-ui/core 컴포넌트 라이브러리", "테마 토큰 · 아이콘 · MCP 서버", "MIT"], "montage.wanted.co.kr"),
        ("토스 TDS", "TDS", "토스 제품이 공통으로 쓰는 디자인 시스템", ["수백 개 컴포넌트와 템플릿", "앱인토스 서비스 안에서 쓰도록 허가", "토스 라이선스"], "tossmini-docs.toss.im")]
b = []
for i, (name, short, line1, pts, url) in enumerate(cols):
    x = 70 + i * 570
    b += [rect(x, 140, 530, 620, "#fff", LINE, 2, 22, shadow=True)]
    b += [rect(x + 35, 175, 190, 80, ACCENT, ACCENT, 0, 16), text(x + 130, 228, short, 30, 800, "#fff"), text(x + 245, 232, name, 32, 800, INK, anchor="start")]
    b += [text(x + 35, 305, line1, 25, 700, INK, anchor="start")]
    b += [rule(x + 35, 330, x + 495, 330)]
    for j, p in enumerate(pts):
        b += [rect(x + 40, 375 + j * 88, 14, 14, ACCENT, ACCENT, 0, 7), text(x + 70, 391 + j * 88, p, 24, 600, MUTED, anchor="start")]
    b += [text(x + 35, 715, url, 24, 700, ACCENT, anchor="start", family=MONO), badge(x + 495, 175, i + 1)]
save("a8-kits-three.svg", b, "A8 three company design systems side by side")

# 4. shadcn: components copied into your project ----------------------------------------------
b = [soft_zone(35, 120, 840, 665, ACCENT_ZONE), soft_zone(910, 120, 845, 665, WARM_ZONE)]
b += [text(95, 195, "shadcn 저장소", 44, anchor="start"), text(965, 195, "내 프로젝트", 44, anchor="start")]
for i, nm in enumerate(["Button", "Card", "Table", "Sidebar"]):
    b += [rect(95 + (i % 2) * 330, 270 + (i // 2) * 170, 290, 130, "#fff", LINE, 2, 16, shadow=True), text(240 + (i % 2) * 330, 350 + (i // 2) * 170, nm, 36, 800)]
b += [badge(790, 250, 1)]
b += [path("M830 450L955 450", ACCENT), text(895, 405, "복사", 28, 800, ACCENT)]
b += [rect(965, 270, 720, 300, INK, INK, 0, 16)]
b += [text(1005 + 0, 330 + i * 48, ln, 28, 600, "#fff", anchor="start", family=MONO) for i, ln in enumerate(["components/ui/", "  button.tsx", "  card.tsx", "  table.tsx", "  sidebar.tsx"])]
b += [text(1325, 620, "코드 파일이 내 폴더로 들어온다", 30, 800, ACCENT), badge(1655, 245, 2)]
b += [rect(965, 660, 720, 90, "#fff", ACCENT, 4, 16), text(1325, 718, "내 마음대로 고쳐 쓸 수 있다", 32, 800), badge(1665, 665, 3)]
save("a8-shadcn-copy.svg", b, "A8 shadcn copies component code into the project")

# 5. Remotion: code makes video ---------------------------------------------------------------
b = [rect(80, 190, 600, 470, INK, INK, 0, 20, shadow=True)]
b += [text(120, 260 + i * 46, ln, 26, 600, "#fff", anchor="start", family=MONO) for i, ln in enumerate(["export const Title = () => {", "  const frame = useCurrentFrame()", "  const y = interpolate(frame,", "    [0, 30], [80, 0])", "  return <h1 style={{top: y}}>", "    SHOWREEL", "  </h1>", "}"])]
b += [badge(650, 195, 1), text(380, 725, "React 코드", 32, 800, MUTED)]
b += [path("M710 420L840 420", ACCENT)]
for i in range(4):
    b += [rect(880 + i * 140, 300 + (i % 2) * 40, 120, 210, "#fff", LINE, 2, 12, shadow=True), text(940 + i * 140, 410 + (i % 2) * 40, f"{i * 30}", 34, 800, MUTED, family=MONO)]
b += [text(1090, 580, "프레임 한 장씩 그린다 (초당 30장)", 28, 700, ACCENT), badge(1450, 290, 2)]
b += [path("M1470 410L1560 410", ACCENT)]
b += [rect(1580, 270, 150, 280, "#fff", INK, 5, 22, shadow=True), rect(1600, 300, 110, 195, ACCENT_TINT, ACCENT_TINT, 0, 8), mini_button(1600, 505, 110, "mp4"), badge(1725, 275, 3)]
save("a8-remotion-code-video.svg", b, "A8 Remotion renders React code into video frames")

# 6. earshot: ears for the agent --------------------------------------------------------------
b = [rect(80, 200, 560, 340, "#fff", INK, 5, 20, shadow=True), rect(105, 225, 510, 290, INK, INK, 0, 10)]
b += [path("M290 370L290 370", ACCENT, arrow=False)]
b += ['<path d="M330 330L330 410L420 370z" fill="#fff"/>']
b += [text(360, 585, "완성된 영상", 32, 800, MUTED), badge(610, 205, 1)]
b += [path("M680 380L800 380", ACCENT)]
b += [mascot(880, 330, 1.0), desk(830, 560, 280, None, body_h=40)]
b += ['<ellipse cx="1030" cy="360" rx="26" ry="38" fill="#fff" stroke="#101113" stroke-width="6"/>', '<path d="M1060 330c28 14 28 56 0 70" fill="none" stroke="#1273c4" stroke-width="8" stroke-linecap="round"/>', '<path d="M1085 305c48 28 48 108 0 136" fill="none" stroke="#1273c4" stroke-width="8" stroke-linecap="round"/>']
b += [badge(1130, 290, 2), text(960, 660, "earshot = 에이전트의 귀", 30, 800, ACCENT)]
b += [path("M1180 400L1280 400", ACCENT)]
b += [rect(1300, 220, 440, 440, "#fff", LINE, 2, 18, shadow=True), text(1520, 275, "듣고 나온 보고", 30, 800)]
for i, (t, s) in enumerate([("0:03", "클릭음이 컷보다 80ms 늦음"), ("0:12", "음악이 커지는 구간"), ("0:25", "라우드니스 -14 LUFS")]):
    b += [text(1330, 350 + i * 100, t, 28, 800, ACCENT, anchor="start", family=MONO), text(1330, 388 + i * 100, s, 24, 600, MUTED, anchor="start")]
b += [badge(1725, 225, 3)]
save("a8-earshot-ears.svg", b, "A8 earshot gives the agent ears: sound becomes a readable report")

# 7. agy login flow ---------------------------------------------------------------------------
steps = [("1", "agy -p ...", "로그인 안 된 상태로 실행", INK), ("2", "인증 주소 출력", "Authentication required", ACCENT),
         ("3", "구글 프로필로 승인", "Playwright 브라우저 · 동의 클릭", ACCENT), ("4", "인증 코드 입력", "agy 가 받으면 로그인 끝", GREEN)]
b = []
for i, (n, t, s, c) in enumerate(steps):
    x = 70 + i * 435
    b += [rect(x, 250, 380, 330, "#fff", c, 5, 22, shadow=True), badge(x + 40, 255, i + 1), text(x + 190, 380, t, 34, 800, c if c != INK else INK), text(x + 190, 430, s, 24, 600, MUTED)]
    if i < 3:
        b += [path(f"M{x + 385} 415L{x + 430} 415", ACCENT)]
b += [rect(70, 640, 1650, 110, "#fff", RED, 4, 16), text(895, 706, "agy 에는 auth login 같은 로그인 전용 명령이 없다", 34, 800, RED)]
save("a8-agy-login.svg", b, "A8 agy has no login subcommand; sign-in happens through the printed URL")

# 8. parallel shorts pipeline -----------------------------------------------------------------
b = []
b += [rect(60, 330, 250, 160, "#fff", INK, 4, 18, shadow=True), text(185, 400, "쇼츠 대본", 34, 800), text(185, 445, "30초 분량", 24, 600, MUTED), badge(300, 335, 1)]
b += [path("M320 410L420 410", ACCENT)]
lanes = [("타입캐스트", "음성 + 타임스탬프", "narration.wav · .srt", 200), ("agy", "이미지 에셋 여러 장", "장면별 JPG", 400)]
b += [soft_zone(430, 190, 760, 450, ACCENT_ZONE), text(810, 245, "병렬로 동시에", 34, 800, ACCENT)]
for i, (t, s, o, y) in enumerate([(l[0], l[1], l[2], 285 + i * 175) for i, l in enumerate(lanes)]):
    b += [rect(480, y, 660, 150, "#fff", LINE, 2, 18, shadow=True), text(520, y + 62, t, 36, 800, INK, anchor="start"), text(520, y + 104, s, 25, 600, MUTED, anchor="start"), text(1110, y + 90, o, 24, 700, ACCENT, anchor="end")]
b += [badge(1170, 200, 2)]
b += [path("M1210 470L1330 470", ACCENT)]
b += [rect(1350, 300, 400, 340, "#fff", INK, 4, 20, shadow=True), text(1550, 370, "Remotion 조립", 34, 800), text(1550, 415, "음성 길이에 맞춰 컷 배치", 24, 600, MUTED), text(1550, 455, "자막은 타임스탬프로", 24, 600, MUTED)]
b += [rect(1475, 490, 150, 100, ACCENT_TINT, ACCENT, 4, 12), text(1550, 553, "30s mp4", 28, 800, ACCENT), badge(1740, 305, 3)]
save("a8-parallel-shorts.svg", b, "A8 parallel pipeline: script, then Typecast voice / agy images / Remotion scaffold at once, then assemble")
print("done")
