# Bàn giao nhật ký P3 cho nhóm

Ngày 15/12/2026, bản trên `main` đã tích hợp nhánh P2 qua [commit e705889](https://github.com/trahoangdev/K5-L2-DAY27-P3riod-FusionAudit/commit/e705889). Các mốc `team`, `thresholds`, `flags`, `holdout` và `submit` đều đạt trên bộ tệp hiện tại.

## Số lượt và bằng chứng

| Phạm vi | Số lượt xác nhận ban đầu | Số dòng sau điều chỉnh |
| --- | ---: | ---: |
| Seq01 | 2 | 2 |
| Seq02 | 0 | 0 |
| Seq03 | 9 | 8 |
| Seq04 | 2 | 2 |
| **Nhóm** | **13** | **12** |

P3 bỏ cam01 F05 của track 2 ở seq03. Ba dòng còn lại ghi F06, F09 và F10. [Lịch sử điều chỉnh](audit_adjustments.md) ghi rõ danh sách ban đầu có bốn lượt. Cần đối chiếu với Coach về lượt vượt giới hạn.

- [Bảng cờ](../../ket-qua/check_report.md) ghi 9/9 cờ đúng trên 7 sự kiện. P3 xác nhận cam05 F00, F09 và đối chiếu F10. Nhóm chưa đo độ trễ trực tiếp.
- [Liên kết track 6](../../ket-qua/review_links.csv) dùng lại ảnh cam03 F12 của track 4. Ba dòng cờ về cặp ID 4 và 6 thuộc cùng một sự kiện.
- [Báo cáo nhóm, mục 6](group_report.md) ghi phần cần xác minh về cách dùng AI trên cam05. Chỉ số liệu và xác nhận của người xem được dùng để tính precision.

## Trạng thái bàn giao

Nhóm giữ nguyên [kết quả seq05](../../ket-qua/flags_holdout.csv) từ `fe17a2f`. Tag `lock-d27` đánh dấu bản tổng hợp sau lần chạy đó. Cả ba camera của seq05 ở trạng thái Hold. Chưa có phép kiểm độc lập cho cấu hình 8 luật.

[Bộ 5 slide](../../ket-qua/present.pdf) và [demo bổ sung](../../ket-qua/tinh-nang/slide-06.pdf) dùng riêng khi trình bày. Từng thành viên tự nộp URL fork trên LMS và kiểm tra biên nhận của mình.
