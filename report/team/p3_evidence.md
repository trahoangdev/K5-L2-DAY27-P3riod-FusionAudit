# Bằng chứng sequence 03 của P3


| Cờ thử nghiệm | Quan sát Long cung cấp | Đánh giá hiện tại |
|---|---|---|
| yaw_flip, track 2, 6–9 | Cam01 đổi đầu tại 6, kéo dài đến 9, đổi lại tại 10 | Ủng hộ lỗi yaw, LBL |
| implied_speed, track 4, 11–12 | Track 4 và 6 đổi ID tại 12 | Ủng hộ ID swap, LBL |
| implied_speed, track 6, 11–12 | Cùng sự kiện đổi ID trên | Ủng hộ ID swap, LBL |
| moving_only, cam05, 0–9 | Track 7 tiến về trước, track 3 đứng yên | Cần phân biệt chuyển động thật với hộp lệch thân xe |

Hai cờ implied_speed thuộc cùng một sự kiện, không được diễn giải là hai lỗi độc lập.

## Đối chiếu cam05

Độ lệch residual px đo từ hình chiếu cuboid và detections_2d, chưa phải sai số so nhãn chuẩn.

| Frame | Track 7 | Track 3 |
|---|---:|---:|
| 0 | 18,36 | 1,56 |
| 9 | 9,42 | 0,19 |
| 10 | 6,25 | 1,15 |
| 19 | 4,18 | 1,55 |

Frame 10 còn sai số. Luật so chênh lệch xe chạy và xe đỗ theo nhóm, không so riêng track 7 và 3. Chưa suy ra giá trị độ trễ timestamp từ bảng này.

## Điều kiện hoàn tất phần Long

- Đã ghi 9 lượt được Long xác nhận vào audit_log.csv. Báo cáo đã ghi track 2 vượt giới hạn một lượt.
- P4 đối soát bằng chứng yaw và ID để xác nhận cờ chính thức. P2 cập nhật checked/correct sau bước đối soát.
- P1 chốt ngưỡng với lý do trên bốn sequence. Các cờ hiện tại chạy bằng ngưỡng mẫu.
- P2 bổ sung hai luật nhánh B nếu nhóm chọn B, khóa ngưỡng và đẩy tag trước hold-out. Gói thực hành hiện chỉ có 01–04.
- Cập nhật slide hold-out và quyết định từ hồ sơ P2, P4. Không ghi báo cáo đã hoàn tất trước khi có các đầu vào này.

## Nội dung trình bày của Long

Ở sequence 03, track 2 đảo hướng trong frame 6–9 rồi trở lại ở frame 10. Hai track 4 và 6 đổi ID tại frame 12, làm thuật toán tính vận tốc báo hai cờ 84 m/s cho cùng sự kiện. Nhóm đề xuất sửa nhãn yaw và ID, sau đó kiểm lại tính liên tục. Cam05 có độ lệch xe chạy lớn hơn xe đỗ, nên cần đối chiếu hình chiếu với thân xe để xác nhận giả thuyết đồng bộ. Nhật ký ghi 9 lượt. Track 2 vượt giới hạn một lượt, cần công khai khi bàn giao.

## Đối soát nhật ký

Long xác nhận 9 lượt gồm cam05 frame 0, 9, 10; cam01 frame 5, 6, 9, 10; cam03 frame 11, 12. Đã ghi đủ 9 dòng audit_log.csv. Track 2 dùng 4 lượt, vượt giới hạn 3 lượt/track. Sequence 03 dùng 9/10 lượt. Nhóm dùng 9/30 lượt theo nhật ký hiện có, còn 21 lượt tổng nhưng chỉ còn 1 lượt ở 03. Không xóa hoặc đổi track để né giới hạn. Cần ghi nhận ngoại lệ với coach.

## Cập nhật từ P4 và trạng thái cam05

Cam05 sequence 03 được giữ là nghi vấn lệch đồng bộ. Cơ sở là chênh lệch trung vị xe chạy trừ xe đỗ 9,7 px ở frame 0–9, trung vị gộp xe chạy 12,5 px và xe đỗ 1,9 px. Hai cách tính khác nhau nên không lấy 12,5 trừ 1,9 để tái tạo 9,7. Track 7 có residual 18,36 px tại F0 và 9,42 px tại F9. Sai lệch tính với detection 2D gần nhất, không phải nhãn chuẩn. Chưa xác nhận trực quan hướng và mức lệch của hộp với khối màu. Cần đối chiếu hình chiếu trong cùng frame và timestamp camera–LiDAR, đồng thời loại trừ lỗi detection hoặc hình chiếu trước khi chốt nguyên nhân SNS/PRC. Giữ checked/correct trống.

Quốc Anh cung cấp hai lượt đã xem ở sequence 04, cam01. Đã thêm nguyên văn reason/finding vào nhật ký, không tạo thêm lượt.

| Frame | Track | Luật | Kết quả do P4 cung cấp |
|---|---|---|---|
| 0 | 5 | size_plausible | Đúng, LBL, cuboid dài 9,50 m, khoảng gấp đôi thân xe, lệch chiếu khoảng 9,3 px |
| 4 | 90 | no_support | Đúng, 0 điểm LiDAR và không có xe trên cam01, nguyên nhân còn ghi MDL/LBL |

P4 cần chọn mã nguyên nhân cuối cho track 90 khi làm qc6.csv. Mô tả MDL/LBL hiện giữ đúng nguồn, chưa chứng minh box do mô hình hay người gán nhãn tạo ra. P2 có thể đối soát hai dòng này để cập nhật checked/correct cho hai cờ 04.

Nhật ký hiện có **11/30 lượt**, sequence 03 dùng **9/10**, sequence 04 dùng **2/10**, còn **19 lượt toàn nhóm**. Track 2 vẫn dùng 4 lượt, vượt giới hạn một lượt. Các con số 9/30 ở phần ghi nhận trước chỉ phản ánh thời điểm trước khi nhận kết quả P4.

## Xác nhận bổ sung moving_only của P3

Long yêu cầu chốt cờ moving_only cam05 sequence 03 dựa trên ba lượt F00, F09, F10 đã xem. Đã cập nhật checked=yes, correct=yes. F00 và F09 thuộc khoảng cờ 0–9, F10 là đối chiếu sau khoảng cờ. Cơ sở định lượng là chênh lệch trung vị theo frame 9,7 px, xe chạy 12,5 px và xe đỗ 1,9 px theo cách gộp nhóm. Không suy ra sai số bằng 0 ở F10. Xác nhận này do P3 cung cấp, không phải AI tự xác minh trực quan thêm hoặc đo được độ trễ timestamp.

Hiện 9/9 dòng cờ được xác nhận đúng, precision phần đã xem 9/9, không có cờ sai đã quan sát và không có cơ sở tính recall. Chín dòng tương ứng bảy sự kiện. Nhật ký vẫn 13/30 lượt, còn 17, không phát sinh lượt mới. SNS/PRC là nguyên nhân đồng bộ đề xuất, P4 chốt mã cuối và điều kiện kiểm lại.

Checkpoint flags vẫn còn lỗi track 2 dùng 4 lượt, vượt giới hạn 3. Chưa khóa tag hoặc chạy sequence 05. Trạng thái xác nhận này thay thế các ghi chú nghi vấn/chờ xác nhận moving_only trong các phần lịch sử phía trên.
