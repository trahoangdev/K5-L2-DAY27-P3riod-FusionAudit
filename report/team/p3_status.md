# Tiến độ P3 · cập nhật sau pull ngày 14/12/2026

## Đồng bộ Git

Đã chạy git pull --ff-only trên codex/p3-day27-review, kết quả Already up to date. Đã fetch main và P2. Main hiện tại cac66da, P2 hiện tại 953fd84. Chưa merge các cập nhật mới này vào nhánh P3. Không có tag lock-d27 trên remote tại thời điểm kiểm tra.

## Phần Long đã hoàn tất

- Nhật ký hiện giữ 12 dòng sau yêu cầu bỏ F05, gồm 2 lượt sequence 01, 8 lượt sequence 03, 2 lượt sequence 04.
- Track 2 hiện giữ F06, F09, F10. Lịch sử từng xác nhận mở F05 được bảo lưu trong audit_adjustments.md. Số dòng nhật ký sau chỉnh không chứng minh F05 chưa từng được mở.
- Đã ghi kết quả P1, P3 và P4, xác nhận 9/9 dòng cờ. Ba dòng cờ của cặp track 4–6 là cùng một sự kiện.
- review_links.csv liên kết track phụ 6 vào ảnh đã ghi, không thêm lượt.
- Đã cập nhật báo cáo cá nhân, báo cáo nhóm, bằng chứng và PDF 5 slide.
- moving_only đã chốt đúng theo xác nhận bổ sung của Long. SNS/PRC là nguyên nhân đề xuất, chưa đo trực tiếp độ trễ timestamp.

## Kết quả kiểm tra tại nhánh P3

- check_reviews.py pass, precision phần đã xem 9/9.
- labkit checkpoint flags pass theo nhật ký sau điều chỉnh.
- labkit checkpoint submit chưa pass vì nhánh P3 thiếu flags_holdout.csv.
- Không tính recall khi thiếu nhãn chuẩn.

## Cập nhật ở main và P2

Main đã có kết quả sequence 05 và slide từ P4. P2 ghi rõ đây là lần chạy trước khóa, không được gọi là T4 hợp lệ sau lock-d27. P2 bổ sung kiểm quỹ, kiểm điều kiện hold-out, so sánh frame kề và demo bonus. Các thay đổi mới này chưa tích hợp vào P3.

## Việc còn lại của Long

1. Bàn giao audit_adjustments.md cho nhóm để thống nhất việc bỏ F05 và điều kiện khóa, tránh diễn giải số dòng mới thành xác nhận không mở F05.
2. Phối hợp P2/P4 tích hợp kết quả, phân biệt kết quả 05 trước khóa với quy trình hold-out hợp lệ. Không chạy lại 05 hoặc tự tạo tag để hợp thức hóa lịch sử.
3. Sau khi nhóm thống nhất hồ sơ và quy trình, cập nhật báo cáo nhóm, slide cuối và đối soát checkpoint submit.
4. Điều phối trình bày và từng thành viên tự nộp LMS.

Script dựng PDF dùng reportlab và font Arial trên Windows. PDF xuất sẵn tại ket-qua/present.pdf.
