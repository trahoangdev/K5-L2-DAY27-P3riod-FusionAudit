# Quyết định bàn giao · Day 27

> Bản P2 đối soát từ phiếu của P4 tại [9161dfe](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/9161dfe/ket-qua/decision.md). Trên seq01–04, nhóm xác nhận 9/9 dòng cờ, tương ứng 7 sự kiện. P3 từng xác nhận 13 lượt toàn nhóm. [Nhật ký sau điều chỉnh](p2_review.md) còn 12 dòng dữ liệu. Seq05 được ghi riêng dưới đây.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| `sequence_01` | `cam03`, frame `8–19` | **Rework** (`SNS`) | `calib_step = 1.10 deg` (`> 0.5 deg`); xe đỗ `18.71 px` (`n=48`), xe chạy `20.53 px` (`n=37`), gap `+1.82 px` (so với f0–7: `1.37 px` / `2.89 px`) | Hiệu chỉnh lại ngoại tham số `cam03` từ frame 8–19 về `≤ 0.5 deg` (`≤ 9 px`), chạy lại `calib_step` không còn cờ |
| `sequence_01` | `track 3`, frame `10–19` (hiển thị trên `cam01`, `cam05`) | **Rework** (`LBL`) | `size_drift = +25%` (`l` nhảy từ `4.35 m` ở f0–9 lên `5.44 m` ở f10–19; `size_cv = 0.1111 > 0.05`) | Sửa lại chiều dài cuboid `track 3` về `~4.35 m` (ổn định với f0–9), chạy lại `size_drift` đạt `size_cv ≤ 0.05` |
| `sequence_01` | `cam01`, `cam05` (toàn bộ f0–19) & `cam03` (f0–7), các track còn lại (`1, 2, 4–10`) | **Release** | `cam01`: đỗ `2.41 px` / chạy `2.01 px`; `cam05`: đỗ `2.44 px` / chạy `2.15 px`; `cam03` f0–7: đỗ `1.37 px` / chạy `2.89 px`; `0` cờ lỗi | Không cần điều kiện bổ sung (bàn giao phần sạch ngay sau khi tách `cam03` f8–19 và `track 3` f10–19) |
| `sequence_02` | Toàn bộ `cam01`, `cam03`, `cam05` và 10/10 track (`f0–19`) | **Release** | `0` cờ trên cả 8 luật; `size_cv = 0.0000`, `max_yaw_jump = 0.0°`, LiDAR `336–618 pts`; residual trung vị `1.60–3.06 px` (`< 0.2°`) | Đạt chuẩn bàn giao toàn sequence |
| `sequence_03` | `cam05`, đoạn có cờ `F00–09` | **Rework** (`SNS`/`PRC`) | `moving_only`: P3 xác nhận trực quan tại `F00, F09, F10` (`track 7` dịch về trước, xe đỗ `track 3` giữ nguyên); f0–9 xe đỗ `1.93 px` (`n=50`) vs xe chạy `12.48 px` (`n=35`), gap `+10.55 px` (`moving-static` trung vị theo frame `9.7 px`) | Kiểm tra và sửa đồng bộ F00–09. Đo lại cả 20 frame vì hai cảm biến dùng chung mốc thời gian. Yêu cầu chênh lệch theo frame < 6 px. F10–19 có chênh lệch gộp 2,85 px, chưa đủ căn cứ kết luận lỗi. |
| `sequence_03` | `track 2`, frame `6–9` (hiển thị trên `cam01`, `cam03`) | **Rework** (`LBL`) | `yaw_flip`: góc hướng lật `180.0 deg` (`> 120 deg`) ở frame 6 và lật lại ở frame 10 (P3 xác nhận trên CVAT) | Đảo ngược lại `180°` góc yaw của `track 2` trong đoạn frame `6–9`, chạy lại `size_drift/yaw_flip` còn `0` cờ |
| `sequence_03` | `track 4` và `track 6`, frame `12–19` (hiển thị trên `cam01`, `cam03`, `cam05`) | **Rework** (`LBL`) | `3` dòng cờ cho cùng `1` sự kiện ID swap (`2 implied_speed` `84.46 / 84.44 m/s` + `1 id_swap` Nhánh B) tại `f11→12`; ghép chéo hai tâm còn `0.099 m` & `0.061 m`, khớp hoàn toàn L/W/H (P2 & P3 đã đối soát) | Khôi phục đúng track ID cho `track 4` và `track 6` từ frame `12–19`, xác nhận `implied_speed ≤ 50 m/s` và `0` cờ `id_swap` |
| `sequence_03` | `cam01`, `cam03` (phần cảm biến/calib) và các track sạch (`1, 3, 5, 7–10`) | **Release** | `cam01`: đỗ `2.19 px` / chạy `1.71 px`; `cam03`: đỗ `2.05 px` / chạy `2.23 px`; không có lỗi calib/sync | Bàn giao phần camera `cam01`, `cam03` và các track sạch sau khi tách `track 2, 4, 6` |
| `sequence_04` | `track 5`, frame `0–19` (hiển thị trên `cam01`, `cam05`) | **Rework** (`LBL`) | `size_plausible`: `cls = Car` nhưng `l = 9.50 m` (vượt ngưỡng `[3.0, 6.0] m`, `w = 1.77 m, h = 1.50 m`); gây lệch hình chiếu riêng `9.3 px` (`cam01`) và `7.8 px` (`cam05`) | Chỉnh lại chiều dài cuboid `track 5` khớp thân xe con (`3.0–6.0 m`) trên toàn bộ frame `0–19` |
| `sequence_04` | `track 90`, frame `4–11` (chiếu vào vùng `cam01`, `cam05`) | **Rework** (`MDL`/`LBL`) | `no_support`: `0` điểm LiDAR (`< 10 pts`) trong suốt 8 frame `4–11` tại `(22.0, -9.0, -1.05)` và `0` detection 2D khớp | Xóa box ma `track 90` khỏi frame `4–11` và rà soát bộ lọc hậu xử lý tiền gán nhãn |
| `sequence_04` | `cam03` (toàn bộ `f0–19`), và phần camera `cam01`, `cam05` + các track sạch (`1–4, 6–10`) | **Release** | `cam03`: đỗ `1.79 px` / chạy `2.92 px` (`0` cờ); `cam01`: `2.58 / 2.09 px`; `cam05`: `3.08 / 2.31 px`; `0` cờ calib/sync | `cam03` Release ngay; `cam01`, `cam05` sạch cảm biến và Release sau khi sửa `track 5`, xóa `track 90` |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).

## Seq05 · Đề xuất Hold cho đến khi đủ điều kiện kiểm tra

Theo [CHECKPOINTS.md](../CHECKPOINTS.md), [phiếu QC](qc6.csv) ghi `chua_kiem` cho ba camera do chưa hoàn tất T4 đúng trình tự. Lần chạy trước khóa dùng 6 luật, chưa có xác nhận CVAT. Giữ nguyên [ba cờ gốc](flags_holdout.csv) của commit `fe17a2f`. Các giá trị 0 ở hai cột số cờ đúng và sai nghĩa là chưa có kết luận. Không suy ra seq05 sạch.

| Đơn vị | Tín hiệu đã ghi trước khóa | Điều kiện để xem xét lại |
| --- | --- | --- |
| Cam01 F12–19 | `calib_step` 0,75° so với ngưỡng 0,5°. Xe đỗ 13,40 px, xe chạy 12,41 px. | Sau khi Coach xác định cách đánh giá T4, kiểm chứng hiệu chuẩn từ F12. Chỉ bàn giao khi sai lệch về mức ≤ 0,5°. |
| Track 3 và 8 tại F14→15 | Hai cờ `implied_speed` 95 và 91 m/s, nghi đổi ID từ F15. | Đối chiếu ID từ F15–19 theo phương án được Coach chấp nhận. Xác nhận tính liên tục và tốc độ ≤ 50 m/s. |
| Cam03, cam05 và phần còn lại của cam01 | Lần chạy 6 luật không báo thêm lỗi camera. | Cần căn cứ T4 được chấp nhận và xác nhận phạm vi ảnh hưởng của hai track trước khi bàn giao. |

Nhóm giữ kết quả duy nhất trước khóa. Tag `lock-d27` đánh dấu bản tổng hợp sau lần chạy này. Cần Coach xác định cách đánh giá T4.
