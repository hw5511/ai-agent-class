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
- 여러 장은 프롬프트를 장마다 파일로 저장해 `image --prompt-file p1.txt --out 1.png` 처럼 한 장씩 따로 실행한다(명령줄에 긴 한국어 프롬프트를 여러 개 넣으면 따옴표가 깨져 엉뚱한 그림이 나온다). 동시에 불러도 스크립트가 한 장씩 순서대로 처리하므로 결과가 섞이지 않는다. 음성 · 영상 조립 같은 다른 작업과는 나란히 진행해도 된다.
- 권한 플래그(`--dangerously-skip-permissions`)가 없으면 agy 는 아무 답 없이 끝난다. 스크립트가 항상 붙인다.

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
