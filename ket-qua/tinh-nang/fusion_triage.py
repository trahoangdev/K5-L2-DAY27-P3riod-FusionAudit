"""Generate a local, image-free camera review plan for the four practice sequences."""
import csv
import math
import sys
from collections import defaultdict
from html import escape
from pathlib import Path
from statistics import median

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "ket-qua"
sys.path.insert(0, str(ROOT / "scripts"))
from fusion_checks_l2 import DEFAULTS, RULES, load_context


def split_groups(rows):
    return tuple([r for r in rows if r["moving"] == moving] for moving in (False, True))


def middle(rows):
    return median(r["px"] for r in rows) if rows else None


def number(value):
    return "—" if value is None else f"{value:.2f}"


def cell(rows, limit, gap_limit):
    parked, moving = split_groups(rows)
    a, b = middle(parked), middle(moving)
    info = f"Đỗ {number(a)} px (n={len(parked)}) · Chạy {number(b)} px (n={len(moving)})"
    if not parked or not moving:
        return "missing", "–", info
    high, sync = middle(rows) > limit, b - a > gap_limit
    if sync:
        return "sync", "S", info
    if high:
        return "calib", "C", info
    return "ok", "·", info


def boundary_pair(frames, start, end):
    """Compare entry into a flagged run, or its exit if it starts at frame zero."""
    if start - 1 in frames and start in frames:
        return start - 1, start
    if end in frames and end + 1 in frames:
        return end, end + 1
    return ()


def comparison(seq, cam, flag, frames, indexed):
    pair = boundary_pair(frames, flag["frame_from"], flag["frame_to"])
    if not pair:
        return ""
    title = "Nghi lệch đồng bộ" if flag["kind"] == "sync" else "Nghi lệch hiệu chuẩn"
    items = []
    for i in pair:
        parked, moving = map(middle, split_groups(indexed[cam, i]))
        gap = moving - parked if parked is not None and moving is not None else None
        items.append(f'<tr><th scope="row"><a href="#{seq}-{cam}-{i}">F{i:02}</a></th>'
                     f'<td>{number(parked)}</td><td>{number(moving)}</td>'
                     f'<td>{number(gap)}</td></tr>')
    return (f'<article><h3>Seq{seq[-2:]} · {cam} <span>{title}</span></h3>'
            f'<table><thead><tr><th>Frame</th><th>Đỗ</th><th>Chạy</th><th>Chạy − đỗ</th></tr>'
            f'</thead><tbody>{"".join(items)}</tbody></table></article>')


def summarize(ctx, writer):
    th = ctx["th"]
    seq = ctx["seq"]
    indexed = defaultdict(list)
    for row in ctx["residuals"]:
        indexed[row["cam"], row["frame"]].append(row)
    flags = [f for name in th["rules_on"] if name in ("calib_step", "moving_only")
             for f in RULES[name](ctx)]
    frames = [row["frame"] for row in ctx["labels"]]
    header = "".join(f"<span>{i:02}</span>" for i in frames)
    grid = [f'<div class="line head"><b>Camera</b>{header}<b>Đỗ / Chạy · px</b></div>']
    candidates, comparisons = [], []
    for cam, intrinsic in ctx["calib"]["intrinsic"].items():
        limit = intrinsic[0][0] * math.tan(math.radians(th["calib_deg"]))
        groups = split_groups([r for r in ctx["residuals"] if r["cam"] == cam])
        a, b = map(middle, groups)
        writer.writerow([seq, cam, len(groups[0]), number(a), len(groups[1]), number(b)])
        cells = []
        for i in frames:
            state, symbol, info = cell(indexed[cam, i], limit, th["moving_px"])
            detail = f"{seq} · {cam} · Frame {i:02} | {info}"
            cells.append(f'<button id="{seq}-{cam}-{i}" class="{state}" title="{detail}" '
                         f'aria-label="{detail}">{symbol}</button>')
        grid.append(f'<div class="line"><b>{cam}</b>{"".join(cells)}<b>{number(a)} / {number(b)}</b></div>')
        for flag in flags:
            if flag["cam"] != cam:
                continue
            comparisons.append(comparison(seq, cam, flag, frames, indexed))
            start, end = flag["frame_from"], flag["frame_to"]
            choices = []
            for i in range(start, end + 1):
                rows = indexed[cam, i]
                parked, moving = split_groups(rows)
                if not parked or not moving:
                    continue
                sync = flag["kind"] == "sync"
                score = ((middle(moving) - middle(parked)) / th["moving_px"] if sync
                         else middle(rows) / limit)
                target = moving if sync else parked
                track = min(target, key=lambda r: abs(r["px"] - middle(target)))["track_id"]
                choices.append((score, i, track, middle(parked), middle(moving)))
            if choices:
                score, i, track, a, b = max(choices, key=lambda item: item[0])
                kind = "Nghi đồng bộ" if sync else "Nghi hiệu chuẩn"
                candidates.append((score, cam, i, f"<strong>{kind} · {cam} · F{start:02}–{end:02}</strong>"
                                   f"Ưu tiên F{i:02} · track {escape(str(track))} · đỗ {a:.2f} / chạy {b:.2f} px"))
    cards = "".join(f"<li>{item[3]}</li>" for item in sorted(candidates, reverse=True))
    count = len({(cam, i) for _, cam, i, _ in candidates})
    total = len(frames) * len(ctx["calib"]["intrinsic"])
    print(f"{seq}: {count}/{total} camera-frames proposed, {len(flags)} camera flags")
    if not flags:
        cards = "<li>Không có cờ camera kéo dài. Kiểm thêm cờ theo track trong CSV.</li>"
    elif len(candidates) < len(flags):
        cards += "<li>Có cờ thiếu nhóm đối chứng. Xem CSV trước khi chọn frame.</li>"
    section = f"""<section><h2>Sequence {seq[-2:]} <small>{count}/{total} ô đề xuất</small></h2>
    <div class="scroll"><div style="--n:{len(frames)}">{"".join(grid)}</div></div><ul>{cards}</ul></section>"""
    return section, "".join(comparisons)


def main():
    th = {**DEFAULTS, **yaml.safe_load((OUT / "thresholds.yaml").read_text(encoding="utf-8"))}
    parts, comparisons = [], []
    with (OUT / "camera_medians.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["seq", "cam", "parked_n", "parked_median_px", "moving_n", "moving_median_px"])
        for n in range(1, 5):
            ctx = load_context(ROOT / "data" / f"sequence_{n:02}", th)
            section, pairs = summarize(ctx, writer)
            parts.append(section)
            comparisons.append(pairs)
    template = Path(__file__).with_name("triage.html").read_text(encoding="utf-8")
    page = ROOT / "local" / "triage" / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    pairs = "".join(comparisons) or "<p>Không có cặp frame liền kề ở biên cờ camera.</p>"
    page.write_text(template.replace("<!--SEQUENCES-->", "".join(parts))
                    .replace("<!--PAIRS-->", pairs), encoding="utf-8")
    print(page)


if __name__ == "__main__":
    main()
