# Review lần cuối báo cáo và BPMN (T61), đợt 1

- **Người review:** Nguyễn Quang Hòa (26410042). Ngày: 13/12/2026, trên `main` commit `d6ad5b6`.
- **Phạm vi đợt 1:** 8 sơ đồ BPMN trong `bpmn/`, chương 4 (`report/sections/04-phan-tich-quy-trinh.md`) đối chiếu với
  các file phân tích gốc. Báo cáo Word (T54) mới có khung (`report/report.docx` trên nhánh T54, chưa merge), chương 2, 3,
  5, 6 chưa có trên `main`, nên **đợt 2** review bản Word ghép sau khi T54 xong.

## 1. BPMN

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

## 2. Chương 4 – Phân tích quy trình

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

## 3. Việc còn lại cho đợt 2

- Review bản Word sau T54: mục lục, đánh số hình (tên dưới) và bảng (tên trên), tài liệu tham khảo thống nhất giữa các
  chương, mọi số liệu từ event log ghi rõ là **mô phỏng**.
- Chạy lại hai script BPMN sau khi các mục ở Bảng 2 được sửa.
