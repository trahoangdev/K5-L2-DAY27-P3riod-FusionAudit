# P3 · Đối chiếu phần P2 và bàn giao quan sát

Đọc nhánh p2/day27-fusion tại commit 538b40d6bd30cc9c024cbc1194baf586f9d29a64. Tệp nguồn là ket-qua/p2_review.md và flags_03.csv trên nhánh đó. Chưa merge nhánh, chưa push thay đổi P3.

## Kết quả cập nhật

P2 có 9 dòng cờ trên bốn sequence, lần lượt 2, 0, 5, 2. Bảy sự kiện nghi vấn gồm calibration, size drift, moving-only, yaw flip, ID swap, size plausible và no support. Hai cờ implied_speed cùng cờ id_swap mô tả một sự kiện track 4–6. Ground_offset đang bật nhưng không phát cờ.

Báo cáo trước của P3 ghi 8 cờ theo luật gốc. Con số đó chỉ mô tả lần chạy trước, được thay thế bằng 9 dòng cờ khi đối chiếu nhánh P2.

## Dùng lại các lượt đã xem

| Kế hoạch P2 | Nhật ký P3 | Hành động |
|---|---|---|
| 03 cam01 F05, F06, track 2 | Đã xem và ghi | Dùng lại, không mở thêm |
| 03 cam01 F11, F12, track 4–6 | P3 đã xem cam03 F11, F12 | Dùng bằng chứng trên cam03 nếu nhìn rõ hai ID, không cần đổi camera chỉ để giống kế hoạch |
| 03 cam05 F03, track 7 | Đã xem F00, F09, F10 | Tận dụng ảnh đã xem để xác nhận hộp lệch thân xe. Chỉ cân nhắc F03 nếu vẫn chưa đủ |

## Kết luận gửi P2 và P4 để đối soát

- Track 2 đảo hướng trên cam01 từ F06 đến F09, đổi lại ở F10 theo Long. Đề xuất checked=yes, correct=yes cho yaw_flip sau P4 rà hướng xe thật.
- Long xác nhận track 4 và 6 đổi ID tại F12 khi đối chiếu cam03 F11–12. Đề xuất xác nhận cả hai implied_speed và id_swap sau P4 rà. Đây là ba dòng đúng cho một sự kiện, không phải ba sự kiện.
- moving_only chưa đủ kết luận. Long thấy xe tiến về trước và xe đỗ đứng yên, còn thiếu khẳng định hộp lệch so với thân xe trong cùng ảnh. Để checked/correct trống.
- Không có bằng chứng cờ sai hiện tại. Không dùng sequence 02 có 0 cờ làm cờ sai.

Các đề xuất này chưa ghi vào flags của P2.

## Vấn đề đối chiếu tự động

Nhật ký hiện gắn cả hai lượt cam03 F11 và F12 với track chính 4, finding có nói cả track 6. check_reviews.py của P2 chỉ so track_id bằng nhau, không đọc finding nên không nhận được bằng chứng cho dòng implied_speed của track 6. P2 cần rà finding và bổ sung hỗ trợ track phụ trong công cụ hoặc ghi nhận giới hạn này. Không thêm một lượt giả, không đổi track chính chỉ để qua kiểm tra.

## Quỹ và kế hoạch còn lại

Đã ghi 11 lượt gồm 9 ở 03 và 2 ở 04. Còn 19 lượt toàn nhóm, 03 còn 1 lượt. Track 2 vượt một lượt, giữ nguyên và ghi nhận với coach.

P1 còn bốn lượt 01 trong kế hoạch. Nếu thêm đối chứng 02 một lượt thì tổng sẽ là 16/30. Hai lượt 04 của P2 đề xuất đã hoàn tất theo P4. Các lượt chưa thực hiện không được thêm vào nhật ký.

## Thứ tự tiếp theo của Long

1. Giữ cam05 ở trạng thái nghi vấn, nêu cơ sở và điều kiện xác nhận thêm. Không yêu cầu Long mở thêm ảnh lúc này.
2. Bàn giao bảng quan sát trên cho P4 và P2. P4 chốt kết luận, P2 cập nhật cờ.
3. Điều phối P1 kiểm bốn lượt của 01 và thu quyết định QC của P4 cho hai lượt 04 đã hoàn tất. Mỗi lượt gửi đủ camera, frame, track, reason, finding cho P3.
4. Thu kết quả rồi ghi nhật ký thực tế. Chạy công cụ kiểm review và labkit sau khi tích hợp đúng nhánh P2.
5. Chờ P1 chốt thresholds, P2 khóa tag rồi chạy 05 một lần. P3 cập nhật báo cáo, slide từ kết quả chính thức.

Đây là bản bàn giao để review trong repo, chưa gửi tin nhắn cho thành viên.

## Cập nhật từ P4 và trạng thái cam05

Cam05 sequence 03 được giữ là nghi vấn lệch đồng bộ. Cơ sở là chênh lệch trung vị xe chạy trừ xe đỗ 9,7 px ở frame 0–9, trung vị gộp xe chạy 12,5 px và xe đỗ 1,9 px. Hai cách tính khác nhau nên không lấy 12,5 trừ 1,9 để tái tạo 9,7. Track 7 có residual 18,36 px tại F0 và 9,42 px tại F9. Sai lệch tính với detection 2D gần nhất, không phải nhãn chuẩn. Chưa xác nhận trực quan hướng và mức lệch của hộp với khối màu. Cần đối chiếu hình chiếu trong cùng frame và timestamp camera–LiDAR, đồng thời loại trừ lỗi detection hoặc hình chiếu trước khi chốt nguyên nhân SNS/PRC. Giữ checked/correct trống.

Quốc Anh cung cấp hai lượt đã xem ở sequence 04, cam01. Đã thêm nguyên văn reason/finding vào nhật ký, không tạo thêm lượt.

| Frame | Track | Luật | Kết quả do P4 cung cấp |
|---|---|---|---|
| 0 | 5 | size_plausible | Đúng, LBL, cuboid dài 9,50 m, khoảng gấp đôi thân xe, lệch chiếu khoảng 9,3 px |
| 4 | 90 | no_support | Đúng, 0 điểm LiDAR và không có xe trên cam01, nguyên nhân còn ghi MDL/LBL |

P4 cần chọn mã nguyên nhân cuối cho track 90 khi làm qc6.csv. Mô tả MDL/LBL hiện giữ đúng nguồn, chưa chứng minh box do mô hình hay người gán nhãn tạo ra. P2 có thể đối soát hai dòng này để cập nhật checked/correct cho hai cờ 04.

Nhật ký hiện có **11/30 lượt**, sequence 03 dùng **9/10**, sequence 04 dùng **2/10**, còn **19 lượt toàn nhóm**. Track 2 vẫn dùng 4 lượt, vượt giới hạn một lượt. Các con số 9/30 ở phần ghi nhận trước chỉ phản ánh thời điểm trước khi nhận kết quả P4.

## Cập nhật sau tích hợp

Nhánh review đã tích hợp main và P2. Đã cập nhật 5 dòng cờ thành yes/yes từ quan sát Long và P4. Còn calib_step, size_drift, moving_only và implied_speed track 6 chờ đối soát. Ngưỡng P1 được giữ, bổ sung tham số hai luật P2. Bộ test pass, checkpoint flags còn báo track 2 vượt một lượt. Báo cáo nhóm được viết lại theo trạng thái hiện tại. Chưa khóa tag và chưa chạy 05.

## Trạng thái mới nhất

13 lượt, còn 17. 9/9 cờ yes/yes. Liên kết bằng chứng track 6 tại review_links.csv đã được công cụ kiểm tra hỗ trợ, không tạo lượt mới. Chỉ còn moving_only chưa xác nhận. Các đề xuất chờ track 6 ở phần lịch sử phía trên đã được xử lý. Kết quả bộ test và kiểm tra được ghi trong report/team/p3_status.md.

## Xác nhận bổ sung moving_only của P3

Long yêu cầu chốt cờ moving_only cam05 sequence 03 dựa trên ba lượt F00, F09, F10 đã xem. Đã cập nhật checked=yes, correct=yes. F00 và F09 thuộc khoảng cờ 0–9, F10 là đối chiếu sau khoảng cờ. Cơ sở định lượng là chênh lệch trung vị theo frame 9,7 px, xe chạy 12,5 px và xe đỗ 1,9 px theo cách gộp nhóm. Không suy ra sai số bằng 0 ở F10. Xác nhận này do P3 cung cấp, không phải AI tự xác minh trực quan thêm hoặc đo được độ trễ timestamp.

Hiện 9/9 dòng cờ được xác nhận đúng, precision phần đã xem 9/9, không có cờ sai đã quan sát và không có cơ sở tính recall. Chín dòng tương ứng bảy sự kiện. Nhật ký vẫn 13/30 lượt, còn 17, không phát sinh lượt mới. SNS/PRC là nguyên nhân đồng bộ đề xuất, P4 chốt mã cuối và điều kiện kiểm lại.

Checkpoint flags vẫn còn lỗi track 2 dùng 4 lượt, vượt giới hạn 3. Chưa khóa tag hoặc chạy sequence 05. Trạng thái xác nhận này thay thế các ghi chú nghi vấn/chờ xác nhận moving_only trong các phần lịch sử phía trên.
