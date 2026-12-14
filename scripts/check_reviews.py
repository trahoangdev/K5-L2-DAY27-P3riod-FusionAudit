"""Đối chiếu cờ thực hành với nhật ký CVAT. Chỉ đọc, không tự gán đúng/sai."""
import argparse
import csv
from collections import Counter
from pathlib import Path


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, strict=True))


def matches(flag, visit):
    """Camera flags have no track ID. Track flags may be checked on any camera."""
    if flag["seq"] != visit["seq"]:
        return False
    if flag["cam"] and flag["cam"] != visit["cam"]:
        return False
    if flag["track_id"] and flag["track_id"] != visit["track_id"]:
        return False
    return int(flag["frame_from"]) <= int(visit["frame"]) <= int(flag["frame_to"])


def review(out):
    visits = rows(out / "audit_log.csv")
    issues, usable, seen = [], [], set()
    for line, visit in enumerate(visits, 2):
        if not all((visit[key] or "").strip() for key in
                   ("seq", "frame", "track_id", "cam", "reviewer", "reason", "finding")):
            issues.append(f"Nhật ký dòng {line} thiếu thông tin.")
            continue
        key = (visit["seq"], int(visit["frame"]), visit["cam"])
        if key in seen:
            issues.append(f"Nhật ký dòng {line} trùng lượt {key}.")
            continue
        seen.add(key)
        usable.append(visit)

    # A secondary track may be confirmed in an existing image without a new visit.
    links_path = out / "review_links.csv"
    linked_visits = []
    if links_path.exists():
        for link in rows(links_path):
            base = [v for v in usable if all(v[k] == link[k] for k in ("seq", "frame", "cam"))
                    and v["track_id"] == link["primary_track_id"]]
            if len(base) != 1 or not link["track_id"].strip() or not link["finding"].strip():
                issues.append("review_links.csv: liên kết thiếu lượt gốc hoặc bằng chứng.")
                continue
            linked_visits.append(dict(base[0], track_id=link["track_id"], rule=link["rule"]))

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
            if flag["checked"] != "yes":
                if flag["correct"] or flag["checked"] not in ("", "no"):
                    issues.append(f"{where} có trạng thái xác nhận không hợp lệ.")
                continue
            if flag["correct"] not in ("yes", "no"):
                issues.append(f"{where} thiếu kết luận yes/no.")
                continue
            if not any(matches(flag, v) for v in usable) and not any(
                    flag["rule"] == v["rule"] and matches(flag, v) for v in linked_visits):
                issues.append(f"{where} chưa có lượt khớp camera/track và đoạn frame.")
                continue
            checked[rule] += 1
            correct[rule] += flag["correct"] == "yes"

    print(f"Nhật ký có {len(seen)}/30 lượt riêng biệt đủ trường.")
    for rule, count in total.items():
        done = checked[rule]
        precision = f"{correct[rule]}/{done}" if done else "chưa tính"
        print(f"{rule:16} đã xem {done}/{count}   precision {precision}")
        if done < min(3, count):
            issues.append(f"{rule} còn thiếu {min(3, count) - done} cờ được xác nhận.")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parents[1] / "ket-qua")
    try:
        issues = review(parser.parse_args().out_dir)
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
        parser.error(str(exc))
    for issue in issues:
        print(f"- {issue}")
    print("Đọc lại reason/finding để xác nhận nội dung. Dùng labkit để kiểm quỹ và cấu trúc.")
    raise SystemExit(int(bool(issues)))
