"""Review-site slide: "복습 영상 사이트" closing card for the last session of each course.

The student pulls out a phone, scans the QR (or types the address), and lands on the
course page where the review videos live. One scene: the Claude mascot points at a phone
that shows the course page, a QR card, and the address in mono.

Two variants (CEO 2026-12-10):
  basic    -> review-basic.svg     woohee.me/class/10001  (videos published)
  advanced -> review-advanced.svg  woohee.me/class/10002  (videos 업로드 예정)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from illuskit import *  # noqa: E402,F403

import qrcode  # noqa: E402

FOOT = 752  # shared baseline: mascot feet, phone bottom, card bottom


def qr_block(x, y, size, data, quiet=4):
    """A QR code rendered as plain black module rects inside a white card `size` wide,
    top-left (x, y). `quiet` = quiet-zone modules on every side. Returns (svg, matrix)."""
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    qr.add_data(data)
    qr.make(fit=True)
    m = qr.get_matrix()
    n = len(m)
    total = n + quiet * 2
    unit = size / total
    out = [f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="18" fill="#fff" '
           f'stroke="{LINE}" stroke-width="2" filter="url(#shs)"/>']
    for r in range(n):
        for c in range(n):
            if m[r][c]:
                mx = x + (c + quiet) * unit
                my = y + (r + quiet) * unit
                # +0.5 overlap kills hairline seams between modules in the raster check
                out.append(f'<rect x="{mx:.2f}" y="{my:.2f}" width="{unit + 0.5:.2f}" '
                           f'height="{unit + 0.5:.2f}" fill="{INK}"/>')
    return "".join(out), m


def phone_class_screen(sw, addr, pending):
    """The course page as seen on a phone, drawn in the phone's screen area.
    `addr` = the address-bar text; `pending` = videos not uploaded yet (심화)."""
    out = []
    out.append(f'<rect x="10" y="12" width="{sw - 20}" height="34" rx="17" fill="#fff" '
               f'stroke="{LINE}" stroke-width="1.5"/>')
    out.append(text(sw / 2, 34, addr, 13, 600, MUTED, family=MONO))
    out.append(f'<rect x="18" y="66" width="12" height="12" fill="{INK}"/>')
    out.append(text(38, 78, "WOOHEE", 15, 700, INK, anchor="start", family=MONO))
    out.append(text(18, 120, "Class", 40, 400, INK, anchor="start",
                    family="'Instrument Serif', serif"))
    out.append(f'<line x1="18" y1="138" x2="{sw - 18}" y2="138" stroke="{INK}" stroke-width="2"/>')
    cy = 160
    for i in range(3):
        cw = sw - 36
        ch = 72
        out.append(f'<rect x="18" y="{cy}" width="{cw}" height="{ch}" fill="none" '
                   f'stroke="{LINE}" stroke-width="1.5"/>')
        tw = 96
        if pending:
            # a muted placeholder tile + "업로드 예정" (no play control: nothing to watch yet)
            out.append(f'<rect x="26" y="{cy + 8}" width="{tw}" height="{ch - 16}" fill="{PANEL}" '
                       f'stroke="{LINE}" stroke-width="1.5"/>')
            tx = 26 + tw + 14
            out.append(text(tx, cy + ch / 2 + 6, "업로드 예정", 16, 700, MUTED, anchor="start"))
        else:
            out.append(f'<rect x="26" y="{cy + 8}" width="{tw}" height="{ch - 16}" fill="#0d0f10"/>')
            pcx, pcy = 26 + tw / 2, cy + ch / 2
            out.append(f'<path d="M{pcx - 8} {pcy - 11}L{pcx + 12} {pcy}L{pcx - 8} {pcy + 11}Z" fill="#fff"/>')
            tx = 26 + tw + 14
            out.append(f'<rect x="{tx}" y="{cy + 20}" width="{cw - tw - 40}" height="8" rx="4" fill="{INK2}"/>')
            out.append(f'<rect x="{tx}" y="{cy + 38}" width="{cw - tw - 80}" height="7" rx="3.5" fill="{LINE2}"/>')
        cy += ch + 12
    return "".join(out)


def build_variant(name, path_text, pending):
    full_url = f"https://woohee.me/{path_text}"
    addr = f"woohee.me/{path_text}"
    body = []

    # actor: the student with a one-word callout
    body.append(bubble(175, 372, 150, 70, "복습", 40))
    body.append(mascot(150, 470, 1.15))

    # travel arrow: student -> the site
    body.append(path("M408 560 C 470 560 490 540 548 540"))

    # the phone showing the course page (badge 1)
    pw = 236
    ph = pw * 2.0
    px, py = 560, FOOT - ph
    sw = pw - 16
    body.append(phone(px, py, pw, phone_class_screen(sw, addr, pending)))
    body.append(badge(px + pw - 6, py + 14, 1))

    # the address, big, in mono (badge 2)
    ux, uy = 1004, 304
    body.append(text(ux, uy, addr, 46, 800, ACCENT, anchor="start", family=MONO))
    body.append(badge(ux - 42, uy - 16, 2))

    # QR card (badge 3)
    qx, qy, qsize = 1004, 362, 310
    qr_svg, matrix = qr_block(qx, qy, qsize, full_url)
    body.append(qr_svg)
    body.append(badge(qx + qsize - 8, qy + 8, 3))
    body.append(text(qx + qsize / 2, qy + qsize + 42, "휴대폰 카메라로 스캔", 28, 700, INK))

    save(name, body, f"review-site closing card -> {addr}")
    return full_url, matrix


def build():
    results = {}
    results["basic"] = build_variant("review-basic.svg", "class/10001", pending=False)
    results["advanced"] = build_variant("review-advanced.svg", "class/10002", pending=True)
    return results


if __name__ == "__main__":
    for k, (url, _m) in build().items():
        print(f"saved review-{k}.svg -> {url}")
