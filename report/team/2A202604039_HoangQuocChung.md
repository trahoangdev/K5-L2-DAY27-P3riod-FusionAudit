# Báo cáo cá nhân — HoangQuocChung-2A202604039

## 1. Thông tin thành viên

- Họ tên: Hoàng Quốc Chung
- MSSV: 2A202604039
- Email: hoangquocchung2003@gmail.com
- Bí danh & vai trò trong nhóm: `P1` — Trưởng guideline (phân tích phân bố `track_health_01..04.csv`, chốt `ket-qua/thresholds.yaml` kèm `# lý do:`, phụ trách máy CVAT `sequence_01` / `D27-P3RIOD-seq01`).

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Tổng hợp phân bố toàn bộ `41` track trên `ket-qua/track_health_01..04.csv` và chốt bộ ngưỡng 8 luật Nhánh B trong `ket-qua/thresholds.yaml`: giữ cứng `calib_deg: 0.5` (≈ `9 px` @ `fx=1000`); `calib_min_frames: 3` (11/12 cặp cam×seq sạch có 0 frame vượt `0.5°`, lỗi thật kéo dài 10–12 frame liên tiếp); `moving_px: 6.0` (11/12 cặp sạch có `p95 = 2.78 px`, `max = 4.48 px`, trong khi `seq03 cam05` f0–9 đạt `6.28–13.79 px`); `moving_speed_ms: 1.0` (25 xe đỗ `≤ 0.75 m/s` tách hẳn 16 xe chạy `≥ 6.77 m/s`); `size_cv: 0.05` (38/41 track bằng `0.0`, 2 track tráo ID chỉ `0.0208–0.0210`, riêng `seq01 track 3` nhảy lên `0.1111` tương ứng `+25% > 2*0.05`); `yaw_jump_deg: 120` (40/41 track `0.0°` vs `seq03 track 2` lật `180.0°`); `v_max_car_ms: 50` (765/767 bước bình thường `≤ 14.07 m/s` vs `seq03 track 4 & 6` vọt `84.4–84.5 m/s`); `no_support_frames: 3` (40/41 track thật có `≥ 336 pts/frame` vs `seq04 track 90` `0 pts` suốt 8 frame). Ngoài ra, đã rà soát và chốt 5 tham số cho 2 luật Nhánh B do `P2` bổ sung (`ground_offset`: `ground_z_m = -1.8`, `ground_tolerance_m = 0.30` > max thực hành `0.101 m`, `ground_frames = 3`; `id_swap`: `swap_min_jump_m = 3.0` > bước thường max `1.41 m`, `swap_radius_m = 0.5`), xác nhận `0` cờ sai trên `sequence_02` sạch.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Trên máy `P1` (`D27-P3RIOD-seq01`, `sequence_01`), kiểm tra xác nhận **2 cờ đều đúng**: (1) cờ `calib_step` ở `cam03`, frame `10` (trong khoảng `8–19`), cả xe đỗ (`track 4`, lệch `19.80 px`) lẫn xe chạy (`track 7/8`, lệch `11.84–20.53 px`) đều bị dời đồng loạt sang một bên trong khi cuboid vẫn ôm khít điểm LiDAR → xác nhận đúng lỗi calibration (`SNS`, trung vị `1.10° > 0.5°`); (2) cờ `size_drift` ở `track 3`, frame `12`, `cam01` (khoảng `10–19`), cuboid bị kéo dài hẳn ra khỏi thân xe so với đoạn f0–9 (`l` tăng `+25%` từ `4.35 m` lên `5.44 m`, `size_cv = 0.1111`) trong khi cụm điểm LiDAR không đổi → xác nhận đúng lỗi gán nhãn (`LBL`).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu khi xem `track_health_03.csv` thấy `track 4` và `track 6` có `size_cv = 0.0208–0.0210` (khác `0.0`), mình định hạ ngưỡng `size_cv` xuống `0.015` để bắt thêm `size_drift`; nhưng khi kiểm tra bước nhảy vận tốc (`implied_speed = 84.4–84.5 m/s` tại frame `11→12`) thì nhận ra `size_cv ~ 0.021` chỉ là hệ quả phụ do hai xe có kích thước hơi khác nhau bị tráo ID (ID swap), không phải lỗi trôi kích thước — nên giữ nguyên `size_cv: 0.05` để tránh báo trùng cờ và tách đúng bản chất hai họ lỗi.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu (px) của **xe đỗ** so với **xe chạy** trên cùng camera và cùng khoảng frame. Lệch calibration không phụ thuộc vận tốc nên xe đỗ và xe chạy lệch gần như nhau (`seq01 cam03` f8–19: xe đỗ `18.71 px`, xe chạy `20.53 px`), còn lệch đồng bộ tỉ lệ với tốc độ nên xe đỗ vẫn khớp còn xe chạy lệch mạnh (`seq03 cam05` f0–9: xe đỗ `1.93 px`, xe chạy `12.48 px`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - Nâng cấp CVAT local lên `v2.85.0`, đóng gói `../d27-cvat/seq01.zip` (`20 frames × 3 cameras`) và dựng task `D27-P3RIOD-seq01` (nạp đủ 10 track cuboid từ `data/sequence_01/labels.json`).
  - Hoàn thiện mục **T1 · Ba nhân chứng (frame 0, `sequence_01`)** trong `TEAM.md` (`track 4` xe đỗ, `track 8` xe chạy, xác nhận 3 nhân chứng đồng ý nhau).
  - Chủ trì lập, rà soát và chốt `ket-qua/thresholds.yaml` (giữ cứng `calib_deg: 0.5`, đầy đủ `# lý do:` dẫn số từ `track_health_01..04.csv`, đồng bộ đủ 8 luật Nhánh B), vượt qua `python -m labkit --checkpoint thresholds`.
  - Xác nhận trực quan 2 cờ của `sequence_01` (`calib_step` trên `cam03` f10 `track 4` và `size_drift` trên `cam01` f12 `track 3`), được ghi tại dòng `13–14` của `ket-qua/audit_log.csv` (trong tổng `13/30` lượt) và xác nhận `checked=yes, correct=yes` tại dòng `2–3` của `ket-qua/flags_01.csv` (góp phần hoàn tất `9/9` cờ đúng).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là **lệch đồng bộ thời gian (time sync)** giữa camera và LiDAR/cuboid 3D. Khi lệch một khoảng thời gian $\Delta t$, xe đỗ ($v \approx 0$) không dịch chuyển nên hình chiếu vẫn khớp thân xe, còn xe chạy đã đi thêm quãng đường $v \cdot \Delta t$ nên hộp chiếu lệch khỏi ảnh khoảng 10 px (nếu lệch calibration thì cả xe đỗ lẫn xe chạy phải lệch như nhau). Mã nguyên nhân gốc: **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Khóa ngưỡng (tag `lock-d27`) để giữ `sequence_05` là tập kiểm tra độc lập (hold-out), chống rò rỉ dữ liệu và chống tinh chỉnh quá khớp (overfitting) bộ ngưỡng vào chính các lỗi trên tập kiểm tra. Nhờ đó kết quả `flags_holdout.csv` phản ánh trung thực độ chính xác và khả năng tổng quát của bộ quy tắc khi gặp dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - **Hai nguyên nhân có thể:** (1) **Tráo track ID (ID swap, mã `LBL`)** — cùng một `track_id` bị gắn sang một chiếc xe khác ở cách khoảng 8 m tại frame kế tiếp (ở 10 Hz tương đương 80 m/s); (2) **Lỗi đặt sai vị trí cuboid / box nhảy 1 frame (mã `LBL`/`MDL`)** — cuboid của track đó bị đặt vọt ra vị trí sai hoặc khoảng trống rồi quay lại ở frame sau.
     - **Một lượt mở ảnh để phân biệt:** Mở CVAT tại đúng frame xảy ra bước nhảy trên camera quan sát rõ khu vực đó: nếu cuboid của `track_id` đang ôm khít thân **một chiếc xe khác** (có điểm LiDAR của xe khác bên trong) thì là **ID swap**; còn nếu cuboid **trôi ra ngoài thân xe / rơi vào vùng không có xe thật** thì là **lỗi đặt vị trí cuboid 1 frame**.
