# Chọn frame để kiểm tra trên CVAT · P3riod

Các đề xuất dưới đây dựa trên số đo từ bốn sequence thực hành. P1 và P3 đã xác nhận hai cờ camera trong [nhật ký](audit_log.csv). Nhóm chưa khảo sát các tính năng tương đương ở bản trả phí.

## Ba thẻ tính năng cho người duyệt job 3D

Nhóm dùng CVAT local 2.85.0 để đối chiếu cuboid với ảnh ngữ cảnh. Các mô tả dưới đây giới hạn ở thao tác nhóm đã dùng trên job 3D. Mức độ của từng thẻ theo [hướng dẫn nâng cao](../ngay-27/nang-cao-cvat.md).

### Thẻ 1. Tìm frame bắt đầu lệch hiệu chuẩn

| Mục | Nội dung |
| --- | --- |
| Nguồn và họ lỗi | [Seq01, cam03](flags_01.csv), nghi lỗi hiệu chuẩn. Từ F08 đến F19, 12/20 frame liên tiếp vượt 0,5°. |
| Khó khăn | Xem riêng F08 không cho biết sai lệch bắt đầu từ lúc nào. Người duyệt cần so F07 và F08 trên cùng camera. |
| CVAT hiện có | Trên job 3D, người duyệt chọn frame và đối chiếu hình chiếu cuboid với ảnh camera. |
| Còn thiếu | Nhóm phải tổng hợp độ lệch của cả 20 frame bên ngoài job để tìm điểm bắt đầu và độ dài của đoạn lỗi. |
| Hành vi mong muốn | Khi chọn cam03, người duyệt thấy một hàng 20 ô. CVAT đánh dấu F08–19 và đặt F07 cạnh F08 để so sánh. |
| Mức độ | ⭐ Khởi động, đèn tín hiệu camera. |

### Thẻ 2. So sánh xe đỗ và xe chạy

| Mục | Nội dung |
| --- | --- |
| Nguồn và họ lỗi | [Seq03, cam05](flags_03.csv), nghi lệch đồng bộ. Tại F03, trung vị xe đỗ là 1,71 px và xe chạy là 15,50 px. |
| Khó khăn | Một xe chạy lệch khỏi vị trí dự kiến chưa đủ để kết luận cả camera sai hiệu chuẩn. |
| CVAT hiện có | Người duyệt có thể theo dõi từng track qua các frame và so vị trí hộp với thân xe. |
| Còn thiếu | Nhóm phải tách xe theo vận tốc và tính hai trung vị cùng cỡ mẫu bên ngoài CVAT. |
| Hành vi mong muốn | Khi chọn một ô, người duyệt thấy hai trung vị, số mẫu và chênh lệch. Nếu chỉ xe chạy lệch nhiều, CVAT gợi ý kiểm tra đồng bộ. Nếu thiếu một nhóm, CVAT báo thiếu đối chứng. |
| Mức độ | ⭐⭐ Vững, so sánh xe đỗ và xe chạy. |

### Thẻ 3. Chọn frame và track để kiểm tra trước

| Mục | Nội dung |
| --- | --- |
| Nguồn và họ lỗi | Hai đoạn nghi hiệu chuẩn và đồng bộ chiếm 22/240 ô camera × frame của seq01–04. |
| Khó khăn | Nhiều frame liền nhau có cùng dấu hiệu. Người duyệt cần chọn điểm bắt đầu trong quỹ 30 lượt của nhóm. |
| CVAT hiện có | Khi đã biết frame và ID, người duyệt có thể tìm xe trong job và đối chiếu với các xe xung quanh. |
| Còn thiếu | Trong quy trình của nhóm, người duyệt phải đọc CSV rồi tự chọn frame và track đại diện cho từng đoạn có cờ. |
| Hành vi mong muốn | Khi mở danh sách cờ, người duyệt thấy một gợi ý cho từng đoạn đủ hai nhóm xe. Người duyệt quyết định có mở ảnh hay không và ghi lượt thật vào nhật ký. |
| Mức độ | ⭐⭐ Vững, chọn lượt xem ưu tiên. |

## Bản chạy thử kết hợp cả ba thẻ

[Chương trình](tinh-nang/fusion_triage.py) tạo trang HTML độc lập. Trang hiển thị lưới theo camera, hai trung vị và các điểm nên xem trước. Chương trình không tự mở job, sửa nhãn hay ghi nhật ký.

Với mỗi đoạn, chương trình chọn frame có tỷ lệ giữa độ lệch và ngưỡng cao nhất. Khi nghi hiệu chuẩn, chương trình xét trung vị của tất cả xe và chọn xe đỗ gần trung vị nhóm xe đỗ nhất. Khi nghi đồng bộ, chương trình xét chênh lệch chạy trừ đỗ và chọn xe chạy gần trung vị nhóm xe chạy nhất.

| Đoạn có cờ | Gợi ý của chương trình | Lượt thực tế trong [nhật ký](audit_log.csv) |
| --- | --- | --- |
| Seq01 cam03 F08–19 | F08, track 4 | P1 xem F10, track 4. |
| Seq03 cam05 F00–09 | F03, track 7 | P3 xem F00, F09 và F10, track 7. F10 dùng để đối chứng. |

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

Công cụ đề xuất 2 trong 22 ô có cờ và tự mở 0 ảnh. Nhóm đã dùng 4 lượt CVAT để xác minh hai cờ camera. Chưa có phép đo số lượt mở ảnh tiết kiệm được.

## Giới hạn và kiểm tra

- Công cụ chỉ đề xuất cho cờ camera. Seq04 có hai cờ theo track cần xem riêng. Thiếu một nhóm xe thì không đề xuất frame.
- Detection 2D mô phỏng có nhiễu. Chọn tâm gần nhất có thể ghép sai xe. Cờ màu trên một frame không đủ kết luận nguyên nhân.
- Có dùng Codex để viết mã và tổng hợp số liệu. Đã so khớp 12 trung vị theo cặp nhóm với kết quả tính độc lập và kiểm tra 240 ô, gồm 12 ô lệch chung, 10 ô lệch theo chuyển động và 218 ô trong ngưỡng.
