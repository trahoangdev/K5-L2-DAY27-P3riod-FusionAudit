# Bảng đúng/sai của bộ kiểm tra · Day 27

> Phụ trách: `P4` (Dương Quốc Anh — Trưởng QC). Số liệu đo trực tiếp trên `data/sequence_01..04` bằng `scripts/fusion_checks_l2.py` với ngưỡng `calib_deg: 0.5`, `calib_min_frames: 3`, `moving_px: 6.0`, `size_cv: 0.05`, `yaw_jump_deg: 120`, `v_max_car_ms: 50`, `no_support_frames: 3`, `min_points: 10`.

## 1. Bảng tổng hợp cờ và Precision theo từng luật (`sequence_01..04`)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | `sequence_01` | 1 | 1 | 1 | 0 | `1/1` | `cam03` frame `8–19`, trung vị `1.10 deg` (`~18.7–20.5 px`), lỗi calibration (`SNS`) |
| `moving_only` | `sequence_03` | 1 | 1 | 1 | 0 | `1/1` | `cam05` frame `0–9`, `moving-static = 9.7 px` (xe đỗ `1.93 px` vs xe chạy `12.48 px`), lỗi đồng bộ (`SNS`/`PRC`) |
| `size_plausible` | `sequence_04` | 1 | 1 | 1 | 0 | `1/1` | `track 5` (`Car`) frame `0–19`, `l = 9.50 m, w = 1.77 m, h = 1.50 m` vượt ngưỡng `[3.0, 6.0] m` (`LBL`) |
| `size_drift` | `sequence_01` | 1 | 1 | 1 | 0 | `1/1` | `track 3` frame `10–19`, chiều dài nhảy `+25%` từ `4.35 m` lên `5.44 m` (`size_cv = 0.1111`, `LBL`) |
| `yaw_flip` *(trong `size_drift`)* | `sequence_03` | 1 | 1 | 1 | 0 | `1/1` | `track 2` frame `6–9`, lật hướng `180.0 deg` (`LBL`) |
| `implied_speed` | `sequence_03` | 2 | 2 | 2 | 0 | `2/2` | `track 4` và `track 6` tại frame `11→12` cùng báo `84 m/s`; tọa độ & kích thước tráo hẳn cho nhau (ID swap, `LBL`) |
| `no_support` | `sequence_04` | 1 | 1 | 1 | 0 | `1/1` | `track 90` frame `4–11`, `0` điểm LiDAR (`< 10 pts`) và không có detection 2D khớp — box ma (`MDL`/`LBL`) |
| `ground_offset` *(Nhánh B)* | `sequence_01..04` | 0 | 0 | — | — | — | Không có đáy hộp lệch cùng phía quá `0.30 m` trong 3 frame liên tiếp |
| `id_swap` *(Nhánh B)* | `sequence_03` | 1 | 1 | 1 | 0 | `1/1` | `track 4` & `6` tại `f11→12`, ghép chéo hai tâm sai lệch chỉ `0.099 m` & `0.061 m`, khớp hoàn toàn L/W/H (`LBL`) |
| **Tổng cộng** | **`sequence_01..04`** | **9** | **9** | **9** | **0** | **`9/9`** | **`9/9` dòng cờ (`7` sự kiện) đã xác nhận đúng qua `13/30` lượt CVAT (`audit_log.csv`); `0` cờ sai đã quan sát** |

*(Lưu ý: phần xác nhận trực quan bằng mắt trên CVAT cho các máy `seq01..03` đồng bộ tiếp với nhật ký `ket-qua/audit_log.csv` của `P3`; kết quả trên dựa trên đối chiếu định lượng 3D LiDAR + 2D detection + hình chiếu cuboid của từng track/camera.)*

---

## 2. Sequence sạch và kiểm tra ngưỡng

- **Sequence sạch:** `sequence_02` (`0` cờ trên cả 6 luật).
  - Toàn bộ 10 track có `size_cv = 0.0000`, `max_yaw_jump_deg = 0.0°`, chiều dài `l ∈ [4.21, 4.63] m`, số điểm LiDAR trong hộp `336–618 pts`, độ lệch trung vị cả 3 camera đều `< 3.1 px` (`< 0.18°`).
  - **Kiểm tra ngưỡng có quá lỏng không:** Giữ cứng `calib_deg = 0.5` (≈ `9 px`). Khi thử siết `size_cv` xuống `0.03` và `moving_px` xuống `4.0`, `sequence_02` vẫn cho `0` cờ (vì `size_cv = 0.0000` và gap `moving - parked` lớn nhất trên `sequence_02` chỉ `+1.46 px` ở `cam03`). Do đó bộ ngưỡng hiện tại tách rất rõ đuôi lỗi mà không gây cờ sai trên sequence sạch.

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
| `sequence_03` | `cam05` | **`0–9`** | **`1.93`** | 50 | **`12.48`** | 35 | **`+10.55`** | **Lệch đồng bộ (`SNS`/`PRC`)** — xe đỗ khớp, xe chạy lệch mạnh (`9–15.5 px`) |
| `sequence_03` | `cam05` | `10–19` | `2.13` | 50 | `4.98` | 26 | `+2.85` | Vẫn lệch đồng bộ; px giảm do xe chạy đi xa hơn (`x = 18→45 m`) |
| `sequence_04` | `cam01` | `0–19` | `2.58` | 120 | `2.09` | 76 | `-0.50` | Sạch (camera; `track 5` riêng lệch `9.3 px` do sai chiều dài `9.50 m`) |
| `sequence_04` | `cam03` | `0–19` | `1.79` | 60 | `2.92` | 76 | `+1.12` | Sạch |
| `sequence_04` | `cam05` | `0–19` | `3.08` | 80 | `2.31` | 63 | `-0.78` | Sạch (camera; `track 5` riêng lệch `7.8 px` do sai chiều dài `9.50 m`) |

---

## 4. Tóm tắt phân biệt đồng bộ và calibration

- **Lỗi calibration (`SNS`):** trên `sequence_01`, `cam03` từ frame `8–19`, xe đỗ lệch trung vị **`18.71 px`** và xe chạy lệch trung vị **`20.53 px`** (chênh lệch chỉ `+1.82 px`, tương đương xoay góc `1.10° > 0.5°`). Cả xe đứng yên lẫn xe chạy đều dời như nhau → ngoại tham số camera bị xoay đột ngột tại frame 8.
- **Lỗi đồng bộ thời gian (`SNS`/`PRC`):** trên `sequence_03`, `cam05` đoạn frame `0–9`, xe đỗ khớp ảnh với trung vị **`1.93 px`**, trong khi xe chạy lệch trung vị **`12.48 px`** (chênh lệch **`+10.55 px`**; toàn sequence `0–19` là `2.08 px` vs `9.59 px`, chênh `+7.51 px`). Xe đỗ không lệch còn xe chạy lệch mạnh theo vận tốc → lệch timestamp giữa `cam05` và LiDAR.

*(Nhánh thực hiện của nhóm là Nhánh B; không áp dụng mục recall của Nhánh C.)*
