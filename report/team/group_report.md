# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Nhóm thực hiện bài lab Occupant Monitoring System (OMS) ngày 08/12/2026, lớp L2A, ca sáng, sử dụng gói `class-a` (`class-a-student`). Hai thành viên làm việc trên hai máy tính với hai CVAT local riêng, sử dụng cùng guideline và bộ ảnh, sau đó trao đổi XML và gộp tại máy trưởng nhóm.

Dữ liệu là ảnh render nội thất hàng ghế sau Renault Zoe từ SVIRO. Nguồn: [SVIRO](https://sviro.kl.dfki.de/). Giấy phép: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Nhóm sử dụng dữ liệu cho mục đích học tập, ghi nhận nguồn và tuân thủ [quy định sử dụng dữ liệu](../../docs/DATA_USAGE.md); không đưa gói ảnh bài làm lên GitHub public.

Seat map áp dụng: `config/seat_maps/zoe_rear.json`.

| Mã ghế | Vị trí | Quy tắc |
|---|---|---|
| S1 | Ghế lái | Không quan sát được, không gán |
| S2 | Ghế phụ trước | Không quan sát được, không gán |
| S3 | Trái ảnh, hàng sau | Hợp lệ |
| S4 | Giữa ảnh, hàng sau | Hợp lệ khi hông nằm ở giữa |
| S5 | Phải ảnh, hàng sau | Hợp lệ |

Seat xác định theo vị trí hông trên ghế, không theo vị trí đầu. OMS sử dụng ba lớp `person`, `child_seat`, `item`; Pose sử dụng skeleton 17 điểm, quy ước trái/phải theo phía ảnh. Quy tắc chi tiết: [GUIDELINE.md](../../docs/GUIDELINE.md).

| Phạm vi | Số ảnh |
|---|---:|
| OMS chính | 20 |
| Pose chính (tập con OMS) | 8 |
| OMS overlap theo phân công | 5 |
| Pose overlap theo phân công | 3 |

Manifest: [qc/pack_manifest.jsonl](../../qc/pack_manifest.jsonl).

## Before/after và ca khó

### Kết quả Auto QC

| Chỉ số | Before | After |
|---|---:|---:|
| Ảnh OMS | 20 | 20 |
| Ảnh Pose | 8 | 8 |
| Bounding box | 39 | 39 |
| Skeleton | 9 | 9 |
| ERROR | 0 | 0 |
| REVIEW | 7 | 7 |
| R_CHILD_REVIEW_FLAG | 7 | 0 |
| R_PENDING | 0 | 7 |

Kết quả trước review có 7 cảnh báo thiếu cờ review ở nhãn trẻ em. Sau khi kiểm tra trực quan cả 7 trường hợp, nhóm xác nhận cách phân loại trẻ em là đúng và bật `can_review=true` theo guideline. Checker After không còn `R_CHILD_REVIEW_FLAG`, nhưng ghi nhận 7 `R_PENDING` tương ứng với các trường hợp cần review. Các trường hợp này đã được kiểm tra thủ công và xác nhận hợp lệ theo kết quả người thực hiện báo cáo. Giữ cờ review để tuân thủ guideline, không tắt cờ chỉ nhằm giảm số cảnh báo.

Tỷ lệ xử lý cảnh báo `R_CHILD_REVIEW_FLAG`: (7 - 0)/7 = 100%. Tổng số REVIEW không giảm; số lượng box và skeleton không đổi. Checker không phát hiện ERROR, nhưng không thể suy ra độ chính xác annotation là 100% khi chưa có kết quả đối chiếu gold.

### Ca khó đã xử lý

Bảy trường hợp có `R_PENDING` sau review được định danh bằng `image_uid` trong `reports/after/issues.csv`:

| STT | image_uid | Kết quả xử lý |
|---:|---|---|
| 1 | `7fceb871ac636a18` | Xác nhận trẻ em; giữ cờ review |
| 2 | `2e0451039b057f52` | Xác nhận trẻ em; giữ cờ review |
| 3 | `a227a59d85cedf62` | Xác nhận trẻ em; giữ cờ review |
| 4 | `74ee075b719f8332` | Xác nhận trẻ em; giữ cờ review |
| 5 | `1de5b86e08166adf` | Xác nhận trẻ em; giữ cờ review |
| 6 | `a9386ad6dd959ee4` | Xác nhận trẻ em; giữ cờ review |
| 7 | `693a2f20979fcd5f` | Xác nhận trẻ em; giữ cờ review |

Tên ảnh và `annotation_uids` cụ thể: bổ sung từ `reports/after/issues.csv` và `work/images.jsonl`; ghi chi tiết trong review log. Không suy đoán tên ảnh từ UID.

### Đối chiếu overlap

| Loại | Ảnh | Gán chính | Gán độc lập |
|---|---|---|---|
| OMS | `d22_wa08.jpg`, `d22_wa17.jpg` | TV2 | TV1 |
| OMS | `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg` | TV1 | TV2 |
| Pose | `d22_wa08.jpg`, `d22_wa20.jpg` | TV2 | TV1 |
| Pose | `d22_wa13.jpg` | TV1 | TV2 |

Các ảnh trên là phạm vi gán độc lập theo phân công. [Bổ sung kết quả so sánh thực tế: ảnh, annotation ID, bất đồng về class/seat/belt/box hoặc keypoint, quyết định và người review.] Chưa có số liệu đối chiếu overlap để kết luận mức đồng thuận.

Với pose, chỉ gán khi có ít nhất 6 điểm visible và ít nhất một mốc đầu (ID 1–5) visible hoặc occluded. Trường hợp có mốc đầu nhưng không đủ số điểm visible cần review scope; không xóa box OMS. [Bổ sung ca UNCERTAIN_SCOPE và bằng chứng, hoặc ghi không phát hiện nếu đã kiểm tra toàn bộ.]

## QC và quyết định bàn giao

- Phiếu QC: [qc_form.csv](../../qc/qc_form.csv).
- Nhật ký review: [review_log.csv](../../qc/review_log.csv).
- XML Before: [OMS](../../exports/before/oms.xml), [Pose](../../exports/before/pose.xml).
- XML After: [OMS](../../exports/after/oms.xml), [Pose](../../exports/after/pose.xml).
- Kết quả tái lập cục bộ: `reports/before/summary.json`, `reports/after/summary.json`, `reports/compare/compare.json`, `reports/after/issues.csv`.

**Quyết định đề xuất tại thời điểm lập báo cáo: HOLD (chờ hoàn thiện bằng chứng bàn giao).**

Căn cứ: đủ 20 ảnh OMS và 8 ảnh Pose; không còn ERROR hoặc R_CHILD_REVIEW_FLAG; 7 cảnh báo R_PENDING đã được review thủ công. Tuy nhiên, cần xác nhận đủ phiếu QC, review log, kết quả overlap và trường hợp pose scope, đồng thời xác nhận với Coach về ngoại lệ nhóm 2 người. Chưa có số liệu gold để khẳng định đạt các ngưỡng Release theo rubric. HOLD ở đây là trạng thái hồ sơ chờ hoàn tất, không phải kết luận nhãn sai.

## Phân công và lệnh chạy lại

Danh sách nhóm: [TEAM.md](../../TEAM.md).

| Công việc | TV1 – Trần Đức Hòa | TV2 |
|---|---|---|
| OMS chính | w01–w05, w11–w15 | w06–w10, w16–w20 |
| Pose chính | w01, w03, w04, w13 | w05, w08, w09, w20 |
| OMS overlap | w08, w17 | w11, w13, w15 |
| Pose overlap | w08, w20 | w13 |
| QC | Tổng hợp, chạy checker, review 7 cảnh báo | Phối hợp kiểm chéo và ghi hồ sơ |
| Bàn giao | Merge XML, báo cáo nhóm, kiểm nộp | Bàn giao XML và báo cáo cá nhân |

Mỗi thành viên sử dụng cấu hình OMS/Pose chung, gán độc lập trên CVAT local. Các file overlap lưu riêng làm bằng chứng, không gộp vào 4 XML chính thức để tránh nhân đôi nhãn.

Các lệnh chạy từ gốc repository trong PowerShell đã kích hoạt `.venv`:

```powershell
# Tách dữ liệu cho từng máy (thực hiện khi chuẩn bị task)
python scripts/team2_oms.py prepare --member tv1
# Máy TV2 dùng: python scripts/team2_oms.py prepare --member tv2

# Sau khi đã lưu đủ XML của hai người trong work/members
python scripts/team2_oms.py merge --stage before
python scripts/team2_oms.py merge --stage after

# Normalize và QC
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

# Kiểm tra trước khi nộp
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
python -m pytest -q
```

Lệnh verify-submission và pytest ở phần cuối là các bước kiểm tra cần chạy, chưa có kết quả được xác nhận trong báo cáo này. Checker chính thức yêu cầu nhóm 4–5 thành viên; nhóm giữ nguyên checker và khai đúng 2 thành viên, chờ Coach hướng dẫn ngoại lệ.
