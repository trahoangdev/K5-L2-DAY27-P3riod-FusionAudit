# P2 · Đối soát cờ thực hành

**Nhóm xác nhận đúng 9/9 cờ trên seq01–04.** Ba dòng về track 4 và 6 cùng mô tả một sự kiện, nên 9 dòng cờ tương ứng 7 sự kiện.

## Bằng chứng thực tế

[Nhật ký của P3](audit_log.csv) ghi 13/30 lượt, còn 17 lượt toàn nhóm. Riêng seq03 đã dùng 9/10 lượt, track 2 đã dùng 4/3 lượt. P3 đã đối chiếu danh sách mở ảnh. Bốn lượt của track 2 đều thuộc cam01 và khác frame. Không có lượt trùng. Bảng dưới dùng số dòng tính cả tiêu đề CSV, thay cho [kế hoạch ban đầu](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/538b40d/ket-qua/p2_review.md).

| Sequence | Lượt | Cờ có kết luận | Bằng chứng |
| --- | ---: | ---: | --- |
| [01](flags_01.csv) | 2 | 2/2 | Dòng 13–14. P1 xác nhận cam03 F10 lệch chung và hộp track 3 ở cam01 F12 dài hơn thân xe. |
| [02](flags_02.csv) | 0 | Không có cờ | Không tính vào mẫu số precision. |
| [03](flags_03.csv) | 9 | 5/5 | Dòng 2–4 cho cam05, dòng 5–8 cho yaw, dòng 9–10 cho cặp ID 4–6. |
| [04](flags_04.csv) | 2 | 2/2 | Dòng 11–12. P4 xác nhận hộp dài bất thường ở track 5 và hộp không có xe ở track 90. |

## Đối chiếu giới hạn theo track

P3 xác nhận nguyên văn “cam05: 0,9,10; cam01: 5,6,9,10; cam03: 11,12”. Danh sách khớp 9 dòng của seq03. Theo [quy định lượt xem](../RULES.md), F05 và F10 là hai ảnh đối chiếu riêng dù cùng phục vụ kiểm tra một cờ.

| Dòng nhật ký | cam01, track 2 | Vai trò khi kiểm tra yaw |
| --- | --- | --- |
| 5 | F05 | Hướng xe trước khi đổi |
| 6 | F06 | Bắt đầu đảo 180° |
| 7 | F09 | Frame cuối còn đảo hướng |
| 8 | F10 | Hướng trở lại như trước, lượt thứ tư theo thứ tự nhật ký |

Mức 13/30 của nhóm và 9/10 của seq03 không bù được phần vượt 1 lượt của track 2. Theo [quy trình nộp](../SUBMISSION.md), chỉ tạo tag sau khi qua checkpoint `flags`. Bản này chưa đủ điều kiện. Với lần kiểm tra sau, dùng số liệu yaw để định vị hai biên rồi chọn tối đa ba ảnh cho một track.

## Vì sao track 6 dùng được lượt của track 4?

P3 xem cam03 ở F11 và F12, ghi track chính 4 và nêu rõ cả hai xe trong nhận xét. [Liên kết dòng 2](review_links.csv) trỏ tới đúng lượt F12 cho cờ `implied_speed` của track 6 ở [dòng 5](flags_03.csv). P4 đã đối chiếu kết luận đổi ID với P2.

| ID tại F11 | Khoảng cách nếu giữ ID ở F12 | Tốc độ suy ra | Khoảng cách khi ghép với ID còn lại |
| --- | ---: | ---: | ---: |
| 4 | 8,446 m | 84,46 m/s | 0,099 m |
| 6 | 8,444 m | 84,44 m/s | 0,061 m |

Khi ghép chéo, chiều dài, rộng và cao đều khớp. Kết luận LBL cho một sự kiện đổi ID, với hai cờ `implied_speed` và một cờ `id_swap`. Liên kết chỉ tham chiếu lượt đã có. Công cụ không tự ghi kết luận hoặc tăng số lượt.

## Cờ `moving_only` ở seq03 cam05

[P3 xác nhận cờ đúng](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/commit/e94d6a1a1627996f46165e7c29b1efdce095847d) dựa trên ba lượt đã ghi. F00 và F09 là hai đầu đoạn có cờ. F10 dùng để đối chiếu sau đoạn này. Không phát sinh lượt xem mới.

Tại mỗi frame, lấy trung vị độ lệch của xe chạy trừ trung vị độ lệch của xe đỗ. Chỉ cam05 vượt 6 px liên tiếp trong F00–09.

| Camera | Trung vị chênh lệch F00–09 | Số frame vượt 6 px | Trung vị chênh lệch F10–19 | Số frame vượt 6 px |
| --- | ---: | ---: | ---: | ---: |
| cam01 | −0,51 px | 0/10 | −0,96 px | 0/10 |
| cam03 | 0,42 px | 0/10 | −0,35 px | 0/10 |
| cam05 | 9,67 px | 10/10 | 2,42 px | 0/10 |

Timestamp của nhãn và detection trùng nhau ở 20/20 frame. Đây là thời gian ghi trong hai tệp, chưa chứng minh hai cảm biến thu đồng thời. Không suy ra độ trễ tuyệt đối từ số pixel.

Tại F00, F09 và F10, track 7 lệch lần lượt 18,36 / 9,42 / 6,25 px so với detection gần nhất. Track 3 lệch 1,56 / 0,19 / 1,15 px. Ngưỡng 6 px áp dụng cho chênh lệch giữa hai nhóm xe theo frame. Riêng độ lệch 6,25 px của track 7 ở F10 chưa đủ để kéo dài đoạn có cờ. P4 chọn SNS trong QC6 và đề nghị kiểm tra đồng bộ toàn chuỗi. Khoảng vượt ngưỡng đo được là F00–09.

## Kiểm tra từ gốc repo

```powershell
python scripts/check_reviews.py
python -m labkit --checkpoint flags
```

Hai lệnh đều trả mã 1 vì track 2 của seq03 vượt một lượt. Lệnh đầu còn đối chiếu từng cờ với bằng chứng và ghi nhận precision 9/9. Kết quả phân loại và việc tuân thủ quỹ lượt xem là hai tiêu chí riêng.

### Trước khi mở ảnh hoặc chạy holdout

P3 có thể kiểm tra một ảnh dự kiến theo thứ tự sequence, camera, frame và track. Ví dụ sau dùng F10 đã ghi trong nhật ký.

```powershell
python scripts/check_reviews.py --plan-view sequence_03 cam01 10 2
python scripts/check_reviews.py --before-holdout
```

- Lệnh đầu nhận ra ảnh đã mở và báo chi phí thêm là 0 lượt. Với ảnh mới, công cụ tính trước cả ba hạn mức. Nếu nhật ký đã có vi phạm, mã thoát vẫn là 1 ngay cả khi xem lại ảnh cũ.
- Lệnh sau kiểm tra mốc T3, tag cục bộ, các tệp đã khóa và sự hiện diện của `flags_holdout.csv` trong thư mục hoặc lịch sử Git mà máy hiện có. Tại bản đối soát này, T3 chưa đạt, chưa có tag và đã có kết quả trước khóa.
- Cả hai lệnh chỉ đọc. Chúng không mở CVAT, chạy bộ phát hiện, sửa nhật ký hay chặn thao tác trực tiếp ở công cụ khác. Cần đối chiếu lịch sử trên máy các thành viên và tag trên GitHub trước khi quyết định chạy.

## Ghi chú trình bày

**Slide 2 · Kết quả bộ kiểm định.** Bốn sequence cho lần lượt 2, 0, 5 và 2 cờ. Ở seq03, hai track nhảy hơn 8,44 m trong 0,1 giây. Khi ghép chéo, sai lệch lớn nhất còn 0,10 m. Hai ID đã đổi xe. P3 cũng xác nhận cờ cam05. Precision trên các cờ thực hành là 9/9. Chưa có cơ sở tính recall.

**Slide 4 · Trạng thái kiểm tra độc lập.** Commit `fe17a2f` trên main đã chứa kết quả seq05 trước khi có tag `lock-d27`. Cấu hình trong commit đó bật 6 luật, còn bản nhánh B bật 8. Chưa có căn cứ công nhận kết quả này là phép thử độc lập của nhánh B. Giữ nguyên kết quả đầu tiên. Không chạy lại hoặc gắn tag hồi tố.

**Demo tùy chọn.** Chạy [công cụ chọn frame](cvat_features.md). So seq01 cam03 F08 với seq03 cam05 F03. Bộ lọc chọn 2 ô khởi đầu từ 22 ô có cờ camera. Đây là số ô đề xuất, chưa đo mức tiết kiệm lượt xem thực tế.
