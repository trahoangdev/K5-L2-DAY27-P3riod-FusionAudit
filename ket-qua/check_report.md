# Bảng đúng/sai của bộ kiểm tra · Day 27

> Phụ trách: `P4` (Dương Quốc Anh — Trưởng QC). Số liệu đo trực tiếp trên `data/sequence_01..04` bằng `scripts/fusion_checks_l2.py` với ngưỡng `calib_deg: 0.5`, `calib_min_frames: 3`, `moving_px: 6.0`, `size_cv: 0.05`, `yaw_jump_deg: 120`, `v_max_car_ms: 50`, `no_support_frames: 3`, `min_points: 10`.

## 1. Đối chiếu cờ nhánh B trên sequence 01–04

Nhóm xác nhận đúng **9/9 dòng cờ** của nhánh B trên bốn sequence thực hành. Ba dòng về đổi ID cùng mô tả một sự kiện nên tổng cộng có 7 sự kiện. Precision tính theo dòng cờ là 9/9. Chưa đủ dữ liệu để tính recall. `yaw_flip` là đầu ra của `size_drift`.

| Loại cờ | Sequence | Cờ báo | Có kết luận | Đúng | Sai | Precision (đúng/đã kết luận) | Bằng chứng định lượng và giả thuyết cần kiểm tra |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | `sequence_01` | 1 | 1 | 1 | 0 | 1/1 | `cam03` frame `8–19`, trung vị `1.10 deg` (`~18.7–20.5 px`), lỗi calibration (`SNS`) |
| `moving_only` | `sequence_03` | 1 | 1 | 1 | 0 | 1/1 | `cam05` F00–09, chênh lệch trung vị theo frame 9,7 px. P3 xác nhận cờ qua F00, F09 và F10. |
| `size_plausible` | `sequence_04` | 1 | 1 | 1 | 0 | 1/1 | `track 5` (`Car`) frame `0–19`, `l = 9.50 m, w = 1.77 m, h = 1.50 m` vượt ngưỡng `[3.0, 6.0] m` (`LBL`) |
| `size_drift` | `sequence_01` | 1 | 1 | 1 | 0 | 1/1 | `track 3` frame `10–19`, chiều dài nhảy `+25%` từ `4.35 m` lên `5.44 m` (`size_cv = 0.1111`, `LBL`) |
| `yaw_flip` *(trong `size_drift`)* | `sequence_03` | 1 | 1 | 1 | 0 | 1/1 | `track 2` frame `6–9`, lật hướng `180.0 deg` (`LBL`) |
| `implied_speed` | `sequence_03` | 2 | 2 | 2 | 0 | 2/2 | `track 4` và `track 6` tại frame `11→12` cùng báo `84 m/s`; tọa độ & kích thước tráo hẳn cho nhau (ID swap, `LBL`) |
| `no_support` | `sequence_04` | 1 | 1 | 1 | 0 | 1/1 | `track 90` frame `4–11`, `0` điểm LiDAR (`< 10 pts`) và không có detection 2D khớp — box ma (`MDL`/`LBL`) |
| `ground_offset` | 01–04 | 0 | 0 | — | — | — | Không có đáy hộp lệch cùng phía quá 0,30 m trong 3 frame liên tiếp |
| `id_swap` | 03 | 1 | 1 | 1 | 0 | 1/1 | F11→12, track 4 và 6. Sau khi ghép chéo, tâm lệch 0,099 m và 0,061 m, cả ba kích thước khớp. |
| **Tổng** | **01–04** | **9** | **9** | **9** | **0** | **9/9** | 7 sự kiện riêng biệt. |

Hai dòng `implied_speed` và một dòng `id_swap` cùng chỉ tới cặp track 4 và 6 ở F11→12. [Liên kết track 6](review_links.csv) dùng lượt cam03 F12 đã ghi cho track 4 ở dòng 9 của [nhật ký](audit_log.csv). Tệp còn 12 dòng dữ liệu sau khi P3 bỏ F05. Xem [bảng đối soát và phân tích cam05](p2_review.md).

---

## 2. Sequence sạch và kiểm tra ngưỡng

- **Sequence 02** có 0 cờ với cả sáu luật gốc lẫn tám luật nhánh B. Việc không có cờ chưa đủ chứng minh toàn bộ sequence sạch.
- Cả 10 track có `size_cv = 0` và bước yaw lớn nhất 0°. Chiều dài từ 4,21 đến 4,63 m. Có 336–618 điểm LiDAR mỗi hộp sau lọc nền. Trung vị từng nhóm xe theo camera nằm trong khoảng 1,60–3,06 px.
- **Thử độ nhạy trên seq02.** Khi tạm giảm `size_cv` xuống 0,03 và `moving_px` xuống 4 px, kết quả vẫn là 0 cờ. Mức 1,46 px là chênh lệch giữa hai trung vị của cam03 trên cả sequence. Theo từng frame, cam03 đạt 4,48 px và cam05 đạt 4,32 px tại F01. Mỗi camera chỉ vượt 4 px đúng một frame, không đạt điều kiện ba frame liên tiếp. Giữ nguyên cấu hình đề xuất 0,05 và 6 px cho lần chạy chính.
- [CSV 12 cặp camera và sequence](camera_medians.csv) tổng hợp toàn chuỗi. Bảng dưới tách riêng các đoạn trước và sau điểm thay đổi.

---

## 3. Bảng trung vị độ lệch hình chiếu (px) xe đỗ vs xe chạy theo từng camera (Nhánh B)

Dùng để tách **lệch calibration (`SNS`)** khỏi **lệch đồng bộ thời gian (`SNS`/`PRC`)** (`fx = fy = 1000 px`, `0.5° ≈ 9 px`):

| Sequence | Camera | Khoảng frame | Xe đỗ trung vị (px) | Số mẫu xe đỗ | Xe chạy trung vị (px) | Số mẫu xe chạy | Chênh lệch (`chạy - đỗ`, px) | Nhận định |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| `sequence_01` | `cam01` | `0–19` | `2.41` | 120 | `2.01` | 69 | `-0.40` | Sạch |
| `sequence_01` | `cam03` | `0–7` | `1.37` | 32 | `2.89` | 32 | `+1.52` | Sạch trước frame 8 |
| `sequence_01` | `cam03` | **`8–19`** | **`18.71`** | 48 | **`20.53`** | 37 | **`+1.82`** | **Lệch calibration (`SNS`)** — cả xe đỗ & xe chạy đều lệch `~19–20 px` (`1.10°`) |
| `sequence_01` | `cam05` | `0–19` | `2.44` | 100 | `2.15` | 60 | `-0.29` | Sạch |
| `sequence_02` | `cam01` | `0–19` | `1.70` | 100 | `2.31` | 70 | `+0.61` | Sạch |
| `sequence_02` | `cam03` | `0–19` | `1.60` | 60 | `3.06` | 71 | `+1.46` | Sạch |
| `sequence_02` | `cam05` | `0–19` | `2.07` | 80 | `2.50` | 60 | `+0.43` | Sạch |
| `sequence_03` | `cam01` | `0–19` | `2.19` | 120 | `1.71` | 69 | `-0.48` | Sạch (camera) |
| `sequence_03` | `cam03` | `0–19` | `2.05` | 80 | `2.23` | 69 | `+0.17` | Sạch (camera) |
| `sequence_03` | `cam05` | **`0–9`** | **`1.93`** | 50 | **`12.48`** | 35 | **`+10.55`** | **Nghi lệch đồng bộ (`SNS`/`PRC`)** — xe đỗ khớp, xe chạy lệch mạnh (`9–15.5 px`) |
| `sequence_03` | `cam05` | `10–19` | `2.13` | 50 | `4.98` | 26 | `+2.85` | Ngoài đoạn bị gắn cờ. Cần xem thêm trước khi kết luận về F10–19 |
| `sequence_04` | `cam01` | `0–19` | `2.58` | 120 | `2.09` | 76 | `-0.50` | Sạch (camera; `track 5` riêng lệch `9.3 px` do sai chiều dài `9.50 m`) |
| `sequence_04` | `cam03` | `0–19` | `1.79` | 60 | `2.92` | 76 | `+1.12` | Sạch |
| `sequence_04` | `cam05` | `0–19` | `3.08` | 80 | `2.31` | 63 | `-0.78` | Sạch (camera; `track 5` riêng lệch `7.8 px` do sai chiều dài `9.50 m`) |

---

## 4. Tóm tắt phân biệt đồng bộ và calibration

- **Dấu hiệu calibration (`SNS`):** trên `sequence_01`, `cam03` từ frame `8–19`, xe đỗ lệch trung vị **`18.71 px`** và xe chạy lệch trung vị **`20.53 px`** (chênh lệch giữa hai nhóm `+1,82 px`). Góc quy đổi 1,10° lấy từ trung vị độ lệch của toàn bộ xe theo từng frame. Cả hai nhóm đều lệch lớn, nghi thay đổi ngoại tham số từ F08.
- **Nghi lệch đồng bộ thời gian (`SNS`/`PRC`):** trên `sequence_03`, `cam05` đoạn frame `0–9`, xe đỗ có độ lệch trung vị **`1.93 px`**, trong khi xe chạy lệch trung vị **`12.48 px`** (chênh lệch **`+10.55 px`**; toàn sequence `0–19` là `2.08 px` vs `9.59 px`, chênh `+7.51 px`). Trung vị theo frame của chênh lệch chạy trừ đỗ là 9,7 px. Hai cách gộp mẫu khác nhau nên số này khác 10,55 px. Cờ chỉ bao phủ F00–09. Chênh lệch gộp ở F10–19 là 2,85 px. Sau khi xử lý đồng bộ ở đoạn có cờ, cần kiểm lại cả 20 frame vì việc chỉnh mốc thời gian có thể ảnh hưởng các frame lân cận.

*(Nhánh thực hiện của nhóm là Nhánh B; không áp dụng mục recall của Nhánh C.)*

## Đối soát nhật ký cập nhật bởi P3

P3 xác nhận `moving_only` trên cam05 bằng ba lượt đã ghi ở dòng 2–4 của [nhật ký](audit_log.csv). F00 và F09 nằm trong đoạn có cờ, F10 là mốc đối chiếu ngay sau đoạn đó. Nhóm chưa đo trực tiếp độ trễ giữa camera và LiDAR nên nguyên nhân SNS/PRC vẫn là giả thuyết. Checkpoint `flags` đạt với ba dòng cam01 của track 2 ở F06, F09 và F10. P3 từng xác nhận mở cả F05, tương ứng 4/3 lượt. Việc bỏ dòng F05 chưa giải quyết chênh lệch này. Xem [đối chiếu từng frame](p2_review.md#đối-chiếu-giới-hạn-theo-track).

## Phạm vi của kết quả seq05

Ba dòng trong [kết quả gốc](flags_holdout.csv) xuất hiện ở commit `fe17a2f`, trước khi có tag. [Cấu hình của lần chạy đó](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/fe17a2f/ket-qua/thresholds.yaml) bật 6 luật. Các cột `checked` và `correct` đều để trống. Nhóm giữ nguyên tệp và loại ba dòng này khỏi mẫu số precision. Chưa có phép đo độc lập cho cấu hình 8 luật. Tag `lock-d27` ghi nhận bản tổng hợp ngày 15/12/2026 sau lần chạy seq05. Ba camera giữ trạng thái Hold theo [phiếu QC](qc6.csv).
