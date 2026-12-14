# Đỗ Tuần Long · 2A202604066 · Bản nháp

## 1. Thông tin

P3 · Trưởng nhật ký kiêm điều phối · itslongforwork@gmail.com · P3riod L2

## 2. Phần việc và đề xuất

Đề xuất giữ yaw_jump_deg ở 120° để thử tiếp. Trong sequence 03, track 2 nhảy 180° còn 9 track khác có mức nhảy lớn nhất 0°. Cần đối chiếu 01, 02 và 04 trước khi chốt.

Ưu tiên cam05 frame 0, track 7 và xe đỗ 3. Trong frame 0–9, trung vị độ lệch xe chạy là 12,5 px, xe đỗ 1,9 px. Xe chạy lệch nhiều hơn xe đỗ gợi ý sai đồng bộ. Sau frame 9 vẫn có thể còn sai số dưới ngưỡng của luật.

Trên Job 17, Track 2 ở cam01 đảo đầu tại frame 6, giữ đến 9 rồi đổi lại tại 10. Track 4 và 6 đổi ID cho nhau tại frame 12. Hai quan sát ủng hộ lỗi nhãn LBL, cần sửa hướng và tính liên tục của ID rồi kiểm lại.

Track 7 dịch về trước xuyên suốt frame, trong khi xe đỗ track 3 giữ nguyên. Mô tả này còn có thể chỉ chuyển động bình thường, cần xác nhận cuboid lệch so với thân xe trong cùng ảnh.

## 3. Bằng chứng

- [Sức khỏe track 03](../../ket-qua/track_health_03.csv), dòng 3 cho yaw của track 2, dòng 5 và 7 cho tốc độ trung vị 0,55 và 0,45 m/s. Hai đỉnh 84 m/s giữa frame 11–12 cần kiểm riêng vì trung vị toàn track che mất bước nhảy.
- [Báo cáo nhóm](group_report.md) mục 3 đối chiếu lượt mở ảnh. [Slide 3 và 5](../../ket-qua/present.pdf) phục vụ đối chiếu và chốt điều kiện.

## 4. Exit ticket · Câu trả lời dự kiến

1. Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lệch đồng bộ thời gian (SNS). Độ trễ làm sai vị trí theo vận tốc. Nếu lỗi phát sinh ở bước ghép timestamp thì phân loại PRC.
2. Khóa ngưỡng để sequence 05 là phép kiểm độc lập. Chỉnh theo kết quả 05 sẽ làm sai đánh giá khả năng áp dụng sang dữ liệu mới.
3. Đỉnh 80 m/s có thể do đổi ID giữa hai xe hoặc đặt nhầm tâm cuboid. Mở camera thấy cả hai xe ở frame ngay sau bước nhảy, đối chiếu với tọa độ và ID frame trước từ bảng nhãn. Nếu hai ID đổi chỗ và cả hai hộp vẫn ôm xe thì nghi đổi ID. Nếu một hộp rời cụm điểm còn xe kia giữ ID thì nghi sai tâm. Nếu còn mơ hồ, giữ Hold.

## Đối soát nhật ký ban đầu

Long xác nhận 9 lượt gồm cam05 frame 0, 9, 10; cam01 frame 5, 6, 9, 10; cam03 frame 11, 12. Đã ghi đủ 9 dòng audit_log.csv. Track 2 dùng 4 lượt, vượt giới hạn 3 lượt/track. Sequence 03 dùng 9/10 lượt. Ở thời điểm chỉ có dữ liệu P3, nhóm dùng 9/30 lượt, còn 21 lượt tổng nhưng chỉ còn 1 lượt ở 03.

## Cập nhật từ P4 và trạng thái cam05

Cam05 sequence 03 được giữ là nghi vấn lệch đồng bộ. Cơ sở là chênh lệch trung vị xe chạy trừ xe đỗ 9,7 px ở frame 0–9, trung vị gộp xe chạy 12,5 px và xe đỗ 1,9 px. Hai cách tính khác nhau nên không lấy 12,5 trừ 1,9 để tái tạo 9,7. Track 7 có residual 18,36 px tại F0 và 9,42 px tại F9. Sai lệch tính với detection 2D gần nhất, không phải nhãn chuẩn. Chưa xác nhận trực quan hướng và mức lệch của hộp với khối màu. Cần đối chiếu hình chiếu trong cùng frame và timestamp camera–LiDAR, đồng thời loại trừ lỗi detection hoặc hình chiếu trước khi chốt nguyên nhân SNS/PRC. Giữ checked/correct trống.

Quốc Anh cung cấp hai lượt đã xem ở sequence 04, cam01. Đã thêm nguyên văn reason/finding vào nhật ký, không tạo thêm lượt.

| Frame | Track | Luật | Kết quả do P4 cung cấp |
|---|---|---|---|
| 0 | 5 | size_plausible | Đúng, LBL, cuboid dài 9,50 m, khoảng gấp đôi thân xe, lệch chiếu khoảng 9,3 px |
| 4 | 90 | no_support | Đúng, 0 điểm LiDAR và không có xe trên cam01, nguyên nhân còn ghi MDL/LBL |

P4 cần chọn mã nguyên nhân cuối cho track 90 khi làm qc6.csv. Mô tả MDL/LBL hiện giữ đúng nguồn, chưa chứng minh box do mô hình hay người gán nhãn tạo ra. P2 có thể đối soát hai dòng này để cập nhật checked/correct cho hai cờ 04.

Sau khi bổ sung hai lượt của P4, nhật ký có **11/30 lượt**, sequence 03 dùng **9/10**, sequence 04 dùng **2/10**, còn **19 lượt toàn nhóm**. Track 2 vẫn dùng 4 lượt, vượt giới hạn một lượt. Các con số 9/30 ở phần ghi nhận trước chỉ phản ánh thời điểm trước khi nhận kết quả P4.

## Xác nhận bổ sung moving_only của P3

Long yêu cầu chốt cờ moving_only cam05 sequence 03 dựa trên ba lượt F00, F09, F10 đã xem. Đã cập nhật checked=yes, correct=yes. F00 và F09 thuộc khoảng cờ 0–9, F10 là đối chiếu sau khoảng cờ. Cơ sở định lượng là chênh lệch trung vị theo frame 9,7 px, xe chạy 12,5 px và xe đỗ 1,9 px theo cách gộp nhóm. Không suy ra sai số bằng 0 ở F10. Xác nhận này do P3 cung cấp, không phải AI tự xác minh trực quan thêm hoặc đo được độ trễ timestamp.

Hiện 9/9 dòng cờ được xác nhận đúng, precision phần đã xem 9/9, không có cờ sai đã quan sát và không có cơ sở tính recall. Chín dòng tương ứng bảy sự kiện. Nhật ký vẫn 13/30 lượt, còn 17, không phát sinh lượt mới. SNS/PRC là nguyên nhân đồng bộ đề xuất, P4 chốt mã cuối và điều kiện kiểm lại.

Checkpoint flags vẫn còn lỗi track 2 dùng 4 lượt, vượt giới hạn 3. P3 chưa chạy sequence 05. Nhóm có kết quả trước tag trên main tại commit `fe17a2f`. Trạng thái xác nhận này thay thế các ghi chú nghi vấn/chờ xác nhận moving_only trong các phần lịch sử phía trên.
