# Chọn frame để kiểm tra trên CVAT · P3riod

Các đề xuất dưới đây dựa trên số đo từ bốn sequence thực hành. Nhóm chưa xác nhận cờ bằng ảnh. Chưa khảo sát các tính năng tương đương ở bản trả phí.

## Ba tính năng kết hợp

| Tính năng | Căn cứ | Thao tác mong muốn |
| --- | --- | --- |
| Bản đồ độ lệch theo camera | Seq01 cam03 có 12/20 frame liên tiếp vượt 0,5° từ F08. | Khi xem danh sách job, người kiểm tra có thể tìm ngay điểm đổi trạng thái trên lưới thời gian, trước khi mở ảnh. |
| So sánh xe đỗ với xe chạy | Seq03 cam05 F03 có trung vị 1,71 px và 15,50 px. Chỉ nhìn một hộp khó tách hai giả thuyết. | Chọn ô để đọc hai trung vị và cỡ mẫu. Đánh dấu nhóm chạy lệch nhiều để ưu tiên kiểm tra đồng bộ. |
| Chọn frame đại diện | Hai cờ camera bao phủ 22 ô trong tổng số 240 ô. Nhiều frame liền nhau cùng vượt ngưỡng. | Đề xuất một frame và track cho mỗi đoạn có đủ hai nhóm xe. Người kiểm tra quyết định có cần kiểm tra thêm hai đầu đoạn hay không. |

CVAT dùng để đối chiếu cuboid và ảnh. Phần bổ sung tách riêng việc so sánh nhiều frame, tính trung vị theo vận tốc và chọn điểm bắt đầu kiểm tra. Chương trình chạy độc lập, không ghi annotation hoặc tự mở job.

## Chạy từ gốc repo

```powershell
python ket-qua/tinh-nang/fusion_triage.py
Start-Process local/triage/index.html
```

Mở [bảng số liệu](camera_medians.csv) nếu cần đối chiếu. Để demo, chọn seq01 cam03 F08 rồi seq03 cam05 F03. So sánh hai nhóm xe và xem frame ưu tiên dưới mỗi bảng.

## Đo phạm vi cần xem xét

| Sequence | Tổng ô camera × frame | Ô thuộc đoạn có cờ camera | Ô đề xuất xem đầu tiên |
| --- | ---: | ---: | ---: |
| 01 | 60 | 12 | 1 |
| 02 | 60 | 0 | 0 |
| 03 | 60 | 10 | 1 |
| 04 | 60 | 0 | 0 |
| Tổng | 240 | 22 | 2 |

So với duyệt toàn bộ đoạn bị cờ, danh sách ban đầu còn 2/22 ô. Đây là số ứng viên tính từ dữ liệu. Số lượt tiết kiệm thực tế và số lỗi xác nhận được vẫn cần đo với nhật ký của P3. Riêng công cụ dùng 0 lượt ảnh.

## Giới hạn và kiểm tra

- Công cụ chỉ đề xuất cho cờ camera. Seq04 có hai cờ theo track cần xem riêng. Thiếu một nhóm xe thì không đề xuất frame.
- Detection 2D mô phỏng có nhiễu. Chọn tâm gần nhất có thể ghép sai xe. Cờ màu trên một frame không đủ kết luận nguyên nhân.
- Có dùng Codex để viết mã và tổng hợp số liệu. Đã so khớp 12 trung vị theo cặp nhóm với kết quả tính độc lập và kiểm tra 240 ô, gồm 12 ô lệch chung, 10 ô lệch theo chuyển động và 218 ô trong ngưỡng. Cần P1 và P3 đối chiếu kết quả khi xem CVAT.
