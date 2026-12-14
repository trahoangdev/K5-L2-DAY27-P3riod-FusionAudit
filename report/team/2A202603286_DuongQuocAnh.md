# Báo cáo cá nhân — DuongQuocAnh-2A202603286

## 1. Thông tin thành viên

- Họ tên: Dương Quốc Anh
- MSSV: 2A202603286
- Email: qanhanh06@gmail.com
- Bí danh & vai trò trong nhóm: `P4` — Trưởng QC (phụ trách máy CVAT `sequence_04` / `D27-P3RIOD-seq04`; chịu trách nhiệm chính `ket-qua/check_report.md`, `ket-qua/qc6.csv`, `ket-qua/decision.md` và kiểm mọi nhận định có con số).

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất giữ cứng `calib_deg: 0.5` (`≈ 9 px @ fx=1000`, phân tách rõ giữa nhóm sạch `1.4–3.1 px` và `seq01 cam03` lỗi `18.7–20.5 px / 1.10°`), `moving_px: 6.0` (tách rõ gap sạch `≤ 1.52 px` khỏi `seq03 cam05` gap `+10.55 px`), `size_cv: 0.05` (sạch `0.0000` vs `seq01 track 3` `0.1111`), `yaw_jump_deg: 120` (sạch `0°` vs `seq03 track 2` `180°`), `v_max_car_ms: 50` (xe chạy thật `≤ 13.4 m/s` vs `seq03 track 4/6` `84 m/s`), `no_support_frames: 3` & `min_points: 10` (xe thật `336–735 pts` vs `seq04 track 90` `0 pts`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Trên `sequence_04` (máy phụ trách của `P4`), kiểm tra 2 cờ đều **đúng**: (1) `track 5` (`cam01`/`cam05`, frame `0–19`) báo `size_plausible` là **đúng** vì nhãn `Car` có `l = 9.50 m` gấp đôi xe con bình thường (gây lệch hình chiếu riêng `9.3 px` trên `cam01` và `7.8 px` trên `cam05`); (2) `track 90` (vùng `cam01`/`cam05`, frame `4–11`) báo `no_support` là **đúng** vì có `0` điểm LiDAR trong hộp và không khớp detection 2D nào (box ma `MDL`/`LBL`).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu thấy một vài frame lẻ trên `sequence_04` (`cam01` frame 0 trung vị `6.9 px`, `cam05` một số frame `4.4–5.3 px`) nên nghi ngờ có lệch calibration nhẹ; nhưng khi tách riêng residual từng track thì phát hiện phần tăng đó đến từ `track 5` bị kéo dài sai kích thước (`l = 9.50 m`, lệch `9.3 px` trên `cam01`, `7.8 px` trên `cam05`), còn toàn bộ các xe khác khớp ở mức `1.8–2.9 px` → đổi kết luận sang **camera sạch**, chỉ `Rework` riêng `track 5` và `track 90` thay vì Hold cả camera.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Bảng trung vị độ lệch hình chiếu (px) giữa **xe đỗ** và **xe chạy** theo từng camera và khoảng frame (`ket-qua/check_report.md`). Trên `sequence_01 cam03` (f8–19), cả xe đỗ (`18.71 px`) lẫn xe chạy (`20.53 px`) đều lệch tương đương → lỗi **calibration (`SNS`)**; ngược lại trên `sequence_03 cam05` (f0–9), xe đỗ vẫn khớp (`1.93 px`) còn xe chạy lệch mạnh (`12.48 px`, gap `+10.55 px`) → lỗi **đồng bộ thời gian (`SNS`/`PRC`)**.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - Đóng gói dữ liệu CVAT `../d27-cvat/seq04.zip` (`20 frames × 3 cameras`) cho máy `P4` (`sequence_04`).
  - Chủ trì biên soạn `ket-qua/check_report.md`: bảng tổng hợp ban đầu `8/8`, cập nhật thành `9/9` dòng cờ đúng cho 7 sự kiện tại `9161dfe` trên `sequence_01..04`, kiểm chứng `sequence_02` sạch và bảng trung vị px xe đỗ/xe chạy Nhánh B cho toàn bộ `12` cặp camera × sequence (kèm tách đoạn `f0–7`/`f8–19` và `f0–9`/`f10–19`).
  - Chủ trì điền `ket-qua/qc6.csv`: đầy đủ `15` dòng (`cam01, cam03, cam05 × sequence_01..05`), bản tại `9161dfe` bao gồm kết quả trước khóa của `sequence_05` từ `ket-qua/flags_holdout.csv` (`cam01` lệch calibration `0.75°` từ frame `12–19` với xe đỗ `13.40 px` / xe chạy `12.41 px`, và ID swap `track 3–8` tốc độ `95 / 91 m/s` tại `f14→15`).
  - Chủ trì viết `ket-qua/decision.md`: `14` dòng quyết định theo đơn vị nhỏ nhất (từng camera/đoạn frame/track cho cả `sequence_01..05`) khớp 100% với `ket-qua/qc6.csv`, mỗi dòng đều có con số bằng chứng và điều kiện mở lại cụ thể.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time sync)** giữa camera và LiDAR/nhãn 3D. Vì nếu lệch calibration (ngoại tham số góc đặt camera), mọi đối tượng đều dời một khoảng pixel gần như nhau bất kể vận tốc; ngược lại, khi lệch thời gian $\Delta t$, xe đỗ ($v = 0$) không dịch chuyển nên vẫn khớp ảnh, còn xe đang chạy dịch chuyển một đoạn $v \cdot \Delta t$ nên hộp 3D chiếu lên ảnh bị lệch khoảng 10 px so với thân xe. Mã nguyên nhân: **`SNS`** hoặc **`PRC`** (lỗi đồng bộ cảm biến / quy trình đồng bộ thời gian).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ `sequence_05` là tập **kiểm tra độc lập (hold-out)**, tránh rò rỉ thông tin (data leakage) và tránh tinh chỉnh quá khớp (overfitting) ngưỡng theo lỗi của chính tập kiểm tra. Nếu xem kết quả trên `sequence_05` rồi mới sửa ngưỡng, tỉ lệ bắt lỗi và số cờ sai sẽ bị thổi phồng giả tạo, không còn phản ánh đúng khả năng tổng quát của bộ kiểm tra trên dữ liệu mới. Gắn tag `lock-d27` giúp đóng băng bằng chứng ngưỡng trước khi chạy hold-out.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - **Hai nguyên nhân có thể:** (1) **ID swap (tráo track ID)** — track ID bị gán nhầm sang một xe khác cách đó khoảng ~8 m ở frame kế tiếp (nhịp 0,1 s → 80 m/s, mã `LBL`); (2) **Cuboid nhảy vị trí / box ma 1 frame** — cùng một track nhưng cuboid bị đặt lệch đột ngột ra khoảng trống ở 1 frame rồi bật lại (mã `LBL` hoặc `MDL`).
     - **Một lượt mở ảnh để phân biệt:** Mở CVAT tại đúng frame phát sinh bước nhảy trên camera nhìn rõ xe đó (kèm đối chiếu frame liền trước): nếu cuboid đang ôm khít **một xe khác** ở vị trí/làn khác là **ID swap**; nếu cuboid **nằm lệch ra ngoài thân xe / không khớp điểm LiDAR của xe nào** là **lỗi vị trí cuboid / box nhảy 1 frame**.
