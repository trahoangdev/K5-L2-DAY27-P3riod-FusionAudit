# Trạng thái P3 trước khóa

- Nhánh review đã tích hợp P1, P2 và P4. Chưa merge main hoặc khóa tag.
- Nhật ký 13/30 lượt, còn 17. Theo sequence lần lượt 2, 0, 9, 2. Sequence 03 chỉ còn một lượt.
- Track 2 có 4 lượt, vượt giới hạn 3. Giữ nguyên nhật ký, cần báo coach và ghi nhận cách xử lý.
- 9 dòng cờ, 8 xác nhận đúng, 0 sai, một moving_only chưa xác nhận. Precision phần đã xem 8/8, không đại diện recall.
- review_links.csv là bảng liên kết track phụ vào lượt ảnh gốc. Không tính là lượt mới và không tự xác nhận cờ.
- Cam05 còn nghi vấn đồng bộ dựa trên chênh trung vị 9,7 px. Cần xác minh hình chiếu trong cùng frame và timestamp. QC của P4 vẫn ghi Rework, cần P4 thống nhất căn cứ với trạng thái nghi vấn trước bàn giao.
- P2 cần rà cấu hình kết hợp ngưỡng P1 với tham số hai luật B. Không tự khóa trước khi hoàn tất đối soát.
- Chưa có sequence 05 hoặc kết quả hold-out. Sau khi nhóm khóa tag, P2 chạy một lần, P3 cập nhật slide 4 và báo cáo.
- Script dựng PDF cần reportlab và font Arial trên Windows. PDF đã được xuất sẵn trong ket-qua/present.pdf.
- tests/test_labkit.py, tests/test_branch_b.py và bốn test review đều pass.
- check_reviews.py chỉ còn báo thiếu xác nhận moving_only. labkit checkpoint flags còn lỗi track 2 vượt một lượt.

Phần tiếp theo của Long là bàn giao hồ sơ này để P4 quyết định mức Hold/Rework có căn cứ cho cam05, phối hợp xử lý lượt vượt với coach và thu kết quả hold-out từ P2. Không cần mở thêm ảnh để xác nhận lại track 6.
