# Báo cáo nhóm P3riod · Trạng thái tích hợp trước khóa

Nhóm L2, nhánh B. Thành viên và ghi nhận T1 theo TEAM.md của P1. Nhánh review codex/p3-day27-review tích hợp main cùng p2/day27-fusion.

## Ngưỡng và bộ kiểm định

Giữ sáu ngưỡng và lý do của P1, thêm tham số ground_offset và id_swap từ P2. Đây là cấu hình tích hợp chờ nhóm rà, chưa khóa bằng tag. Tổng 9 dòng cờ trên 01–04 lần lượt 2, 0, 5, 2. Có 7 sự kiện nghi vấn. Hai implied_speed và id_swap của cặp 4–6 là cùng sự kiện.

## Bằng chứng đã ghi

Nhật ký có 13 lượt, gồm 2 ở 01, 9 ở 03 và 2 ở 04. Tổng còn 17 lượt, riêng 03 còn một lượt. Track 2 đã dùng 4 lượt, vượt giới hạn 3, cần ghi nhận với coach. Không xóa lượt hoặc đổi track để né giới hạn.

Long xác nhận track 2 đảo hướng ở F6–9 rồi đổi lại ở F10 và hai ID 4–6 đổi xe tại F12. P4 xác nhận track 5 của 04 có cuboid dài 9,50 m, và track 90 không có xe trên cam01, 0 điểm LiDAR. Đã cập nhật checked/correct cho yaw_flip, implied_speed track 4, id_swap, size_plausible và no_support.

implied_speed track 6 đã được xác nhận từ quan sát Long về cả hai ID. review_links.csv liên kết track 6 vào đúng lượt cam03 F12, track chính 4. Công cụ kiểm tra xác thực lượt gốc và đúng luật, không tăng quỹ.

## Cam05 còn nghi vấn

Ở 03 F0–9, trung vị chênh lệch xe chạy trừ xe đỗ là 9,7 px. Trung vị gộp hai nhóm lần lượt 12,5 và 1,9 px. Hai cách tổng hợp khác nhau. Track 7 lệch 18,36 px ở F0, 9,42 px ở F9 và 6,25 px ở F10 so với tâm detection 2D gần nhất, không phải nhãn chuẩn.

P3 chưa xác nhận trực quan hộp lệch khỏi khối màu trong cùng ảnh. Giữ moving_only chưa kiểm đúng/sai. Cần đối chiếu hình chiếu cùng frame, timestamp hai cảm biến và chất lượng detection. Không diễn giải frame 10 là sai số bằng 0.

## Quyết định và khác biệt cần giải quyết

decision.md và qc6.csv từ P4 đang quyết định Rework cam05, trong khi bằng chứng trực quan P3 còn ở mức nghi vấn. P4 cần nêu căn cứ đủ để giữ Rework hoặc cập nhật Hold cùng điều kiện kiểm thêm. Không tự đổi quyết định P4.

Track 2 cần sửa yaw F6–9. Cặp 4–6 cần khôi phục ID liên tục từ F12, chạy lại luật và kiểm frame kề. Track 5 của 04 cần sửa chiều dài. Track 90 cần bỏ hộp sai sau khi chốt nguồn lỗi MDL hay LBL. Không sửa nhãn gốc trong đợt kiểm định này.

## Hold-out và phần còn lại

Chưa có sequence 05 hoặc tag lock-d27. P2 chỉ chạy một lần sau khóa. Slide 4 giữ trạng thái chưa kiểm, không công bố recall khi thiếu nhãn chuẩn.

P1 đã gửi xác minh trực quan 01 cam03 F10 track 4 và cam01 F12 track 3. Nhật ký giữ đúng hai lượt này, cả hai cờ 01 đã cập nhật checked=yes, correct=yes theo xác nhận trực tiếp của P1. P2/P4 cần rà liên kết track 6 và giải quyết cam05, đối soát precision theo đúng/đã xem, thống nhất QC và nhật ký trước khóa.

## Trình bày và kiểm chứng

Năm slide tại ket-qua/present.pdf. P1 phụ trách ngưỡng, P2 phụ trách kết quả luật và hold-out, P4 phụ trách calibration so với sync, P3 phối hợp chốt quyết định và điều kiện.

AI hỗ trợ mã, số liệu, tài liệu và đã mở lại cam05 F0/F9 theo yêu cầu Long. Quan sát yaw và ID do Long cung cấp, quan sát 04 do P4 cung cấp. Thành viên cần kiểm lại với nhật ký và kết quả chạy. Quy định AI theo RULES.md.

Xem p3_evidence.md và p3_p2_handoff.md cho lịch sử và chi tiết. Trạng thái hiện tại trong báo cáo này được ưu tiên so với các bản nháp trước.

P1 xác nhận cuboid vẫn ôm điểm LiDAR khi cả xe đỗ và xe chạy lệch trên cam03, ủng hộ calibration SNS. Với track 3, cụm điểm không đổi nhưng hộp dài từ 4,35 lên 5,44 m, xác nhận lỗi nhãn LBL. Hiện 9/9 dòng cờ được ghi yes/yes; moving_only còn chờ xác nhận thêm.

## Xác nhận bổ sung moving_only của P3

Long yêu cầu chốt cờ moving_only cam05 sequence 03 dựa trên ba lượt F00, F09, F10 đã xem. Đã cập nhật checked=yes, correct=yes. F00 và F09 thuộc khoảng cờ 0–9, F10 là đối chiếu sau khoảng cờ. Cơ sở định lượng là chênh lệch trung vị theo frame 9,7 px, xe chạy 12,5 px và xe đỗ 1,9 px theo cách gộp nhóm. Không suy ra sai số bằng 0 ở F10. Xác nhận này do P3 cung cấp, không phải AI tự xác minh trực quan thêm hoặc đo được độ trễ timestamp.

Hiện 9/9 dòng cờ được xác nhận đúng, precision phần đã xem 9/9, không có cờ sai đã quan sát và không có cơ sở tính recall. Chín dòng tương ứng bảy sự kiện. Nhật ký vẫn 13/30 lượt, còn 17, không phát sinh lượt mới. SNS/PRC là nguyên nhân đồng bộ đề xuất, P4 chốt mã cuối và điều kiện kiểm lại.

Checkpoint flags vẫn còn lỗi track 2 dùng 4 lượt, vượt giới hạn 3. Chưa khóa tag hoặc chạy sequence 05. Trạng thái xác nhận này thay thế các ghi chú nghi vấn/chờ xác nhận moving_only trong các phần lịch sử phía trên.
