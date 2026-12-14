# P3riod · Kiểm định Camera–LiDAR · Bản nháp trước T3

## 1. Phạm vi

Nhóm L2 gồm bốn thành viên theo [TEAM.md](../../TEAM.md). Nhánh B đang được đề xuất. Kết quả dưới đây dùng luật có sẵn và [ngưỡng mẫu](../../templates/thresholds.yaml), chưa gồm hai luật bổ sung của nhánh B. Chưa có tag khóa.

## 2. Kết quả thực hành và cách kiểm lại

Chạy fusion_checks_l2.py trên từng sequence 01–04 với templates/thresholds.yaml. Tổng cộng 8 cờ thử nghiệm.

| Sequence | Số cờ | Tín hiệu và khoảng frame |
|---|---:|---|
| 01 | 2 | cam03 lệch 1,10° ở 8–19, track 3 đổi kích thước 25% ở 10–19 |
| 02 | 0 | Chưa phát hiện bằng luật mẫu. Vẫn cần kiểm mẫu trước khi Release |
| 03 | 4 | cam05 chênh 9,7 px ở 0–9, track 2 đảo yaw ở 6–9, track 4 và 6 cùng đạt 84 m/s ở 11–12 |
| 04 | 2 | track 5 dài 9,50 m ở 0–19, track 90 dưới 10 điểm ở 4–11 |

Giới hạn lô 0,5° cố định. Trong residuals của load_context, chia xe theo ngưỡng 1 m/s rồi lấy trung vị px trên từng nhóm quan sát trong khoảng cờ.

| Camera | Xe đỗ | Xe chạy | Giả thuyết cần kiểm |
|---|---:|---:|---|
| 01 cam03, 8–19 | 18,7 | 20,5 | Cả hai nhóm lệch, kiểm calibration trước và sau frame 8 |
| 03 cam05, 0–9 | 1,9 | 12,5 | Chủ yếu xe chạy lệch, kiểm đồng bộ ở hai phía frame 10 |

Luật moving_only trừ hai trung vị trong từng frame rồi lấy trung vị các hiệu. Vì vậy 9,7 px khác hiệu hai số gộp ở bảng. P4 cần tính lại khi P1 chốt ngưỡng.

## 3. Kế hoạch mở ảnh và hold-out

P3 ghi một lần cho mỗi bộ sequence, frame, camera mới. Giới hạn 3 lượt mỗi track trong sequence và 10 lượt mỗi sequence. Dành 6–8 lượt cho 05. Sau khi chạy luật chính thức, kiểm ít nhất ba cờ mỗi luật hoặc tất cả nếu ít hơn. Không tiêu hết quỹ chỉ để đạt số lượt dự kiến.

| Người | Sequence và camera | Frame | Track và phép kiểm |
|---|---|---|---|
| P3 | 03 cam05 | 0, 9, 10 | So xe chạy 7 với xe đỗ 3, kiểm xem độ lệch giảm ở frame 10 |
| P3 | 03 cam01 | 5, 6 | Track 2 có đảo hướng trong khi vị trí liên tục không? |
| P3 | 03 cam03 | 11, 12 | Theo dõi đồng thời 4 và 6 để kiểm khả năng đổi ID |
| P1 | 01 cam03 | 7, 8 | So track 4 với 7 ở ranh giới lệch |
| P1 | 01 cam01 | 9, 10 | Đối chiếu chiều dài track 3 với điểm LiDAR |
| P4 | 04 cam01 | 0 | Track 5 có đúng lớp và kích thước không? |
| P4 | 04 chọn camera theo vùng chiếu | 4 | Track 90 thiếu điểm, kiểm vùng nhìn và che khuất trước khi kết luận ghost |

Chưa chạy 05. P2 chỉ chạy một lần sau khi đẩy lock-d27. P3 đối chiếu flags_holdout.csv với nhật ký trước khi cập nhật slide 4.

## 4. Quyết định

Chưa có qc6.csv và decision.md chính thức của P4. Với cam05 của 03, cần kiểm xe chạy và xe đỗ trước khi quy lỗi cảm biến. Long xác nhận track 4 và 6 đổi ID ở frame 12. Đề xuất Rework nhãn hai track trong frame 11–12 và rà tính liên tục ở các frame kề. Track 2 đảo hướng ở 6–9 rồi trở lại ở 10, đề xuất Rework yaw sau khi P4 đối soát. Không mở rộng các lỗi nhãn này thành lỗi calibration của mọi camera. Đến phút 135, mỗi đơn vị chưa kiểm phải ghi Hold, chua_kiem và điều kiện kiểm lại.

## 5. Điều phối và kiểm chứng

P3 theo dõi phút 15 (TEAM và T1), 40 (ngưỡng), 80 (nhật ký và khóa), 95 (05), 135 (hồ sơ), 180 (trình bày và LMS). Trong 6 phút, P3 mở đầu 20 giây, P1 trình bày slide 1 trong 60 giây, P2 slide 2 trong 70 giây, P4 slide 3 trong 80 giây, P2 slide 4 trong 60 giây, P3 và P4 slide 5 trong 70 giây. Dành 3 phút chất vấn.

## Đối soát nhật ký

Long xác nhận 9 lượt gồm cam05 frame 0, 9, 10; cam01 frame 5, 6, 9, 10; cam03 frame 11, 12. Đã ghi đủ 9 dòng audit_log.csv. Track 2 dùng 4 lượt, vượt giới hạn 3 lượt/track. Sequence 03 dùng 9/10 lượt. Nhóm dùng 9/30 lượt theo nhật ký hiện có, còn 21 lượt tổng nhưng chỉ còn 1 lượt ở 03. Không xóa hoặc đổi track để né giới hạn. Cần ghi nhận ngoại lệ với coach.

## Cập nhật từ nhánh P2

Nhánh p2/day27-fusion bổ sung id_swap nên có 9 dòng cờ và 7 sự kiện nghi vấn. Các bảng 8 cờ phía trên là kết quả chạy luật gốc trước đó. Xem [bản đối chiếu P3–P2](p3_p2_handoff.md) về lượt xem dùng lại, đề xuất xác nhận và quỹ còn lại. Chưa merge nhánh P2, ngưỡng vẫn chờ P1 chốt.

## Cập nhật từ P4 và trạng thái cam05

Cam05 sequence 03 được giữ là nghi vấn lệch đồng bộ. Cơ sở là chênh lệch trung vị xe chạy trừ xe đỗ 9,7 px ở frame 0–9, trung vị gộp xe chạy 12,5 px và xe đỗ 1,9 px. Hai cách tính khác nhau nên không lấy 12,5 trừ 1,9 để tái tạo 9,7. Track 7 có residual 18,36 px tại F0 và 9,42 px tại F9. Sai lệch tính với detection 2D gần nhất, không phải nhãn chuẩn. Chưa xác nhận trực quan hướng và mức lệch của hộp với khối màu. Cần đối chiếu hình chiếu trong cùng frame và timestamp camera–LiDAR, đồng thời loại trừ lỗi detection hoặc hình chiếu trước khi chốt nguyên nhân SNS/PRC. Giữ checked/correct trống.

Quốc Anh cung cấp hai lượt đã xem ở sequence 04, cam01. Đã thêm nguyên văn reason/finding vào nhật ký, không tạo thêm lượt.

| Frame | Track | Luật | Kết quả do P4 cung cấp |
|---|---|---|---|
| 0 | 5 | size_plausible | Đúng, LBL, cuboid dài 9,50 m, khoảng gấp đôi thân xe, lệch chiếu khoảng 9,3 px |
| 4 | 90 | no_support | Đúng, 0 điểm LiDAR và không có xe trên cam01, nguyên nhân còn ghi MDL/LBL |

P4 cần chọn mã nguyên nhân cuối cho track 90 khi làm qc6.csv. Mô tả MDL/LBL hiện giữ đúng nguồn, chưa chứng minh box do mô hình hay người gán nhãn tạo ra. P2 có thể đối soát hai dòng này để cập nhật checked/correct cho hai cờ 04.

Nhật ký hiện có **11/30 lượt**, sequence 03 dùng **9/10**, sequence 04 dùng **2/10**, còn **19 lượt toàn nhóm**. Track 2 vẫn dùng 4 lượt, vượt giới hạn một lượt. Các con số 9/30 ở phần ghi nhận trước chỉ phản ánh thời điểm trước khi nhận kết quả P4.
