from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as p
from reportlab.pdfbase.ttfonts import TTFont
for font in ['arial','arialbd']: p.registerFont(TTFont(font,'C:/Windows/Fonts/'+font+'.ttf'))
c=Canvas('ket-qua/present.pdf',pagesize=(960,540))
c.setTitle('P3riod | Kiểm định Camera và LiDAR · Bản nháp')
def box(x,y,w,h,color):
 c.setFillColor(color);c.rect(x,y,w,h,fill=1,stroke=0)
def label(x,y,t,size=18,color='#122f44',bold=False):
 font='arialbd' if bold else 'arial'
 assert x+p.stringWidth(t,font,size)<935,t
 c.setFont(font,size);c.setFillColor(color);c.drawString(x,y,t)
def slide(n,who,title,rows,note,src):
 box(0,0,960,540,'#f3f7f6')
 box(0,472,960,68,'#102d42')
 label(45,497,'P3riod    /    DAY 27     •     BẢN NHÁP     /     '+who,16,'#7ce4cd',True)
 label(835,497,f'0{n}   /   05',16,'white',True)
 label(45,402,title,32,bold=True)
 for j,(key,val) in enumerate(rows):
  y=306-j*73
  box(45,y,870,64,'white')
  box(45,y,5,64,'#008477')
  label(68,y+24,key,20,'#00756c',True)
  label(315,y+24,val)
 label(45,96,note,18,bold=True)
 label(45,40,src,14,'#446277')
 c.showPage()
slide(1,'P1','Ngưỡng nào tách được dấu hiệu bất thường?',[
('0,5°  •  cố định','Giới hạn của lô tương ứng khoảng 9 px khi fx = 1.000 px.'),
('120°  •  thử nghiệm','Ở seq03, track 2 nhảy 180°. Chín track còn lại đều 0°.'),
('6 px  •  thử nghiệm','Cam05 có chênh lệch 9,7 px trong 10 frame liên tiếp.')],
'Đã tích hợp ngưỡng P1 và tham số nhánh B từ P2, chờ khóa.',
'templates/thresholds.yaml   /   track_health_03.csv, dòng 2–11   /   moving_only, frame 0–9')
slide(2,'P2','Sequence 03 • Bằng chứng từ Long',[
('Yaw   /   track 2','Đảo đầu ở frame 6–9. Đến frame 10 đổi trở lại.'),
('ID   /   track 4 và 6','Long xác nhận hai ID đổi xe tại frame 12.'),
('04   /   P4 xác nhận','Track 5 dài 9,50 m. Track 90 không có xe, 0 điểm.')],
'13 lượt. Đã xác nhận 8/9 cờ; track 2 vượt giới hạn một lượt.',
'report/team/p3_evidence.md   /   Quan sát do Long báo từ Job 17')
slide(3,'P4','Xe đỗ giúp phân biệt hai kiểu lệch',[
('01   /   cam03   /   8–19','Xe đỗ 18,7 px     •     Xe chạy 20,5 px'),
('03   /   cam05   /   0–9','Xe đỗ   1,9 px     •     Xe chạy 12,5 px'),
('Giả thuyết','Cam05 cần xác nhận hộp lệch xe, tách khỏi xe đang chạy.')],
'Track 7 còn sai số 6,25 px ở frame 10 và 4,18 px ở frame 19.',
'load_context → residuals   /   chia nhóm tại 1 m/s   /   báo cáo nhóm, mục 2')
slide(4,'P2','Sequence 05 chưa được chạy',[
('Trước phút 80','P3 đối soát nhật ký. P4 kiểm tra số cờ đúng trên số đã xem.'),
('Phút 80','P2 đẩy nhánh và tag lock-d27 sau khi qua checkpoint flags.'),
('Phút 80–95','P2 chạy một lần, giữ nguyên ngưỡng và ghi flags_holdout.csv.')],
'Dành 6–8 lượt để kiểm tra các cờ mới. Chưa có kết quả hold-out.',
'CHECKPOINTS.md   /   T3 và T4   /   RULES.md')
slide(5,'P3 + P4','Điều kiện để ra quyết định bàn giao',[
('Release','Số đo đạt ngưỡng và lượt xem xác nhận không có lỗi.'),
('Hold','Thiếu bằng chứng. Ghi rõ camera, frame và phép kiểm còn thiếu.'),
('Rework','Xác nhận lỗi, khoanh vùng ảnh hưởng và nêu cách kiểm lại.')],
'P4 ghi Rework cam05. P3 còn nghi vấn, cần thống nhất bằng chứng.',
'README.md   /   CHECKPOINTS.md   /   quyết định cuối chờ qc6.csv và decision.md')
c.save()
