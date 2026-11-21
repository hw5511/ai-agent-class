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
- `NOT_LOGGED_IN` 이 나오면 아래 3번 로그인 절차를 한다.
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
| `image` | 이미지 한 장을 만들어 `--out` 으로 가져온다. 화면비 `--aspect` 1:1 2:3 3:2 3:4 4:3 9:16 16:9, 참조 이미지 `--ref` |
| `ask` | agy 에게 물어본다. `--model`, `--file`, `--resume` |
| `video` | 영상 파일을 그대로 읽혀 분석한다 |

- agy 는 이미지를 JPG 로 저장한다. png 를 요청해도 스크립트가 실제 형식에 맞춰 확장자를 고친다.
- 여러 장이 필요하면 `image` 를 장마다 따로 실행한다. 동시에 불러도 스크립트가 한 장씩 순서대로 처리하므로 결과가 섞이지 않는다. 음성 · 영상 조립 같은 다른 작업과는 나란히 진행해도 된다.
- 권한 플래그(`--dangerously-skip-permissions`)가 없으면 agy 는 아무 답 없이 끝난다. 스크립트가 항상 붙인다.

## 3. 로그인 절차 (처음 쓰는 경우)

agy 에는 `auth login` 같은 로그인 전용 명령이 없다. 로그인되지 않은 상태에서 `agy -p "..."` 를 실행하면
인증 주소를 출력하고 60초 동안 기다린다.

```
Authentication required. Please visit the URL to log in:
  https://accounts.google.com/o/oauth2/auth?...redirect_uri=https%3A%2F%2Fantigravity.google%2Foauth-callback...
Waiting for authentication (timeout 60s)...
Or, paste the authorization code here and press Enter:
```

순서:
1. `login-check --show-url` 이 출력한 인증 주소를 받는다.
2. agy 를 백그라운드로 실행해 둔 채(`--print-timeout` 을 늘려 60초 안에 끝나지 않게 한다) 그 주소를 Playwright MCP 로 연다.
3. 이미 로그인되어 있는 구글 프로필로 계정을 고르고 동의를 누른다. 비밀번호나 2단계 인증은 사용자가 직접 한다.
4. agy 가 스스로 인증을 받거나, 화면에 나온 인증 코드를 agy 입력에 붙여 넣는다.
5. 다시 `login-check` 로 `LOGGED_IN` 을 확인한 뒤 `image` 로 이미지 한 장 생성 테스트를 한다.

주의: 구글 계정 비밀번호를 대신 입력하거나 저장하지 않는다. 로그인은 사용자 브라우저 프로필의 기존 로그인에 의존한다.
