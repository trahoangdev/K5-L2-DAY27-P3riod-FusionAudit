# Chọn frame để kiểm tra trên CVAT · P3riod

Các đề xuất dưới đây dựa trên số đo từ bốn sequence thực hành. P1 và P3 đã xác nhận hai cờ camera trong [nhật ký](audit_log.csv). Nhóm chưa khảo sát các tính năng tương đương ở bản trả phí.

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

Trang `local/triage/index.html` mở được ngoại tuyến. Đầu trang hiển thị hai frame liền kề ở đầu mỗi đoạn có cờ. Nếu đoạn bắt đầu ở F00, công cụ lấy frame cuối và frame kế tiếp. Chọn số frame để xem cỡ mẫu ở đúng ô trên lưới. [Bảng số liệu](camera_medians.csv) tổng hợp theo camera trên cả sequence.

## So sánh với bản cũ của nhóm

Phép thử trên trình duyệt dùng cùng dữ liệu seq01–04. Mục tiêu là đọc hai trung vị cho từng frame ở hai phía của mỗi mốc thay đổi. Với [lưới cũ tại cac66da](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/cac66da/ket-qua/tinh-nang/triage.html), mỗi lần chọn một ô hiện một cặp số. Bản mới đặt các cặp cạnh nhau ngay khi mở trang.

| Mốc cần kiểm tra | Đỗ / chạy trước mốc (px) | Đỗ / chạy sau mốc (px) | Số ô phải chọn trước | Số ô phải chọn sau |
| --- | ---: | ---: | ---: | ---: |
| Seq01 cam03 F07 → F08 | 1,46 / 3,49 | 19,09 / 22,17 | 2 | 0 |
| Seq03 cam05 F09 → F10 | 1,74 / 9,42 | 2,17 / 6,25 | 2 | 0 |
| **Hai mốc, 4 frame, 8 trung vị** | | | **4** | **0** |

Seq02 và seq04 không có đoạn cờ camera nên không phát sinh cặp so sánh. Đối chiếu 240/240 ô cho cùng số liệu và cỡ mẫu ở cả hai phiên bản. Số ô cần chọn chỉ đo thao tác trên lưới. Không tính lượt xem ảnh CVAT đã tiết kiệm từ phép thử này.

## Kịch bản trình diễn của Trà trong 110 giây

Mở [slide 6 bổ sung](tinh-nang/slide-06.pdf) sau năm trang của [bài chính](present.pdf). Chuẩn bị sẵn trang HTML theo hai lệnh trên.

| Thời gian | Thao tác và nội dung trình bày |
| --- | --- |
| 0–20 giây | Chỉ vào cam03 của seq01. Từ F08, cả hai nhóm xe lệch hơn 19 px. Cần phân biệt lỗi camera với lỗi chỉ ảnh hưởng xe chạy. |
| 20–50 giây | Chuyển sang trang HTML. So F07 với F08, rồi chọn F08. Mỗi nhóm có 4 mẫu. Cả hai cùng lệch nên kiểm tra hiệu chuẩn trước. |
| 50–75 giây | Chọn F10 của seq03 cam05. Chênh lệch chạy trừ đỗ giảm từ 7,67 xuống 4,09 px, dưới mức 6 px. Chỉ riêng độ lệch 6,25 px của xe chạy chưa đủ để kéo dài cờ. |
| 75–95 giây | Trở lại slide 6. Để đọc đủ 8 trung vị, trước đây phải chọn 4 ô. Giờ 2 bảng hiển thị sẵn các số này. |
| 95–110 giây | Nêu giới hạn. Ghép nhầm detection có thể làm sai kết quả. Nhóm đề xuất CVAT hiển thị cặp frame và cỡ mẫu ngay bên cạnh job để người kiểm tra đối chiếu. |

Chênh lệch được tính trước khi làm tròn hai trung vị. Nếu thiếu nhóm đối chứng, bảng hiện dấu “—”. Nếu không có frame kế bên, công cụ không tạo cặp so sánh.

## Đo phạm vi cần xem xét

| Sequence | Tổng ô camera × frame | Ô thuộc đoạn có cờ camera | Ô đề xuất xem đầu tiên |
| --- | ---: | ---: | ---: |
| 01 | 60 | 12 | 1 |
| 02 | 60 | 0 | 0 |
| 03 | 60 | 10 | 1 |
| 04 | 60 | 0 | 0 |
| Tổng | 240 | 22 | 2 |

Danh sách ban đầu gồm 2/22 ô thuộc các đoạn có cờ. P1 xem seq01 cam03 F10. P3 xem seq03 cam05 F00, F09 và F10. Bốn lượt này xác nhận hai cờ camera. Nhóm chưa đo được số lượt tiết kiệm khi dùng công cụ. Riêng công cụ dùng 0 lượt ảnh.

## Giới hạn và kiểm tra

- Công cụ chỉ đề xuất cho cờ camera. Seq04 có hai cờ theo track cần xem riêng. Thiếu một nhóm xe thì không đề xuất frame.
- Detection 2D mô phỏng có nhiễu. Chọn tâm gần nhất có thể ghép sai xe. Cờ màu trên một frame không đủ kết luận nguyên nhân.
- Có dùng Codex để viết mã và tổng hợp số liệu. Đã so khớp 12 trung vị theo cặp nhóm với kết quả tính độc lập và kiểm tra 240 ô, gồm 12 ô lệch chung, 10 ô lệch theo chuyển động và 218 ô trong ngưỡng.
