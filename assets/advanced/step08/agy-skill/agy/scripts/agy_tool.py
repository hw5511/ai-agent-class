# -*- coding: utf-8 -*-
"""agy 전용 도구: login-check / image / ask / video.

수업용 cli 스킬에서 codex 를 빼고 agy 만 남긴 버전이다.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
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
    s = sub.add_parser("image")
    s.add_argument("--prompt", required=True)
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
