# Báo cáo cá nhân — HoangTrongTra-2A202603342

## 1. Thông tin thành viên

- Họ tên: Hoàng Trọng Trà
- MSSV: 2A202603342
- Email: trahoangdev@gmail.com
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, Git/tag `lock-d27`, phụ trách máy CVAT `sequence_02` & `sequence_05`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Đề xuất giữ `moving_speed_ms = 1,0` m/s. Trong 41 track thực hành, 25 track có vận tốc trung vị tối đa 0,75 m/s, 16 track còn lại đạt ít nhất 6,77 m/s.
- Sequence 02 trên máy P2 có 0 cờ. Với sequence 03, P2 đối chiếu số liệu với quan sát của P3 ở cam03 F11–12. P3 ghi nhận cả hai ID đổi xe và P4 xác nhận cùng kết luận. P2 dùng lại bằng chứng này cho track 6, không mở thêm ảnh.
- Vận tốc trung vị của track 4 và 6 chỉ 0,55 và 0,45 m/s. Tại F11→12, vận tốc tức thời lại đạt 84,46 và 84,44 m/s. Sau khi ghép chéo, hai tâm chỉ cách vị trí cũ 0,099 và 0,061 m, cả ba kích thước đều khớp. Vì vậy kết luận là đổi ID (LBL).
- Để phân biệt hai lỗi, so nhóm đỗ và nhóm chạy trong cùng frame. Ở seq01 cam03 F08, hai trung vị lần lượt là 19,09 và 22,17 px, nghi hiệu chuẩn. Ở seq03 cam05 F03, hai giá trị là 1,71 và 15,50 px, nghi lệch thời gian.

## 3. Bằng chứng

- Trên máy P2, CVAT 2.85.0 đã nhận task `D27-P3RIOD-seq02` (#56, job #64) qua chức năng tạo task từ bản sao lưu. Đã đối chiếu 20 frame, đủ 60/60 cặp ma trận camera khớp gói nhập và 200/200 cuboid khớp frame, ID, vị trí, hướng và kích thước trong dữ liệu nguồn. Bước kiểm tra dữ liệu nhập này dùng 0 lượt ảnh.
- Hai luật bổ sung trong [bộ kiểm định](../../scripts/fusion_checks_l2.py) là `ground_offset` và `id_swap`. Các trường hợp thử nằm trong [test_branch_b.py](../../tests/test_branch_b.py).
- Bốn bảng `track_health` và [ngưỡng P1 đã rà soát](../../ket-qua/thresholds.yaml) dùng cho lần chạy thực hành. [Cờ seq03](../../ket-qua/flags_03.csv) dòng 4–6 cùng mô tả một lần chuyển frame. Cần tránh đếm ba lần cùng một sự kiện.
- [Bảng trung vị](../../ket-qua/camera_medians.csv) có 12 dòng số liệu. [Công cụ chọn frame](../../ket-qua/tinh-nang/fusion_triage.py) chỉ dùng số liệu sequence 01–04. P2 thêm bảng so sánh F07–08 của seq01 và F09–10 của seq03. Đọc 8 trung vị trên bản cũ cần chọn 4 ô, bản mới hiển thị sẵn. [Slide 6 và kịch bản demo](../../ket-qua/cvat_features.md) ghi rõ cách đo.
- [Đối soát lượt xem và ghi chú slide 2, 4](../../ket-qua/p2_review.md). [Công cụ soát nhật ký](../../scripts/check_reviews.py) kiểm tra các cờ đã đánh dấu và đếm số cờ có dòng nhật ký khớp.
- P3 xác nhận cờ `moving_only` của seq03 cam05 qua ba lượt F00, F09 và F10 đã ghi. P2 đối chiếu được 9/9 cờ đúng theo nhật ký, tương ứng 7 sự kiện. Nhóm chưa đo trực tiếp độ trễ giữa camera và LiDAR.
- Có dùng Codex hỗ trợ lập trình và tổng hợp số liệu. Đã chạy kiểm thử với dữ liệu giả và đối chiếu các bước nhảy với tọa độ từng frame. P2 đối chiếu danh sách của P3 với bốn lượt cam01 F05, F06, F09 và F10 của track 2. Sau khi P3 bỏ F05, checkpoint `flags` đạt với 12 dòng dữ liệu. [Ghi chú của P3](audit_adjustments.md) giữ lại xác nhận ban đầu để đối soát. P2 đã tích hợp bản nhóm duyệt vào `main` tại `e705889` và kiểm tra lại cả 5 checkpoint. Tag `lock-d27` ghi nhận bản tổng hợp ngày 15/12/2026. Kết quả seq05 đã có từ `fe17a2f` trước khi khóa, với 6 luật. P2 giữ nguyên tệp và không chạy lại seq05.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nghi lệch đồng bộ thời gian giữa camera và LiDAR. Kiểm tra timestamp và độ lệch theo vận tốc trên nhiều track. Chọn SNS nếu sai ở cảm biến, PRC nếu sai ở bước ghép frame.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Khóa trước để đo khả năng áp dụng trên dữ liệu chưa dùng khi chọn ngưỡng. Tag lưu đúng phiên bản mã và cấu hình để coach có thể kiểm tra lại.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Có thể đổi ID giữa hai xe hoặc đặt sai tâm một cuboid. Dùng số liệu frame trước để dự kiến vị trí hai xe, sau đó mở frame ngay sau bước nhảy trên camera thấy cả hai. Nếu hai hộp vẫn ôm xe nhưng đổi vị trí của nhau thì nghi đổi ID. Nếu một hộp lệch khỏi cả xe và cụm điểm thì nghi sai tâm. Nếu thiếu bằng chứng thì giữ Hold.
