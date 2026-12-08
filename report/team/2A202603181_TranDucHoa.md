# Báo cáo cá nhân Day 22 OMS

- Họ tên: Trần Đức Hòa
- MSSV: 2A202603181
- Lớp: L2A
- Ca: sáng, gói `class-a`
- Vai trò: TV1 – trưởng nhóm, annotator và phụ trách tổng hợp QC.
- Repository: https://github.com/TranDHoa/K5-L23-Day22-OMS

## Phần việc phụ trách

Nhóm có 2 thành viên, mỗi người sử dụng CVAT local trên máy tính riêng. Tôi phụ trách phần dữ liệu TV1 theo bảng phân công:

| Task | Phạm vi ảnh | Số lượt ảnh |
|---|---|---:|
| TV1-OMS-Main | w01–w05, w11–w15 | 10 |
| TV1-Pose-Main | w01, w03, w04, w13 | 4 |
| TV1-OMS-Overlap | w08, w17 | 2 |
| TV1-Pose-Overlap | w08, w20 | 2 |
| Tổng | | 18 |

OMS gồm bounding box cho `person`, `child_seat`, `item` và các thuộc tính tương ứng. Pose gồm skeleton 17 điểm, seat và trạng thái từng điểm. Tôi phụ trách gộp XML của hai máy, chuẩn hóa dữ liệu, chạy Auto QC và so sánh Before/After.

## Đóng góp và kiểm chéo

Tôi sử dụng script `scripts/team2_oms.py` để chia dữ liệu theo thành viên và gộp kết quả. Sau khi gộp After, kết quả có 20 ảnh OMS và 8 ảnh Pose, gồm 39 bounding box và 9 skeleton của cả nhóm. Tôi thực hiện normalize, check và compare trên máy trưởng nhóm.

Theo phân công, phần kiểm chéo TV2 gồm OMS w06–w10, w16–w20 và Pose w05, w08, w09, w20; bản gán độc lập của tôi tập trung vào OMS w08, w17 và Pose w08, w20. [Bổ sung kết quả đối chiếu thực tế và quyết định reviewer; chưa có số liệu overlap trong hồ sơ được cung cấp.]

**Ca đã xử lý:** cảnh báo `R_CHILD_REVIEW_FLAG` ở các đối tượng trẻ em. Tôi kiểm tra trực quan cả 7 trường hợp, xác nhận nhãn trẻ em đúng và giữ phân loại tuổi. Sau khi bật `can_review=true` theo guideline, checker không còn cảnh báo này; 7 cảnh báo chuyển thành `R_PENDING`. Các trường hợp đã được review, giữ cờ theo guideline, không sửa nhãn đúng để làm mất cảnh báo.

| Chỉ số QC toàn nhóm | Before | After |
|---|---:|---:|
| ERROR | 0 | 0 |
| REVIEW | 7 | 7 |
| R_CHILD_REVIEW_FLAG | 7 | 0 |
| R_PENDING | 0 | 7 |

Tỷ lệ xử lý cảnh báo thiếu cờ review trẻ em đạt 100% (7/7); không đồng nghĩa với độ chính xác 100% của toàn bộ dữ liệu.

## Bằng chứng

- Kết quả merge After: `exports/after/oms.xml` (20 ảnh), `exports/after/pose.xml` (8 ảnh).
- Kết quả checker: `reports/after/summary.json`: 20 ảnh, 39 box, 9 skeleton, 0 ERROR, 7 REVIEW.
- Bảy UID sau review: `7fceb871ac636a18`, `2e0451039b057f52`, `a227a59d85cedf62`, `74ee075b719f8332`, `1de5b86e08166adf`, `a9386ad6dd959ee4`, `693a2f20979fcd5f`.
- Tên ảnh và annotation ID cụ thể: [bổ sung theo `reports/after/issues.csv` và manifest].
- Nhật ký review: [qc/review_log.csv](../../qc/review_log.csv).
- Phiếu QC: [qc/qc_form.csv](../../qc/qc_form.csv).
- Báo cáo nhóm: [group_report.md](group_report.md).
- Phân công nhóm: [TEAM.md](../../TEAM.md).

Phần việc tiếp theo: hoàn tất bằng chứng kiểm chéo và hồ sơ QC; kiểm bài nộp và xác nhận ngoại lệ nhóm 2 người với Coach trước khi tạo tag submission.
