"""Đối chiếu cờ thực hành với nhật ký CVAT. Chỉ đọc, không tự gán đúng/sai."""
import argparse
import csv
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))
from labkit.__main__ import BUDGET, CHECKPOINTS, PER_SEQ, PER_TRACK, check_audit, check_submission


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, strict=True))


def plan_view(out, seq, camera, frame, track):
    """Estimate the cost of one image without opening CVAT or writing a visit."""
    if seq not in {f"sequence_{i:02}" for i in range(1, 6)} or camera not in {"cam01", "cam03", "cam05"}:
        raise ValueError("Dùng sequence_01 đến sequence_05 và cam01, cam03 hoặc cam05.")
    if not frame.isdecimal() or not track.isdecimal():
        raise ValueError("Frame và track phải là số nguyên không âm.")
    frame, track = int(frame), int(track)
    visits = rows(out / "audit_log.csv")
    same_seq = [v for v in visits if v["seq"] == seq]
    for v in same_seq:
        if v["cam"] == camera and int(v["frame"]) == frame:
            print(f"Ảnh đã ghi cho track {v['track_id']}. Xem lại tốn 0 lượt, không thêm dòng.")
            return []

    related = [v for v in same_seq if int(v["track_id"]) == track]
    limits = [(f"{seq} track {track}", len(related), PER_TRACK),
              (seq, len(same_seq), PER_SEQ), ("Nhóm", len(visits), BUDGET)]
    if related:
        print("Đã xem", ", ".join(f"{v['cam']} F{int(v['frame']):02}" for v in related))
    print("Nếu mở ảnh mới:", " · ".join(f"{k} {n+1}/{cap}" for k, n, cap in limits))
    return [f"Không mở ảnh mới. {k} sẽ vượt hạn mức ({n+1}/{cap})."
            for k, n, cap in limits if n + 1 > cap]


def before_holdout(root):
    """Inspect local Git state only. Never load sequence_05 or run the detector."""
    out = root / "ket-qua"
    issues = check_submission(out, "flags", root=root)

    def git(*args):
        return subprocess.run(["git", *args], cwd=root, capture_output=True, check=False)

    result = "ket-qua/flags_holdout.csv"
    history = git("log", "--all", "-1", "--format=%h", "--", result)
    if history.returncode:
        issues.append("Không đọc được lịch sử Git của kết quả holdout.")
    if (root / result).exists() or history.stdout.strip():
        issues.append("Đã có flags_holdout.csv trong thư mục hoặc lịch sử Git. Không chạy lại.")
    tag = "refs/tags/lock-d27"
    files = ["TEAM.md", "scripts/fusion_checks_l2.py", "scripts/day27_geometry.py"]
    files.extend("ket-qua/" + f for cp in ("thresholds", "flags") for f in CHECKPOINTS[cp])
    if git("rev-parse", "--verify", "--quiet", tag + "^{commit}").returncode:
        issues.append("Thiếu tag lock-d27 tại máy này.")
    elif git("merge-base", "--is-ancestor", tag, "HEAD").returncode:
        issues.append("Tag lock-d27 không thuộc lịch sử nhánh hiện tại.")
    elif (git("ls-files", "--error-unmatch", "--", *files).returncode
          or git("diff", "--quiet", tag, "--", *files).returncode):
        issues.append("Hồ sơ T1–T3 hoặc mã kiểm định chưa khớp với lock-d27.")
    if not issues:
        print("Đã kiểm tra cục bộ. Cần đối chiếu tag trên origin và lịch sử chạy của nhóm.")
    return issues


def matches(flag, visit):
    """Camera flags have no track ID. Track flags may be checked on any camera."""
    if flag["seq"] != visit["seq"]:
        return False
    if flag["cam"] and flag["cam"] != visit["cam"]:
        return False
    if flag["track_id"] and flag["track_id"] != visit["track_id"]:
        return False
    return int(flag["frame_from"]) <= int(visit["frame"]) <= int(flag["frame_to"])


def secondary_evidence(path, visits, issues):
    """Keep extra track evidence separate from the budget of unique image visits."""
    if not path.exists():
        return {}
    links = {}
    for line, link in enumerate(rows(path), 2):
        where = f"{path.name} dòng {line}"
        fields = ("seq", "frame", "cam", "primary_track_id", "track_id", "rule", "finding")
        if not all((link.get(k) or "").strip() for k in fields) or not link["frame"].isdigit():
            issues.append(f"{where} thiếu thông tin hoặc frame không hợp lệ.")
            continue
        key = (link["seq"], int(link["frame"]), link["cam"])
        original = visits.get(key)
        if not original or original["track_id"] != link["primary_track_id"]:
            issues.append(f"{where} không khớp lượt gốc.")
            continue
        if link["track_id"] == link["primary_track_id"]:
            issues.append(f"{where} track phụ trùng track chính.")
            continue
        identity = (key, link["track_id"], link["rule"])
        if identity in links:
            issues.append(f"{where} trùng liên kết dòng {links[identity][0]}.")
            continue
        links[identity] = (line, link)
    return dict(links.values())


def review(out):
    visits = rows(out / "audit_log.csv")
    issues, usable = [], {}
    for line, visit in enumerate(visits, 2):
        if not all((visit[key] or "").strip() for key in
                   ("seq", "frame", "track_id", "cam", "reviewer", "reason", "finding")):
            issues.append(f"Nhật ký dòng {line} thiếu thông tin.")
            continue
        key = (visit["seq"], int(visit["frame"]), visit["cam"])
        if key in usable:
            issues.append(f"Nhật ký dòng {line} trùng lượt {key}.")
            continue
        usable[key] = visit

    links = secondary_evidence(out / "review_links.csv", usable, issues)
    matched_links = set()

    total, checked, correct = Counter(), Counter(), Counter()
    for n in range(1, 5):
        path = out / f"flags_{n:02}.csv"
        for line, flag in enumerate(rows(path), 2):
            rule = flag["rule"]
            total[rule] += 1
            where = f"{path.name} dòng {line}"
            if flag["seq"] != f"sequence_{n:02}":
                issues.append(f"{where} sai sequence.")
                continue
            linked = [i for i, link in links.items() if flag["track_id"] and
                      rule == link["rule"] and matches(flag, link)]
            matched_links.update(linked)
            if flag["checked"] != "yes":
                if flag["correct"] or flag["checked"] not in ("", "no"):
                    issues.append(f"{where} có trạng thái xác nhận không hợp lệ.")
                continue
            if flag["correct"] not in ("yes", "no"):
                issues.append(f"{where} thiếu kết luận yes/no.")
                continue
            if not linked and not any(matches(flag, v) for v in usable.values()):
                issues.append(f"{where} chưa có lượt khớp camera/track và đoạn frame.")
                continue
            for i in linked:
                link = links[i]
                print(f"{where} · {rule} track {link['track_id']} dùng lượt "
                      f"{link['cam']} F{link['frame']} của track {link['primary_track_id']}.")
            checked[rule] += 1
            correct[rule] += flag["correct"] == "yes"

    for i in sorted(links.keys() - matched_links):
        issues.append(f"review_links.csv dòng {i} không khớp cờ theo track, luật và khoảng frame.")
    print(f"Nhật ký có {len(usable)}/{BUDGET} lượt riêng biệt đủ trường.")
    reviewed = sum(checked.values())
    precision = f"{sum(correct.values())}/{reviewed}" if reviewed else "chưa tính"
    print(f"Đã kết luận {reviewed}/{sum(total.values())} cờ, precision {precision}.")
    for rule, count in total.items():
        done = checked[rule]
        precision = f"{correct[rule]}/{done}" if done else "chưa tính"
        print(f"{rule:16} đã xem {done}/{count}   precision {precision}")
        if done < min(3, count):
            issues.append(f"{rule} còn thiếu {min(3, count) - done} cờ được xác nhận.")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--plan-view", nargs=4, metavar=("SEQ", "CAM", "FRAME", "TRACK"),
                       help="Tính quỹ trước khi mở một ảnh, không thay đổi nhật ký.")
    modes.add_argument("--before-holdout", action="store_true",
                       help="Kiểm tra T3, tag và lịch sử kết quả tại repo hiện tại.")
    args = parser.parse_args()
    out = args.out_dir or ROOT / "ket-qua"
    try:
        if args.before_holdout:
            if args.out_dir:
                parser.error("--before-holdout chỉ kiểm tra ket-qua/ của repo.")
            issues = before_holdout(ROOT)
        else:
            issues = plan_view(out, *args.plan_view) if args.plan_view else review(out)
            check_audit(out, issues)
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
        parser.error(str(exc))
    for issue in issues:
        print(f"- {issue}")
    if not args.before_holdout and not args.plan_view:
        print("Đọc lại reason/finding để xác nhận nội dung. Dùng labkit để kiểm tra toàn bộ hồ sơ.")
    raise SystemExit(int(bool(issues)))
