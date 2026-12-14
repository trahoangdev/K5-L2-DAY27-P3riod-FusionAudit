# P2 · Kiểm tra cờ trước khi khóa ngưỡng

**9 dòng cờ, 7 sự kiện nghi vấn, chưa xác nhận bằng mắt.** Hai cờ tốc độ và một cờ đổi ID cùng liên quan tới cặp track 4–6 ở một bước chuyển frame. [Nhật ký của P3](audit_log.csv) là nguồn xác nhận lượt mở. Bảng dưới chỉ là kế hoạch.

## Lượt xem đề xuất cho P3

Mỗi frame trong bảng là một lượt nếu mở lần đầu trên camera đó. Tổng dự kiến 12 lượt, gồm 4 ở máy P1, 1 ở P2, 5 ở P3 và 2 ở P4. Còn 18/30 lượt nếu thực hiện đúng kế hoạch này. Có thể dành 6–8 lượt cho sequence 05.

| Máy · seq | Camera | Frame | Track ghi nhật ký | Cờ cần kiểm tra | Câu hỏi khi xem |
| --- | --- | --- | --- | --- | --- |
| P1 · 01 | cam03 | 07, 08 | 4 | [calib_step](flags_01.csv) | Track 4 tăng từ 1,19 lên 18,97 px. Xe chạy 7 cũng tăng từ 3,03 lên 23,64 px. Hai hình chiếu có cùng lệch từ F08 khi các hộp vẫn khớp LiDAR? |
| P1 · 01 | cam01 | 09, 10 | 3 | [size_drift](flags_01.csv) | Hộp dài thêm 25%. Hình dáng xe và cụm điểm có thay đổi tương ứng không? |
| P2 · 02 | cam03 | 01 | 7 | [Đối chứng, không có cờ](flags_02.csv) | Chênh lệch giữa hai nhóm xe đạt đỉnh 4,48 px tại F01. So xe chạy 7 với xe đỗ 4. Chỉ mở nếu P3 phân bổ lượt, không thêm dòng vào tệp cờ. |
| P3 · 03 | cam05 | 03 | 7 | [moving_only](flags_03.csv) | So xe chạy 7 lệch 14,71 px với xe đỗ 6 lệch 1,48 px. Xe nào lệch thân trên ảnh? |
| P3 · 03 | cam01 | 05, 06 | 2 | [yaw_flip](flags_03.csv) | Đối chiếu đầu xe và hướng cuboid trước và sau bước nhảy 180°. Đường bao hộp có thể trùng khi quay 180°. |
| P3 · 03 | cam01 | 11 | 4 | [implied_speed, id_swap](flags_03.csv) | Xác định vị trí tương đối của hai xe và ID 4, 6 trước khi nhảy. |
| P3 · 03 | cam01 | 12 | 6 | [implied_speed, id_swap](flags_03.csv) | Hai xe có giữ nguyên vị trí nhưng đổi ID? Ghi rõ cả hai ID trong finding nếu đủ bằng chứng. |
| P4 · 04 | cam01 | 00 | 5 | [size_plausible](flags_04.csv) | Hộp dài 9,50 m có bao cả khoảng trống hoặc xe bên cạnh không? |
| P4 · 04 | cam01 | 04 | 90 | [no_support](flags_04.csv) | Vị trí chiếu có xe thật không? Kiểm thêm che khuất trước khi gọi là hộp ma. |

Nếu cần xác minh đoạn kết, P3 có thể ưu tiên seq03 cam01 F10 cho track 2 và seq03 cam05 F10 cho track 7. Các lượt bổ sung này chưa tính trong 12 lượt trên.

## Cách ghi nhận

1. P3 ghi từng lượt mới vào nhật ký, gồm cả lý do và kết quả cụ thể. Không sao chép kế hoạch sang nhật ký như thể đã xem.
2. P2 đọc kết luận của từng cờ. Chỉ điền `checked=yes` và `correct=yes` hoặc `correct=no` khi có căn cứ. Nếu một lượt phục vụ nhiều luật, ghi rõ những luật đã kiểm tra. Nếu thiếu bằng chứng thì để trống.
3. Chạy hai lệnh dưới từ gốc repo. Lệnh đầu kiểm tra mức bao phủ từng luật và đối chiếu sequence, frame, camera hoặc track. Lệnh sau kiểm tra cấu trúc và quỹ lượt mở. Cả hai đều không xác minh nội dung lời nhận xét.

```powershell
python scripts/check_reviews.py
python -m labkit --checkpoint flags
```

## Ghi chú trình bày của Trà

**Slide 2 · Kết quả bộ kiểm định.** Bốn sequence cho lần lượt 2, 0, 5 và 2 cờ. Ở seq03, tốc độ trung vị của track 4 và 6 chỉ 0,55 và 0,45 m/s, nhưng cả hai nhảy hơn 8,44 m trong 0,1 giây. Khi ghép chéo, sai lệch lớn nhất còn 0,10 m. Đây là lý do nhánh B kiểm tra hai ID cùng lúc. Sau khi có nhật ký, chọn một cờ đúng và một cờ sai nếu có, dẫn dòng CSV và báo số đúng trên số đã xem. Nếu chưa thấy cờ sai, nói rõ giới hạn của mẫu. Seq02 có 0 cờ nên không thể dùng làm ví dụ cờ sai.

**Slide 4 · Kiểm tra độc lập.** Trước khi có tag và dữ liệu, trạng thái seq05 là chưa kiểm. Sau khi push `lock-d27`, chạy đúng một lần với mã và ngưỡng đã khóa. Báo số cờ theo luật, camera hoặc track, đoạn frame, số cờ đã xem và phần chưa đủ bằng chứng. Trích `flags_holdout.csv` và nhật ký. Không công bố recall khi thiếu mẫu số.

**Demo tùy chọn.** Chạy [công cụ chọn frame](cvat_features.md). So seq01 cam03 F08 với seq03 cam05 F03. Giải thích vì sao bộ lọc chọn 2 ô khởi đầu từ 22 ô có cờ camera. Đây là số ô đề xuất, chưa đo mức tiết kiệm lượt xem thực tế.
