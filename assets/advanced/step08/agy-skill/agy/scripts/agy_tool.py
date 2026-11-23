# -*- coding: utf-8 -*-
"""agy 전용 도구: login-check / image / ask / video.

수업용 cli 스킬에서 codex 를 빼고 agy 만 남긴 버전이다.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

EXTS = {".png", ".jpg", ".jpeg", ".webp"}
AGY_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain"


def out(text: str) -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    print(text)


def find_agy() -> str | None:
    """PATH 에 없어도 기본 설치 위치(윈도우 LOCALAPPDATA 아래 agy/bin, 맥 ~/.local/bin)에서 찾는다."""
    exe = shutil.which("agy")
    if exe:
        return exe
    for cand in (Path(os.environ.get("LOCALAPPDATA", "")) / "agy" / "bin" / "agy.exe", Path.home() / ".local" / "bin" / "agy"):
        if cand.exists():
            return str(cand)
    return None


def run_agy(args: list[str], timeout: int) -> tuple[int, str]:
    exe = find_agy()
    if not exe:
        return 127, "agy 명령을 찾을 수 없다. 설치와 PATH 를 확인하라."
    try:
        p = subprocess.run([exe] + args, capture_output=True, timeout=timeout,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return 124, f"{timeout}초 안에 끝나지 않았다."
    text = (p.stdout + b"\n" + p.stderr).decode("utf-8", "replace").strip()
    return p.returncode, text


def cmd_login_check(a) -> int:
    rc, text = run_agy(["-p", "Reply with the single word OK.", "--dangerously-skip-permissions",
                        "--print-timeout", "45s"], 90)
    if rc == 127:
        out("NOT_INSTALLED: " + text)
        return 127
    if "Authentication required" in text:
        out("NOT_LOGGED_IN")
        if a.show_url:
            for line in text.splitlines():
                if line.strip().startswith("https://accounts.google.com"):
                    out(line.strip())
        return 3
    if rc == 0 and text:
        out("LOGGED_IN")
        return 0
    out(f"UNKNOWN (rc={rc})\n{text[:800]}")
    return 1


ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")
URL_RE = re.compile(r"https://accounts\.google\.com/\S+")
CODE_RE = re.compile(r"4/0[0-9A-Za-z_-]{20,}")


def _ensure_winpty():
    try:
        import winpty  # noqa: F401
    except ImportError:
        out("pywinpty 가 없어 설치한다 (pip install pywinpty)")
        subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "pywinpty"], check=False)
    import winpty
    return winpty


def cmd_login(a) -> int:
    """로그인 안 된 agy 를 진짜 콘솔(ConPTY) 안에서 띄우고, 사용자가 브라우저에서 받은 인증 코드를 거기에 타이핑한다.
    파이프(stdin)로 보낸 코드는 agy 가 무시하므로 콘솔이 꼭 필요하다. 콘솔 읽기는 스레드로 돌린다
    (블로킹 읽기가 코드 입력을 60초 제한 뒤로 미루기 때문)."""
    if os.name != "nt":
        out("login 은 윈도우 전용이다 (ConPTY 사용).")
        return 2
    exe = find_agy()
    if not exe:
        out("NOT_INSTALLED: agy 명령을 찾을 수 없다.")
        return 127
    winpty = _ensure_winpty()
    env = dict(os.environ)
    home = Path(a.home).resolve() if a.home else Path.home()
    if a.home:
        home.mkdir(parents=True, exist_ok=True)
        env.update(USERPROFILE=str(home), HOME=str(home), APPDATA=str(home / "AppData/Roaming"),
                   LOCALAPPDATA=str(home / "AppData/Local"))
    env["BROWSER"] = "none"
    token = home / ".gemini" / "antigravity-cli" / "antigravity-oauth-token"
    token_before = token.stat().st_mtime if token.exists() else 0
    code_file = Path(a.code_file)
    code_file.unlink(missing_ok=True)
    url_file = Path(a.url_file)
    url_file.unlink(missing_ok=True)
    deadline = time.time() + a.total_timeout
    attempt = 0
    while time.time() < deadline:
        attempt += 1
        proc = winpty.PtyProcess.spawn([exe, "-p", "Reply with the single word OK.", "--dangerously-skip-permissions"],
                                       cwd=str(home), env=env, dimensions=(40, 600))
        screen: list[str] = []
        lock = threading.Lock()

        def reader():
            while True:
                try:
                    chunk = proc.read(4096)
                except Exception:
                    break
                if chunk:
                    with lock:
                        screen.append(ANSI_RE.sub("\n", chunk))

        threading.Thread(target=reader, daemon=True).start()
        t0 = time.time()
        url_shown = False
        typed = False
        while proc.isalive() and time.time() < deadline:
            with lock:
                text = "".join(screen)
            if not url_shown:
                m = URL_RE.search(text)
                if m:
                    url_shown = True
                    url_file.write_text(m.group(0), encoding="utf-8")
                    out(f"LOGIN_URL (시도 {attempt}, agy 가 60초 기다린다): {m.group(0)}")
                    sys.stdout.flush()
            code = ""
            if url_shown and not typed:
                if a.code:
                    code = a.code.strip()
                elif code_file.exists():
                    code = code_file.read_text(encoding="utf-8").strip()
                    code_file.unlink(missing_ok=True)
            if code:
                if not CODE_RE.fullmatch(code):
                    out("코드 형식이 아니다 (4/0 으로 시작하는 긴 문자열). 무시한다.")
                    a.code = ""
                else:
                    proc.write(code + "\r")
                    typed = True
                    out(f"코드를 입력했다 ({time.time() - t0:.1f}초)")
            time.sleep(0.2)
        time.sleep(1)
        with lock:
            text = CODE_RE.sub("<code>", "".join(screen))
        if proc.isalive():
            try:
                proc.terminate(force=True)
            except OSError:
                pass
        ok = token.exists() and token.stat().st_mtime > token_before
        if typed and ok:
            out("LOGIN_OK (토큰 저장: " + str(token) + ")")
            return 0
        if typed:
            out("코드를 넣었지만 로그인이 확인되지 않았다. 코드를 다시 받아야 한다.\n" + text[-600:])
        elif time.time() < deadline:
            out("60초 안에 코드가 오지 않아 agy 가 끝났다. 새 agy 로 다시 시작한다 (새 인증 주소를 써야 한다).")
    out("LOGIN_TIMEOUT")
    return 4


def snapshot(root: Path) -> set[Path]:
    if not root.exists():
        return set()
    return {p for p in root.rglob("*") if p.suffix.lower() in EXTS}


class ImageLock:
    """image 를 동시에 여러 개 불러도 한 번에 하나씩 처리한다.
    결과 파일을 "새로 생긴 파일"로 찾기 때문에, 동시에 돌면 서로의 결과가 섞인다."""

    def __init__(self, wait: int = 1800):
        import tempfile
        self.path = Path(tempfile.gettempdir()) / "agy_image.lock"
        self.wait = wait

    def __enter__(self):
        end = time.time() + self.wait
        while True:
            try:
                self.fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                return self
            except FileExistsError:
                try:
                    if time.time() - self.path.stat().st_mtime > 900:  # 15분 넘은 잠금은 죽은 것으로 본다
                        self.path.unlink()
                        continue
                except OSError:
                    pass
                if time.time() > end:
                    raise TimeoutError("다른 이미지 생성이 끝나지 않는다")
                time.sleep(1)

    def __exit__(self, *exc):
        os.close(self.fd)
        try:
            self.path.unlink()
        except OSError:
            pass


def cmd_image(a) -> int:
    with ImageLock():
        return _image(a)


def _image(a) -> int:
    refs = [Path(r).resolve() for r in a.ref]
    for r in refs:
        if not r.exists():
            out(f"참조 이미지가 없다: {r}")
            return 2
    if a.prompt_file:
        pf = Path(a.prompt_file)
        if not pf.exists():
            out(f"프롬프트 파일이 없다: {pf}")
            return 2
        ask = pf.read_text(encoding="utf-8").strip()
    else:
        ask = a.prompt
    if a.aspect:
        ask += f"\n화면비는 {a.aspect} 로 만들어라."
    if refs:
        ask += "\n다음 참조 이미지를 사용해 같은 인물/사물을 유지하라: " + ", ".join(p.as_posix() for p in refs)
    ask = "이미지를 한 장 생성하라. 설명하지 말고 생성 도구를 실제로 실행하라.\n" + ask
    before = snapshot(AGY_DIR)
    t0 = time.time()
    rc, log = run_agy(["-p", ask, "--dangerously-skip-permissions", "--print-timeout", f"{a.timeout}s"],
                      a.timeout + 30)
    fresh = [p for p in snapshot(AGY_DIR) - before if p.stat().st_size > 0]
    if not fresh:
        if "Authentication required" in log:
            out("[실패] agy 로그인이 필요하다. login-check 와 로그인 절차를 먼저 한다.")
        else:
            out(f"[실패] 새로 만들어진 이미지를 찾지 못했다 (rc={rc}, {time.time()-t0:.0f}초)\n{log[:1500]}")
        return 1
    made = max(fresh, key=lambda p: p.stat().st_mtime)
    dest = Path(a.out)
    if dest.suffix.lower() != made.suffix.lower():
        dest = dest.with_suffix(made.suffix)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(made, dest)
    out(f"저장 완료: {dest.as_posix()} ({dest.stat().st_size // 1024}KB, {time.time()-t0:.0f}초)")
    return 0


def cmd_ask(a) -> int:
    msg = a.message
    for f in a.file:
        p = Path(f)
        body = p.read_text(encoding="utf-8", errors="replace")[:60000] if p.exists() else "[파일 없음]"
        msg += f"\n--- 파일: {p.as_posix()} ---\n{body}"
    args = ["-p", msg, "--dangerously-skip-permissions", "--print-timeout", f"{a.timeout}s"]
    if a.model:
        args += ["--model", a.model]
    if a.resume:
        args += ["--continue"]
    rc, text = run_agy(args, a.timeout + 30)
    out(text)
    return rc


def cmd_video(a) -> int:
    video = Path(a.video).resolve()
    if not video.exists():
        out(f"영상 파일이 없다: {video}")
        return 2
    prompt = ("다음 경로의 동영상 파일을 직접 열어서 끝까지 본 뒤 답하라. 프레임을 따로 추출하지 말라.\n"
              f"영상: {video.as_posix()}\n\n{a.task}")
    rc, text = run_agy(["-p", prompt, "--model", a.model, "--dangerously-skip-permissions",
                        "--print-timeout", f"{a.timeout}s"], a.timeout + 60)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(text, encoding="utf-8")
        out(f"저장 완료: {a.out}")
    else:
        out(text)
    return rc


def main() -> int:
    ap = argparse.ArgumentParser(description="agy 전용 도구")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("login-check")
    s.add_argument("--show-url", action="store_true")
    s.set_defaults(fn=cmd_login_check)
    s = sub.add_parser("login")
    s.add_argument("--code", default="", help="브라우저에서 받은 인증 코드 (없으면 --code-file 이 생기길 기다린다)")
    s.add_argument("--code-file", default=str(Path(tempfile.gettempdir()) / "agy_login_code.txt"))
    s.add_argument("--url-file", default=str(Path(tempfile.gettempdir()) / "agy_login_url.txt"))
    s.add_argument("--home", default="", help="시험용 격리 홈 폴더 (비우면 실제 홈에 로그인)")
    s.add_argument("--total-timeout", type=int, default=240)
    s.set_defaults(fn=cmd_login)
    s = sub.add_parser("image")
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt")
    g.add_argument("--prompt-file", help="프롬프트를 UTF-8 텍스트 파일로 넘긴다 (여러 장을 만들 때 권장)")
    s.add_argument("--out", required=True)
    s.add_argument("--ref", action="append", default=[])
    s.add_argument("--aspect", default="")
    s.add_argument("--timeout", type=int, default=300)
    s.set_defaults(fn=cmd_image)
    s = sub.add_parser("ask")
    s.add_argument("--message", required=True)
    s.add_argument("--model", default="")
    s.add_argument("--file", action="append", default=[])
    s.add_argument("--resume", action="store_true")
    s.add_argument("--timeout", type=int, default=300)
    s.set_defaults(fn=cmd_ask)
    s = sub.add_parser("video")
    s.add_argument("--video", required=True)
    s.add_argument("--task", required=True)
    s.add_argument("--model", default="gemini-3.1-pro-high")
    s.add_argument("--out", default="")
    s.add_argument("--timeout", type=int, default=600)
    s.set_defaults(fn=cmd_video)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    raise SystemExit(main())
