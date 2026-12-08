# Báo cáo cá nhân Day 22 OMS

- Họ tên: Vũ Thị Thu Huyền
- MSSV: 2A202603115
- Lớp: L2A
- Ca: sáng, gói `class-a`
- Vai trò: TV2 – annotator/reviewer OMS và Pose.
- Repository: https://github.com/TranDHoa/K5-L23-Day22-OMS

## Phần việc phụ trách

Tôi phụ trách TV2 trên CVAT local theo phân công của nhóm:

| Task | Phạm vi ảnh | Số lượt ảnh |
|---|---|---:|
| TV2-OMS-Main | w06–w10, w16–w20 | 10 |
| TV2-Pose-Main | w05, w08, w09, w20 | 4 |
| TV2-OMS-Overlap | w11, w13, w15 | 3 |
| TV2-Pose-Overlap | w13 | 1 |
| Tổng | | 18 |

OMS gồm box `person`, `child_seat`, `item` và thuộc tính tương ứng. Pose gồm skeleton 17 điểm, seat và trạng thái từng điểm.

## Đóng góp và kiểm chéo

Tôi thực hiện các lượt gán chính OMS trên w06–w10, w16–w20 và Pose trên w05, w08, w09, w20. Tôi gán độc lập lần hai OMS trên w11, w13, w15 và Pose trên w13, không xem nhãn chính trước khi hoàn tất lượt độc lập.

Theo phiếu QC hiện tại, tên tôi được ghi là reviewer cho mục 2–5. Trong review log, tôi được ghi là người kiểm tra 7 cảnh báo `R_PENDING` trên các ảnh d22_wa04, d22_wa08, d22_wa13, d22_wa15, d22_wa17, d22_wa18 và d22_wa20.

Kết quả Auto QC dưới đây là số liệu toàn nhóm, không phải điểm chính xác riêng của các ảnh TV2:

| Chỉ số toàn nhóm | Before | After |
|---|---:|---:|
| Ảnh OMS / Pose | 20 / 8 | 20 / 8 |
| Box / skeleton | 39 / 9 | 39 / 9 |
| ERROR / REVIEW | 0 / 7 | 0 / 7 |
| R_CHILD_REVIEW_FLAG | 7 | 0 |
| R_PENDING | 0 | 7 |

Theo review log, TV1 ghi nhận sửa 7 cờ `R_CHILD_REVIEW_FLAG`; phần tôi được ghi nhận là kiểm tra 7 `R_PENDING` và giữ cờ theo guideline. Không suy ra độ chính xác toàn bộ là 100% từ kết quả checker.

## Bằng chứng

- XML nhóm: `exports/before/` và `exports/after/`.
- Phiếu QC: [qc_form.csv](../../qc/qc_form.csv).
- Review log: [review_log.csv](../../qc/review_log.csv).
- Phân công: [TEAM.md](../../TEAM.md).
- Báo cáo nhóm: [group_report.md](group_report.md).
- Kết quả đối chiếu overlap: Trong quá trình review cùng TV1, chúng tôi không ghi nhận bất đồng nào cần sửa. Phạm vi overlap gồm OMS d22_wa08.jpg, d22_wa11.jpg, d22_wa13.jpg, d22_wa15.jpg, d22_wa17.jpg và Pose d22_wa08.jpg, d22_wa13.jpg, d22_wa20.jpg. Nhóm chưa lưu bảng đối chiếu theo annotation ID nên không kết luận tỷ lệ đồng thuận.