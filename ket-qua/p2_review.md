# P2 · Đối soát cờ thực hành

**Nhóm xác nhận đúng 9/9 cờ trên seq01–04.** Ba dòng về track 4 và 6 cùng mô tả một sự kiện, nên 9 dòng cờ tương ứng 7 sự kiện.

## Bằng chứng thực tế

[Nhật ký hiện tại](audit_log.csv) có 12 dòng dữ liệu sau khi P3 bỏ F05. [Nhật ký trước điều chỉnh](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/953fd84/ket-qua/audit_log.csv) ghi 13 lượt, gồm 9 ở seq03 và 4 cho track 2. Bảng dưới đếm dòng của tệp hiện tại, với tiêu đề CSV ở dòng 1.

| Sequence | Số dòng | Cờ có kết luận | Bằng chứng |
| --- | ---: | ---: | --- |
| [01](flags_01.csv) | 2 | 2/2 | Dòng 12–13. P1 xác nhận cam03 F10 lệch chung và hộp track 3 ở cam01 F12 dài hơn thân xe. |
| [02](flags_02.csv) | 0 | Không có cờ | Không tính vào mẫu số precision. |
| [03](flags_03.csv) | 8 | 5/5 | Dòng 2–4 cho cam05, dòng 5–7 cho yaw, dòng 8–9 cho cặp ID 4–6. |
| [04](flags_04.csv) | 2 | 2/2 | Dòng 10–11. P4 xác nhận hộp dài bất thường ở track 5 và hộp không có xe ở track 90. |

## Đối chiếu giới hạn theo track

P3 xác nhận nguyên văn “cam05: 0,9,10; cam01: 5,6,9,10; cam03: 11,12”. Danh sách khớp 9 dòng của seq03 trước điều chỉnh. Theo [quy định lượt xem](../RULES.md), F05 và F10 là hai ảnh đối chiếu riêng dù cùng phục vụ kiểm tra một cờ.

| Dòng nhật ký | cam01, track 2 | Vai trò khi kiểm tra yaw |
| --- | --- | --- |
| Đã bỏ (trước đây dòng 5) | F05 | Hướng xe trước khi đổi |
| 5 | F06 | Bắt đầu đảo 180° |
| 6 | F09 | Frame cuối còn đảo hướng |
| 7 | F10 | Hướng trở lại như trước |

Theo [ghi chú của Long](../report/team/audit_adjustments.md), P3 bỏ F05 theo yêu cầu, chưa có xác nhận rằng ảnh này chưa được mở. CSV hiện ghi 3/3 ở track 2, 8/10 ở seq03 và 12/30 toàn nhóm. Theo danh sách mở ảnh đã xác nhận, track 2 vẫn có 4/3 lượt. Cần đối soát F05 với Coach trước khi chốt việc tuân thủ giới hạn.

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

Cả hai lệnh trả mã 0 với CSV sau điều chỉnh. Công cụ đối chiếu được 9/9 cờ đúng. Kiểm tra tự động chỉ đếm các dòng còn trong tệp.

### Trước khi mở ảnh hoặc chạy holdout

P3 có thể kiểm tra một ảnh dự kiến theo thứ tự sequence, camera, frame và track. Ví dụ sau dùng F10 đã ghi trong nhật ký.

```powershell
python scripts/check_reviews.py --plan-view sequence_03 cam01 10 2
python scripts/check_reviews.py --before-holdout
```

- Lệnh đầu nhận ra ảnh đã mở và báo chi phí thêm là 0 lượt. Với ảnh mới, công cụ tính trước cả ba hạn mức. Nếu nhật ký đã có vi phạm, mã thoát vẫn là 1 ngay cả khi xem lại ảnh cũ.
- Lệnh sau kiểm tra mốc T3, tag cục bộ, các tệp đã khóa và sự hiện diện của `flags_holdout.csv` trong thư mục hoặc lịch sử Git mà máy hiện có. Checkpoint `flags` đạt trên CSV đã chỉnh. Lệnh vẫn trả mã 1 vì kết quả seq05 đã có trong lịch sử trước khi nhóm gắn tag. Không chạy lại seq05.
- Cả hai lệnh chỉ đọc. Chúng không mở CVAT, chạy bộ phát hiện, sửa nhật ký hay chặn thao tác trực tiếp ở công cụ khác. Cần đối chiếu lịch sử trên máy các thành viên và tag trên GitHub trước khi quyết định chạy.

## Ghi chú trình bày

**Slide 2 · Kết quả bộ kiểm định.** Bốn sequence cho lần lượt 2, 0, 5 và 2 cờ. Ở seq03, hai track nhảy hơn 8,44 m trong 0,1 giây. Khi ghép chéo, sai lệch lớn nhất còn 0,10 m. Hai ID đã đổi xe. P3 cũng xác nhận cờ cam05. Precision trên các cờ thực hành là 9/9. Không có cờ sai trong mẫu. Seq02 cam03 F01 chỉ đạt 4,48 px trong một frame nên dùng làm ví dụ dưới ngưỡng. Chưa có cơ sở tính recall.

**Slide 4 · Trạng thái kiểm tra độc lập.** Commit `fe17a2f` trên main đã chứa kết quả seq05 trước khi có tag `lock-d27`. Cấu hình trong commit đó bật 6 luật, còn bản nhánh B bật 8. Chưa có căn cứ công nhận kết quả này là phép thử độc lập của nhánh B. Tag `lock-d27` đánh dấu bản tổng hợp ngày 15/12/2026 sau lần chạy này. Nhóm giữ kết quả đầu tiên và không chạy lại.

**Demo tùy chọn.** Chạy [công cụ chọn frame](cvat_features.md). So seq01 cam03 F08 với seq03 cam05 F03. Bộ lọc chọn 2 ô khởi đầu từ 22 ô có cờ camera. Đây là số ô đề xuất, chưa đo mức tiết kiệm lượt xem thực tế.
