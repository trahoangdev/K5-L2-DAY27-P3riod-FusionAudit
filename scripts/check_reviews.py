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
    print(f"Nhật ký có {len(usable)}/30 lượt riêng biệt đủ trường.")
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
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parents[1] / "ket-qua")
    try:
        issues = review(parser.parse_args().out_dir)
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
        parser.error(str(exc))
    for issue in issues:
        print(f"- {issue}")
    print("Đọc lại reason/finding để xác nhận nội dung. Dùng labkit để kiểm quỹ và cấu trúc.")
    raise SystemExit(int(bool(issues)))
