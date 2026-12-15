# Đỗ Tuấn Long · 2A202604066

## 1. Thông tin

P3 · Trưởng nhật ký kiêm điều phối · itslongforwork@gmail.com · P3riod L2

## 2. Phần việc và đề xuất

Nhóm giữ ngưỡng `yaw_jump_deg` ở 120°. Trong sequence 03, track 2 nhảy 180° còn 9 track khác có mức nhảy lớn nhất 0°. Trên cả bốn sequence, 40/41 track có bước nhảy lớn nhất bằng 0°.

Ưu tiên cam05 frame 0, track 7 và xe đỗ 3. Trong frame 0–9, trung vị độ lệch xe chạy là 12,5 px, xe đỗ 1,9 px. Xe chạy lệch nhiều hơn xe đỗ gợi ý sai đồng bộ. Sau frame 9 vẫn có thể còn sai số dưới ngưỡng của luật.

Trên Job 17 của seq03, P3 xác nhận cờ `yaw_flip` của track 2 ở cam01 là đúng. Hướng cuboid đảo 180° tại F06, giữ đến F09 và trở lại ở F10. Track 4 và 6 đổi ID cho nhau tại frame 12. Hai quan sát ủng hộ lỗi nhãn LBL, cần sửa hướng và tính liên tục của ID rồi kiểm lại.

### Một lần đổi ý khi thấy số liệu mới

[Ban đầu](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/2ef895d/report/team/2A202604066_DoTuanLong.md), P3 để trống kết luận cho `moving_only` trên seq03 cam05. Việc track 7 tiến về trước còn track 3 đứng yên cũng có thể là chuyển động bình thường. Khi đối chiếu ba frame đã xem, P3 so sánh độ lệch giữa hai nhóm xe thay vì chỉ xét hướng chuyển động.

| Frame | Trung vị xe đỗ | Trung vị xe chạy | Chênh lệch chạy trừ đỗ |
| --- | ---: | ---: | ---: |
| F09 | 1,74 px | 9,42 px | 7,67 px |
| F10 | 2,17 px | 6,25 px | 4,09 px |

Chênh lệch tính trước khi làm tròn từng trung vị. [Bảng đối soát](../../ket-qua/p2_review.md) cho thấy cả 10 frame F00–09 đều vượt 6 px, còn F10–19 có 0/10 frame vượt ngưỡng. P3 [chốt cờ đúng](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/commit/e94d6a1) trên đoạn F00–09 và giữ F10 làm mốc đối chứng. Nhóm chưa đo trực tiếp độ trễ.

**Phân biệt hai nguyên nhân.** Ở seq01 cam03 F08–19, cả xe đỗ và xe chạy đều lệch lớn, lần lượt 18,71 và 20,53 px. Đây là dấu hiệu nghiêng về lỗi hiệu chuẩn. Ở seq03 cam05 F00–09, xe đỗ vẫn gần vị trí dự kiến trong khi xe chạy lệch nhiều, nên ưu tiên kiểm tra đồng bộ.

## 3. Bằng chứng

- [Sức khỏe track 03](../../ket-qua/track_health_03.csv), dòng 3 cho yaw của track 2, dòng 5 và 7 cho tốc độ trung vị 0,55 và 0,45 m/s. Hai đỉnh 84 m/s giữa frame 11–12 cần kiểm riêng vì trung vị toàn track che mất bước nhảy.
- [Báo cáo nhóm](group_report.md) mục 3 đối chiếu lượt mở ảnh. [Slide 3 và 5](../../ket-qua/present.pdf) phục vụ đối chiếu và chốt điều kiện.

## 4. Exit ticket

1. Xe đỗ khớp nhưng xe chạy lệch 10 px gợi ý lệch đồng bộ thời gian (SNS). Độ trễ làm sai vị trí theo vận tốc. Nếu lỗi phát sinh ở bước ghép timestamp thì phân loại PRC.
2. Khóa ngưỡng để sequence 05 là phép kiểm độc lập. Chỉnh theo kết quả 05 sẽ làm sai đánh giá khả năng áp dụng sang dữ liệu mới.
3. Đỉnh 80 m/s có thể do đổi ID giữa hai xe hoặc đặt nhầm tâm cuboid. Mở camera thấy cả hai xe ở frame ngay sau bước nhảy, đối chiếu với tọa độ và ID frame trước từ bảng nhãn. Nếu hai ID đổi chỗ và cả hai hộp vẫn ôm xe thì nghi đổi ID. Nếu một hộp rời cụm điểm còn xe kia giữ ID thì nghi sai tâm. Nếu còn mơ hồ, giữ Hold.

## 5. Nhật ký và kết quả đối soát

P3 đã xác nhận mở 9 ảnh của seq03 trên Job 17. [Nhật ký hiện tại](../../ket-qua/audit_log.csv) giữ 8 dòng của seq03 sau điều chỉnh.

| Camera | Frame đã xác nhận ban đầu | Frame còn trong CSV | Mục đích |
| --- | --- | --- | --- |
| cam05 | F00, F09, F10 | F00, F09, F10 | So sánh xe chạy và xe đỗ |
| cam01 | F05, F06, F09, F10 | F06, F09, F10 | Kiểm tra yaw của track 2 |
| cam03 | F11, F12 | F11, F12 | Đối chiếu ID 4 và 6 |

P3 đã bỏ F05 theo [ghi chú điều chỉnh](audit_adjustments.md). Chưa có xác nhận F05 bị ghi nhầm. Theo danh sách ban đầu, track 2 có 4 lượt, vượt giới hạn 3. Cộng 2 lượt của P1 và 2 lượt của P4, nhóm có 13 lượt đã xác nhận ban đầu và 12 dòng hiện tại. Labkit kiểm tra số dòng trong CSV.

### Đối chiếu cam05

P3 xác nhận `moving_only` tại F00 và F09, dùng F10 làm mốc ngay sau đoạn có cờ. Track 7 có độ lệch 18,36 px ở F00 và 9,42 px ở F09. Trong F00–09, trung vị chênh lệch theo từng frame là 9,7 px. Khi gộp theo nhóm xe, hai trung vị là 12,48 px và 1,93 px, chênh 10,55 px. Hai cách tính dùng cách gộp mẫu khác nhau. Nhóm chưa đo trực tiếp độ trễ giữa hai cảm biến.

### Kết quả chung

P1 xác nhận hai cờ của seq01. P4 xác nhận track 5 dài 9,50 m tại F00 và track 90 có 0 điểm LiDAR tại F04 trên cam01 của seq04. Cả 9 cờ thực hành đều có kết luận đúng, tương ứng 7 sự kiện. Mẫu này chưa cho phép tính recall.

Cả 5 checkpoint đạt trên bản main với 12 dòng CSV. Seq05 đã có kết quả tại `fe17a2f` trước khi nhóm tạo tag. Ba cờ này chưa có xác nhận CVAT và không nằm trong mẫu 9/9. Xem [báo cáo nhóm](group_report.md) về giới hạn kiểm tra và phần sử dụng AI cần đối chiếu.
