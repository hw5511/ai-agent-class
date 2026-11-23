---
name: agy
description: Google 의 agy(Antigravity) CLI 로 이미지를 생성하고, 다른 AI(Gemini)에게 물어보고, 영상 파일을 읽혀 분석한다. agy 로그인 상태 점검과 처음 로그인 절차도 담았다. "이미지 만들어줘", "삽화 뽑아줘", "썸네일 생성", "agy 로그인 확인", "제미나이한테 물어봐", "이 영상 분석해줘" 같은 요청에서 쓴다. 쇼츠·영상에 들어갈 이미지 에셋 생성에 쓴다.
---

# agy - Google agy CLI 로 이미지 · 질문 · 영상 분석

codex 와 agy 를 함께 다루던 수업용 스킬에서 agy 만 남긴 버전이다. 모든 작업은 `scripts/agy_tool.py` 하나로 한다.

## 1. 로그인 상태 점검 (항상 먼저)

```bash
python scripts/agy_tool.py login-check --show-url
```

- `LOGGED_IN` 이 나오면 바로 2번으로 간다.
- `NOT_LOGGED_IN` 이 나오면 아래 3번 `login` 절차를 한다.
- `agy` 명령이 없으면 먼저 설치한다. 설치 방법은 agy 공식 안내를 따른다.
  설치 후 `agy --version` 이 나오는지 확인한다. 윈도우에서 PATH 에 안 잡혀도 스크립트가 LOCALAPPDATA 아래 agy/bin 폴더에서 찾는다.

## 2. 쓰는 법

```bash
python scripts/agy_tool.py image --prompt "새벽 강가를 달리는 러너, 시네마틱" --out run.png
python scripts/agy_tool.py image --prompt "제품 컷" --aspect 16:9 --out hero.png
python scripts/agy_tool.py image --prompt "같은 인물, 다른 포즈" --ref face.png --out pose.png
python scripts/agy_tool.py ask --message "이 설계의 위험은?" --model gemini-3.1-pro-high
python scripts/agy_tool.py video --video ad.mp4 --task "샷 단위로 정리해줘" --out report.md
```

| 하위 명령 | 하는 일 |
|---|---|
| `login-check` | 로그인 여부를 점검한다 |
| `login` | 가상 콘솔에서 agy 를 띄워 인증 주소를 출력하고 받은 코드를 타이핑해 로그인한다 |
| `image` | 이미지 한 장을 만들어 `--out` 으로 가져온다. 화면비 `--aspect` 1:1 2:3 3:2 3:4 4:3 9:16 16:9, 참조 이미지 `--ref` |
| `ask` | agy 에게 물어본다. `--model`, `--file`, `--resume` |
| `video` | 영상 파일을 그대로 읽혀 분석한다 |

- agy 는 이미지를 JPG 로 저장한다. png 를 요청해도 스크립트가 실제 형식에 맞춰 확장자를 고친다.
- **여러 장은 장마다 따로 프롬프트를 써서 각각 병렬로 시킨다.** 한 프롬프트에 장면을 몰아 쓰지 않는다. 장면마다 내용에 맞는 프롬프트를 새로 써서 파일로 저장하고(`p1.txt`, `p2.txt` ...), 장마다 `image --prompt-file p1.txt --out 1.png` 를 백그라운드 작업으로 한꺼번에 띄운다(명령줄에 긴 한국어 프롬프트를 여러 개 넣으면 따옴표가 깨져 엉뚱한 그림이 나오므로 파일로 넘긴다). 한꺼번에 불러도 스크립트가 한 장씩 차례로 처리하므로 결과가 섞이지 않는다. 음성 · 영상 조립 같은 다른 작업과는 나란히 진행해도 된다.
- 권한 플래그(`--dangerously-skip-permissions`)가 없으면 agy 는 아무 답 없이 끝난다. 스크립트가 항상 붙인다.

## 2-1. 입력 이미지로 레퍼런스 이미지 시트 쓰기

`--ref` 에 이미지 파일을 주면 agy 가 그 그림을 보고 같은 인물 · 사물 · 화풍으로 새 이미지를 만든다(여러 개면 `--ref` 를 반복). 숏폼에서는 이렇게 쓴다.

1. **마스코트 시트 한 장 먼저.** 흰 배경에 같은 캐릭터를 정면 · 옆모습 · 뒷모습 · 표정 몇 가지로 나란히 그린 시트를 만든다(`--aspect 16:9`). 이 시트가 이후 모든 장면의 기준이다.
2. **장면은 시트를 입력으로.** 장면마다 프롬프트를 따로 쓰고 `--ref mascot-sheet.jpg` 를 붙여 병렬로 시킨다. 프롬프트에는 장면에서 무엇을 하는지만 적고, 캐릭터의 생김새는 시트에 맡긴다.
3. **잘라 쓰는 방법.** 캐릭터를 영상에서 따로 움직이려면 포즈 시트(같은 캐릭터를 포즈별로 간격을 띄워 한 줄로, `--ref` 로 마스코트 시트 입력)를 만들어 포즈별로 잘라 쓰고, 나머지 장면 이미지는 캐릭터 없이 배경만 만들게 한다(마스코트를 얹을 아래쪽은 비우라고 적는다).

```bash
python scripts/agy_tool.py image --prompt-file p_sheet.txt --aspect 16:9 --out mascot-sheet.png
python scripts/agy_tool.py image --prompt-file p_scene1.txt --ref mascot-sheet.jpg --aspect 9:16 --out scene-1.png
python scripts/agy_tool.py image --prompt-file p_pose.txt --ref mascot-sheet.jpg --aspect 16:9 --out pose-sheet.png
python scripts/agy_tool.py image --prompt-file p_bg.txt --aspect 9:16 --out bg-1.png
```

- 저장된 파일은 JPG 이므로 `--ref` 에는 실제 저장된 이름(`mascot-sheet.jpg`)을 쓴다.
- 포즈 시트에서 포즈 개수와 배치는 프롬프트대로 정확히 나오지 않을 수 있다(6칸 격자를 요청하면 한 줄 5개가 나온 적이 있다). 결과를 눈으로 확인하고 잘라 쓴다.

## 3. 로그인 절차 (처음 쓰는 경우, 윈도우)

agy 에는 `auth login` 명령이 없다. 로그인 안 된 `agy -p "..."` 는 인증 주소를 출력하고 60초 기다린다.
그런데 agy 는 **파이프(stdin)로 들어온 코드를 무시한다.** 진짜 콘솔에 타이핑해야 받으므로, 스크립트의 `login` 이 agy 를 가상 콘솔(ConPTY, pywinpty) 안에서 띄운다. pywinpty 가 없으면 스스로 설치한다.

```bash
python scripts/agy_tool.py login
```

`login` 은 백그라운드로 실행해 두고 아래 순서로 진행한다.
1. `LOGIN_URL ...` 줄(같은 주소가 `%TEMP%/agy_login_url.txt` 에 저장됨)을 읽는다. 이 주소는 agy 한 번(60초)에만 유효하다.
2. 그 주소를 Playwright MCP 로 이미 구글에 로그인된 브라우저 프로필에서 연다.
3. 화면 순서: 계정 선택 → 「Google Antigravity(으)로 이동」 → `로그인` 버튼 → antigravity.google/oauth-callback 페이지.
   마지막 페이지에 「애플리케이션에 이 코드를 붙여넣어 인증을 완료하세요」 문구와 `4/0` 으로 시작하는 긴 코드(73자), `클립보드에 복사` 버튼이 보인다.
4. 그 코드를 `%TEMP%/agy_login_code.txt` 에 저장한다(또는 `login --code 코드` 로 다시 실행하지 말고 파일로 넘긴다). `login` 이 파일을 보자마자 콘솔에 코드 + Enter 를 타이핑한다.
5. `LOGIN_OK` 가 나오면 토큰이 `~/.gemini/antigravity-cli/antigravity-oauth-token` 에 저장된 것이다. `login-check` 로 `LOGGED_IN` 을 확인하고 `image` 로 한 장 만들어 본다.

- 60초 안에 코드가 오지 않으면 agy 가 끝나므로 `login` 이 새 agy 를 띄우고 새 주소를 다시 출력한다. 이전 주소의 코드는 쓸 수 없으니 새 주소로 다시 한다.
- 시험은 `--home 빈폴더` 로 실제 로그인과 분리해서 한다.
- 구글 비밀번호나 2단계 인증은 대신 입력하지 않는다. 사용자 브라우저 프로필의 기존 로그인에 의존한다.
