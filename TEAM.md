# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): P3riod
- Lớp / Level: L2
- Nhánh thực hiện: B (chốt lại ở phút 15 / phút 40)
- Repo nhóm: `K5-L2-DAY27-P3riod-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Hoàng Quốc Chung | 2A202604039 | hoangquocchung2003@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố; máy CVAT `sequence_01`) |
|   2 | Hoàng Trọng Trà | 2A202603342 | trahoangdev@gmail.com | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, Git/tag `lock-d27`, giữ tên tệp; máy CVAT `sequence_02` + `sequence_05`) |
|   3 | Đỗ Tuần Long | 2A202604066 | itslongforwork@gmail.com | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối giữ giờ & 5 slide; máy CVAT `sequence_03`) |
|   4 | Dương Quốc Anh | 2A202603286 | qanhanh06@gmail.com | P4 | Trưởng QC (`check_report.md`, `qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số; máy CVAT `sequence_04`) |

*(Nếu nhóm 5 người, thêm dòng `5` với bí danh `P5`, vai trò `Điều phối (giữ giờ, 5 slide)`.)*

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: track 4 (lề trái, tốc độ 0.36 m/s, thấy trên cả cam01, cam03, cam05)
- Xe chạy track: track 8 (làn giữa, tốc độ 10.74 m/s, thấy trên cả cam01, cam03, cam05)
- Nhân chứng đang bất đồng (nếu có): Không có — ở frame 0 sequence 01, cả 3 nhân chứng đồng ý nhau (điểm LiDAR nằm gọn trong cuboid ~372–376 điểm, hình chiếu cuboid khớp ảnh trên cả cam01/cam03/cam05 với độ lệch 0.34–2.94 px, nhỏ hơn nhiều ngưỡng 9 px ≈ 0.5°).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
