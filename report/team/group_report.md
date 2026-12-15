# P3riod · Kiểm định hợp nhất camera và LiDAR

## 1. Nhóm và phạm vi

Nhóm L2 thực hiện nhánh B. [TEAM.md](../../TEAM.md) ghi danh sách thành viên và đối chiếu ba nguồn dữ liệu tại T1. P1 rà ngưỡng, P2 chạy bộ kiểm tra, P3 ghi nhật ký và điều phối, P4 lập phiếu QC.

**Kết quả trên main ngày 15/12/2026.** Nhóm đã tích hợp nhánh P2 tại [e705889](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/commit/e705889). Cả 5 checkpoint của labkit đạt với 12 dòng trong nhật ký. Nhóm tái tạo được 41 dòng sức khỏe track và 9 cờ của seq01–04. Cả 16 kiểm thử tự động đều đạt.

**Hai giới hạn khi chấm bài.** P3 từng xác nhận mở 4 ảnh cho track 2, vượt 1 lượt dù [CSV đã bỏ F05](audit_adjustments.md). Nhóm gắn `lock-d27` cho bản tổng hợp sau khi đã chạy seq05. Mốc này không đáp ứng yêu cầu khóa ngưỡng trước T4.

[Bài trình bày 5 trang](../../ket-qua/present.pdf) · [Đối chiếu lượt xem](../../ket-qua/p2_review.md) · [Phiếu QC](../../ket-qua/qc6.csv) · [Quyết định bàn giao](../../ket-qua/decision.md)

## 2. Ngưỡng và kết quả thực hành

[Bộ ngưỡng](../../ket-qua/thresholds.yaml) dùng 8 luật, gồm 6 luật gốc và 2 luật bổ sung. Trên 41 track, 25 xe có vận tốc trung vị không quá 0,75 m/s và 16 xe đạt ít nhất 6,77 m/s. Mốc 1 m/s tách hai nhóm. Luật `ground_offset` không phát hiện vi phạm. Luật `id_swap` phát hiện cặp 4 và 6 ở seq03.

| Sequence | Cờ đúng / đã xem | Sự kiện | Dòng CSV sau điều chỉnh | Phát hiện |
| --- | ---: | ---: | ---: | --- |
| 01 | 2/2 | 2 | 2 | Cam03 lệch 1,10° từ F08. Track 3 dài thêm 25% từ F10. |
| 02 | Không có cờ | 0 | 0 | Khi hạ thử hai ngưỡng xuống 0,03 và 4 px vẫn không có cờ. |
| 03 | 5/5 | 3 | 8 | Cam05 F00–09, yaw track 2 F06–09 và đổi ID 4 với 6 tại F11→12. |
| 04 | 2/2 | 2 | 2 | Track 5 dài 9,50 m. Track 90 có 0 điểm LiDAR trong 8 frame. |
| **Tổng** | **9/9** | **7** | **12** | Hai cờ tốc độ và một cờ đổi ID mô tả cùng một sự kiện. |

Ở seq01 cam03, xe đỗ và xe chạy cùng lệch khoảng 19–21 px. Ở seq03 cam05, hai trung vị lần lượt là 1,93 và 12,48 px. P3 xác nhận cờ qua F00, F09 và F10. Độ trễ thực tế giữa hai cảm biến chưa được đo. Xem [bảng đúng/sai](../../ket-qua/check_report.md). Mẫu đã xem chưa có cờ sai và chưa đủ để tính recall.

## 3. Đối chiếu lượt mở ảnh

[Nhật ký](../../ket-qua/audit_log.csv) hiện có 12 dòng dữ liệu. Seq03 có 8 dòng, gồm 3 ở cam05, 3 ở cam01 và 2 ở cam03. P3 giữ F06, F09 và F10 cho track 2 ở cam01. Số 13 lượt trong tài liệu trước điều chỉnh tính cả F05. Chưa có xác nhận F05 bị ghi nhầm. Xem [bàn giao của P3](p3_status.md).

Ở cam03 F12, lượt của track 4 cũng cho thấy track 6. [Liên kết bằng chứng](../../ket-qua/review_links.csv) ghi nhận cùng một ảnh. Sau khi ghép chéo, hai tâm chỉ cách vị trí cũ 0,099 và 0,061 m. [Đối soát của P2](../../ket-qua/p2_review.md) giải thích cách đếm lượt và cờ.

## 4. Giới hạn của kết quả seq05

[Commit fe17a2f](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/commit/fe17a2fdac9dedaa0e8f02e7f108b890f96b55cd) chứa kết quả seq05 trước khi có tag. Cấu hình ở commit này bật 6 luật. Nhóm giữ kết quả gốc để đối chiếu và không chạy lại. Không dùng kết quả đó để đánh giá độc lập bộ 8 luật của nhánh B.

## 5. Quyết định bàn giao

[Phiếu QC](../../ket-qua/qc6.csv) và [quyết định chi tiết](../../ket-qua/decision.md) tách phần cần sửa khỏi phần có thể bàn giao. Seq01 cần hiệu chỉnh cam03 từ F08 và sửa track 3 từ F10. Seq02 có thể bàn giao. Ở seq03, cam05 có cờ từ F00 đến F09. Cần xử lý đoạn này và kiểm tra lại cả 20 frame, sửa yaw của track 2 ở F06–09 và khôi phục ID 4 và 6 từ F12. Seq04 cần sửa kích thước track 5 và xử lý hộp không có xe ở track 90.

**Đối chiếu slide 5.** Đếm mỗi ID một lần trong từng sequence, kể cả khi nhiều luật cùng báo một ID. Cờ camera được xử lý riêng.

| Sequence | Tổng track | ID có cờ theo track | Track không có cờ riêng |
| --- | ---: | --- | ---: |
| [01](../../ket-qua/track_health_01.csv) | 10 | [3](../../ket-qua/flags_01.csv) | 9 |
| [02](../../ket-qua/track_health_02.csv) | 10 | [Không có](../../ket-qua/flags_02.csv) | 10 |
| [03](../../ket-qua/track_health_03.csv) | 10 | [2, 4, 6](../../ket-qua/flags_03.csv) | 7 |
| [04](../../ket-qua/track_health_04.csv) | 11 | [5, 90](../../ket-qua/flags_04.csv) | 9 |
| **Tổng** | **41** | **6 track** | **35** |

Với seq05, [ba cờ trước khóa](../../ket-qua/flags_holdout.csv) gồm 0,75° tại cam01 F12–19 và hai bước nhảy tốc độ 95 và 91 m/s ở F14→15. Nhóm giữ trạng thái Hold cho ba camera đến khi có phương án T4 được chấp nhận. Không cộng các cờ này vào 9/9.

## 6. Công cụ và kiểm chứng

[Công cụ chọn frame](../../ket-qua/cvat_features.md) đề xuất 2 ô trong 22 ô camera × frame có cờ. Khi đọc 8 trung vị ở hai mốc, bản cũ cần chọn 4 ô, bản mới hiển thị sẵn cả 8 giá trị. [Slide 6 bổ sung](../../ket-qua/tinh-nang/slide-06.pdf) trình bày phép đo này. Chưa đo số lượt xem ảnh CVAT tiết kiệm được. Nhóm dùng Codex hỗ trợ mã và tổng hợp số liệu, kiểm tra bằng dữ liệu giả, đối chiếu tọa độ và nhật ký do người xem CVAT cung cấp.

**Phạm vi sử dụng AI cần đối chiếu.** [Ghi chú trước đây của P3](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/blob/c5fcbc4/report/team/group_report.md#L39) có nhắc đến việc AI mở lại cam05 F00 và F09. Nhóm chưa xác minh liệu có ảnh nào được đưa vào AI. P3 cần làm rõ thao tác này theo [quy định](../../RULES.md). Kết luận về cờ `moving_only` dựa trên xác nhận của P3 và số đo, không tính thêm lượt xác minh của AI.
