# Review lần cuối báo cáo và BPMN (T61)

- **Người review:** Nguyễn Quang Hòa (26410042). Ngày: 13/12/2026, trên `main` commit `d6ad5b6`.
- **Phạm vi đợt 1:** 8 sơ đồ BPMN trong `bpmn/`, chương 4 (`report/sections/04-phan-tich-quy-trinh.md`) đối chiếu với
  các file phân tích gốc. Báo cáo Word (T54) mới có khung (`report/report.docx` trên nhánh T54, chưa merge), chương 2, 3,
  5, 6 chưa có trên `main`, nên **đợt 2** review bản Word ghép sau khi T54 xong.

## Đợt 1 (13/12/2026)

### 1. BPMN

Chạy `python scripts/check_bpmn.py bpmn` và `python scripts/lint_bpmn_ky_hieu.py bpmn`:

**Bảng 1. Kết quả soát tự động 8 sơ đồ**

| Sơ đồ | Phần tử | Luồng | Lỗi K1–K13 |
|---|---|---|---|
| C1 as-is | 67 | 82 | 0 |
| C3 as-is | 55 | 71 | 0 |
| M1 as-is | 41 | 52 | 0 |
| M3 as-is | 51 | 61 | 0 |
| S1 as-is | 45 | 54 | 0 |
| S3 as-is | 49 | 59 | 0 |
| C1 to-be | 78 | 96 | 0 |
| C3 to-be | 59 | 77 | 0 |

Không có lỗi cấu trúc. Mỗi sơ đồ có ảnh PNG trong `bpmn/png/`.

**Các lỗi ký hiệu của T39 (`bpmn/REVIEW.md`, Bảng 4) vẫn chưa sửa trên `main`:**

**Bảng 2. Lỗi ký hiệu còn mở**

| Mục T39 | Sơ đồ | Còn lại trên `main` | Người sửa |
|---|---|---|---|
| 1 | M3 | ⚠ trong tên phần tử, ví dụ *Thông tin về sự cố ⚠*, *Báo trưởng khoa hỗ trợ ⚠* | Tố |
| 2 | S3 | Hạn giờ trong tên: *Phản hồi trong 2h ⚠*, *Tiếp nhận từ xa & phản hồi ban đầu (2h ⚠)*, *Xác minh & xử lý sự việc tại bộ phận (24h ⚠)* | Phát |
| 3 | S1, S3 | Luồng ra của cổng AND còn nhãn: *Soạn thuốc thực tế*, *Trừ kho & hóa đơn* (S1); *Điều tra RCA*, *Tính bồi hoàn* (S3) | Phát |
| 4 | C1 as-is | Cổng `AND_Tach` vẫn có tên *Thực hiện xét nghiệm và CĐHA song song* | Tố |
| 5 | C1, S1, C3 | Người bệnh là lane, M1, M3, S3 là pool: cần ghi quy ước vào chương Mô hình hóa | Tố chốt |

Theo ước lượng ở T39 mục 4, các mục này có thể làm mất khoảng **1,5 điểm**. Mục 1–4 chỉ là sửa tên trong Camunda
Modeler rồi xuất lại PNG; nên sửa trước khi nộp.

### 2. Chương 4 – Phân tích quy trình

Đối chiếu từng số với file gốc:

**Bảng 3. Đối chiếu số liệu chương 4**

| Mục chương 4 | Số trong chương | File gốc | Kết quả |
|---|---|---|---|
| Bảng 4.2 (C1) | 31 công việc: VA 17, BVA 14, NVA 0 | `analysis/qualitative.md` Bảng 2, 3 | Khớp (đã bổ sung 2 task của #106) |
| Tỉ trọng thời gian | VA 36,0%, BVA 11,1%, NVA 52,9%, tổng 4.919 phút | `analysis/T44-dinh-luong.md` | Khớp |
| Bảng 4.3 (C3) | 17 bước: VA 1, BVA 12, NVA 2, hỗn hợp 2 | `analysis/qualitative.md` Bảng 4, 5 | Khớp (cách gom khác nhưng cùng phân loại) |
| BPMN C3 | 23 task, 26 cổng điều kiện | `bpmn/as-is/C3-thanh-toan-bao-hiem.bpmn` | Khớp |
| Bảng 4.11 (chi phí) | TB 141.429; trung vị 140.026; 85.835–185.643; bác sĩ 99.671 (70,5%); C3 khoảng 11.500; bỏ giả định 138.784 | `analysis/output/t48-*.csv` | Khớp (thu ngân 8.898 + bảo lãnh 2.645 = 11.543) |
| Gộp thanh toán | 333 → khoảng 189 phút, tiết kiệm khoảng 3.900 đồng/lượt | `analysis/T48-chi-phi.md` | Khớp |

**Điểm cần sửa:**

| # | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|
| R1 | Tài liệu tham khảo [11] | Trỏ tới `analysis/T48-chi-phi.md`, `analysis/output/t48-*.csv`, nhưng PR T48 chưa merge nên các file này chưa có trên `main` | Merge PR T48 (nhánh `analysis/26410042-t48-chi-phi`) |

### 3. Việc còn lại cho đợt 2

- Review bản Word sau T54: mục lục, đánh số hình (tên dưới) và bảng (tên trên), tài liệu tham khảo thống nhất giữa các
  chương, mọi số liệu từ event log ghi rõ là **mô phỏng**.
- Chạy lại hai script BPMN sau khi các mục ở Bảng 2 được sửa.

## Đợt 2 (17/12/2026)

- **Phạm vi:** `report/report.docx` dựng từ `main` commit `bc54bf7` (sau PR #130) bằng `python report/build_report.py`,
  đọc lại dạng văn bản; 8 sơ đồ BPMN trên `main`. Không trùng việc của T58 đợt 2 (PR #132: viết tắt, "tỉ lệ"/"tỷ lệ",
  Phụ lục A, chính tả), các mục đó để T58 sửa.

### 1. BPMN

Hai script vẫn sạch: `check_bpmn.py` báo cả 8 file đạt, `lint_bpmn_ky_hieu.py` báo 0 điểm cần xem trên K1–K13. Các lỗi
đọc tay ở `bpmn/REVIEW.md` (T39) **chưa sửa** trong file BPMN trên `main`:

| # (T39) | Sơ đồ | Lỗi | Có trong báo cáo Word? | Người sửa |
|---|---|---|---|---|
| 1 | M3 | ⚠ trong tên 9 phần tử | Không (chỉ nộp file BPMN) | Tố |
| 2 | S3 | Hạn giờ "(2h ⚠)", "(24h ⚠)" trong tên | Không | Phát |
| 3 | S1, S3 | Nhãn trên luồng ra của cổng AND ("Soạn thuốc thực tế", "Trừ kho & hóa đơn"...) | S1 có (Hình S1, mục 3.6) | Phát |
| 4 | C1 as-is | Cổng `AND_Tach` có tên "Thực hiện xét nghiệm và CĐHA song song" | Có (Hình C1 as-is) | Tố |
| 5 | C1, C3, S1 / M1, M3, S3 | Người bệnh khi là lane, khi là pool | Có | Nhóm chốt |
| 7 | S1 | Start ghi "từ HIS", pool gửi ghi "Hệ thống EMR" | Có | Phát |
| 8 | S3 | Chuyển sang M3 bằng task thường | Không | Phát |

Nếu không sửa kịp, ước tính bị trừ như `bpmn/REVIEW.md` mục 4 (khoảng 1,5 điểm). Mục 1–4 và 7 chỉ là đổi tên hoặc xóa
nhãn, sửa trong Camunda Modeler rồi xuất lại PNG trong `bpmn/png/`, chạy lại `report/build_report.py`.

### 2. Báo cáo Word

**Số liệu.** Đối chiếu các bảng thời gian và chi phí chương 3 với `analysis/output/t44-*.csv` và `t48-*.csv`: Bảng 3.8,
3.9, 3.13, 3.15, 3.21–3.24, 3.28, 3.29 và mục 3.6.4 đều khớp (164 phút, chờ 49,8%, chờ kết quả 58,7 phút/1.056 phút,
141.429 đồng/lượt, bác sĩ 70,5%). Chương 4 dùng số SimPy của T49 (205,47 → 178,05 phút) và ghi rõ khác với 164 phút của
event log. Mọi chỗ dùng event log đều ghi là **mô phỏng**. Không thấy tên hay thông tin bệnh của người bệnh.

**Đã sửa trong nhánh này:**

| # | Vị trí | Vấn đề | Đã sửa |
|---|---|---|---|
| W1 | Chương 1 | Bản ghép dùng chương 1 cũ: mục 1.3–1.6 (lý do, mục tiêu, phạm vi, bố cục) trùng phần Mở đầu, mục 1.6 còn bố cục 8 chương cũ; thiếu sơ đồ tổ chức | Chương 1 chia theo mẫu Khoa: 1.1 Tổng quan (lịch sử, quy mô, thành tựu), 1.2 Vinmec Central Park (cơ cấu tổ chức có Hình 1.1, hoạt động ngoại trú); bỏ 1.3–1.6 vì đã có ở Mở đầu. Sửa `build_report.py` cho tiêu đề mới |
| W2 | Mở đầu, mục 2.2.1 | Trỏ "Mục 1.5", "mục 1.5" (không còn) | Trỏ tới mục 2.2.2 và phần Mở đầu |
| W3 | Chương 2–4 | Mã task nội bộ trong câu: "(T18)", "(T27)", "Theo T42", "T48 áp dụng đơn giá T31", "T49 sử dụng SimPy", "Nguồn: T52"... Người đọc không biết T42 là gì | Đổi thành "phân tích của nhóm [n]" hoặc bỏ. Giữ mã giả định "T25-xx" vì là mã trong biên bản PV-TN-01, và tên file như `analysis/T48-chi-phi.md` |
| W4 | Mục 4.4.2 | Link trần tới mục 3 của `analysis/T48-chi-phi.md` không theo IEEE | Thêm tài liệu tham khảo cho phân tích chi phí, trích bằng số |

Dựng lại: `refs: 95 | chưa khớp: []`, `check_links.py` không có liên kết hỏng. `report/report.docx` trong nhánh này là bản
dựng lại; khi T58 (PR #132) merge trước thì dựng lại một lần nữa.

**Còn lại (không sửa trong nhánh này):**

- Mở `report.docx` bằng Word, bấm F9 cập nhật mục lục và số trang (T58).
- Các mục của T58 đợt 2 ở PR #132.
- Lỗi BPMN ở mục 1 nếu kịp sửa; xuất lại PNG thì dựng lại báo cáo.

### 3. Việc nhóm còn lại tới buổi báo cáo 21/12/2026

| Việc | Trạng thái 17/12 |
|---|---|
| T56 Slide | Đã đóng; slide trên Google Slides (link trong issue #56), không có trong `slides/` |
| T58 Soát định dạng | Đợt 2 ở PR #132, chờ review |
| T60 Tập thuyết trình | Còn mở |
| T61 Review cuối | Nhánh này; đóng issue khi merge |
