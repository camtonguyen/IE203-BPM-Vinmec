# Review ký hiệu BPMN toàn bộ theo checklist lỗi (T39)

- **Người review:** Nguyễn Quang Hòa (26410042). Ngày review: 06/12/2026, trên `main` commit `05ee67a`.
- **Phạm vi:** 6 sơ đồ trên `main`: as-is C1, M1, M3, S1, S3 và to-be C1 (`bpmn/as-is/`, `bpmn/to-be/`).
  **Bổ sung 08/12/2026:** C3 as-is (T35) trên PR #109 (commit `14d79e3`, chưa merge), tổng cộng 7 sơ đồ.
- **Vì sao cần:** rubric trừ **0,25 điểm cho mỗi lỗi ký hiệu**. Review này tìm lỗi trước khi giảng viên chấm.
- **Cách làm:** hai lớp.
  1. **Tự động:** script mới [`scripts/lint_bpmn_ky_hieu.py`](../scripts/lint_bpmn_ky_hieu.py) soát 13 lỗi cấu trúc
     (K1–K13) mà `check_bpmn.py` không kiểm. Script đã được thử trên một bản sửa hỏng (đổi cổng gộp song song của M1 thành
     XOR) và bắt đúng lỗi K7.
  2. **Thủ công:** đọc tên phần tử, pool/lane, message flow và ảnh PNG theo 8 tiêu chí (N1–N8) mà script không tự đánh
     giá được.

## 1. Checklist

**Bảng 1. Checklist lỗi ký hiệu BPMN**

| Mã | Lỗi | Cách soát |
|---|---|---|
| K1 | Một cổng vừa gộp vừa tách (nhiều vào, nhiều ra) | Script |
| K2 | Task có nhiều luồng vào, không qua cổng gộp (gộp ngầm) | Script |
| K3 | Task có nhiều luồng ra, không qua cổng tách (tách ngầm) | Script |
| K4 | Start event có luồng vào, end event có luồng ra | Script |
| K5 | Phần tử cụt: không có luồng vào hoặc không có luồng ra | Script |
| K6 | Phần tử không đi tới được từ start, hoặc không có đường tới end | Script |
| K7 | Tách song song nhưng gộp XOR (thiếu đồng bộ) hoặc tách XOR nhưng gộp song song (kẹt luồng) | Script |
| K8 | Message flow nối hai phần tử trong cùng pool (phải dùng sequence flow) | Script |
| K9 | Task/event không tên; cổng tách XOR/OR không có câu hỏi; nhánh ra không có nhãn | Script |
| K10 | Phần tử không thuộc lane nào hoặc thuộc nhiều lane | Script |
| K11 | Phần tử thiếu hình, luồng thiếu đường vẽ (BPMNDI) | Script |
| K12 | Hai hình chồng lên nhau | Script |
| K13 | Sau cổng event-based không phải catch event / receive task | Script |
| N1 | Task đặt tên *động từ + đối tượng*; event đặt tên trạng thái/sự kiện | Đọc |
| N2 | Tên phần tử không chứa ký hiệu riêng của nhóm (⚠, mã câu hỏi), hạn giờ vẽ bằng timer hoặc ghi chú | Đọc |
| N3 | Cổng song song (AND) không có điều kiện: không đặt câu hỏi, luồng ra không ghi nhãn | Đọc + script |
| N4 | Bên ngoài tổ chức là pool, vai trò nội bộ là lane; quy ước thống nhất giữa các sơ đồ | Đọc |
| N5 | Message flow có nhãn tên thông điệp, đúng chiều | Đọc + script |
| N6 | Cổng gộp không cần tên; cổng tách có tên dạng câu hỏi kết thúc bằng "?" | Script |
| N7 | Style đồng bộ (màu, font, kích thước) giữa các sơ đồ | Xem PNG |
| N8 | Mỗi sơ đồ có ảnh PNG trong `bpmn/png/` khớp file `.bpmn` | Xem thư mục |

## 2. Kết quả

Chạy:

```bash
python scripts/check_bpmn.py bpmn
python scripts/lint_bpmn_ky_hieu.py bpmn
```

**Bảng 2. Kết quả soát tự động (K1–K13)**

| Sơ đồ | Phần tử | Luồng | Cổng điều kiện | Cặp AND | Lỗi K1–K13 |
|---|---|---|---|---|---|
| C1 as-is | 63 | 78 | 26 | 1 | 0 |
| M1 as-is | 41 | 52 | 15 | 1 | 0 |
| M3 as-is | 51 | 61 | 16 | 2 | 0 |
| S1 as-is | 45 | 54 | 17 | 1 | 0 |
| S3 as-is | 49 | 59 | 19 | 1 | 0 |
| C1 to-be | 74 | 92 | 30 | 2 | 0 |
| C3 as-is (#109) | 55 | 72 | 27 | 1 | 0 |

Cả 7 sơ đồ **không có lỗi cấu trúc**: không cổng vừa tách vừa gộp, không task gộp/tách ngầm, không phần tử cụt, mọi phần
tử đi tới được end, mọi cặp tách/gộp cùng loại, message flow đều nối hai pool khác nhau, mọi phần tử có hình trên sơ đồ.

**Bảng 3. Kết quả soát thủ công (N1–N8)**

Ký hiệu: ✓ đạt · △ nên sửa · ✗ thiếu.

| Sơ đồ | N1 Tên | N2 Ký hiệu riêng | N3 Cổng AND | N4 Pool/lane | N5 Message | N6 Cổng | N7 Style | N8 PNG |
|---|---|---|---|---|---|---|---|---|
| C1 as-is | ✓ | ✓ | △ (1) | △ (người bệnh là lane) | ✓ | ✓ | ✓ | ✓ |
| M1 as-is | △ (1) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| M3 as-is | ✓ | △ (9) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| S1 as-is | △ (1) | ✓ | △ (2) | △ (người bệnh là lane) | ✓ | ✓ | △ (màu) | ✓ |
| S3 as-is | △ (1) | △ (4) | △ (2) | ✓ | ✓ | ✓ | △ (màu) | ✓ |
| C1 to-be | ✓ | ✓ | ✓ | △ (như C1 as-is) | ✓ | ✓ | ✓ | ✓ |
| C3 as-is (#109) | ✓ | ✓ | ✓ | △ (người bệnh là lane) | ✓ | ✓ | ✓ | ✓ |

## 3. Danh sách điểm cần sửa

Số trong ngoặc ở Bảng 3 là số chỗ. Chi tiết phần M1, S1, S3, C3 xem thêm review chéo T38 (`bpmn/REVIEW-T38-cheo.md`).

**Bảng 4. Điểm cần sửa theo sơ đồ**

| # | Sơ đồ | Tiêu chí | Phần tử | Vấn đề | Đề xuất | Người sửa |
|---|---|---|---|---|---|---|
| 1 | M3 | N2 | Task `T_BaoTK`, `T_ThongTin`, `T_BoSung`, `T_DongSai`, `T_XuLyKhoa`, `T_XemXet`, `T_TheoDoi`; luồng `F51`; message `MF_ThongTin` | Ký hiệu ⚠ nằm trong tên 9 phần tử. ⚠ là quy ước đánh dấu giả định trong file mô tả, không phải ký hiệu BPMN; trên ảnh sơ đồ trông như lỗi | Bỏ ⚠ khỏi tên; thêm **một** text annotation "Bước có viền đứt / ghi chú: giả định của nhóm, xem mô tả M3" hoặc annotation gắn vào từng task | Tố (người vẽ M3) / Hòa |
| 2 | S3 | N2 | `T_S3_GhiNhanTuXa`, `T_S3_XuLyMuc1`, `T_S3_HopKhanHoiDong`, message `MF_S3_XacNhan2h` | Hạn giờ "(2h ⚠)", "(24h ⚠)" trong tên | Bỏ khỏi tên; hạn giờ ghi bằng text annotation, hoặc timer boundary event không ngắt | Phát |
| 3 | S1, S3 | N3 | `AND_Split_S1`, `AND_Split_S3` | Luồng ra của cổng song song có nhãn (dễ đọc thành điều kiện) | Xóa nhãn trên luồng ra của cổng AND | Phát |
| 4 | C1 as-is | N3 | `AND_Tach` *Thực hiện xét nghiệm và CĐHA song song* | Cổng AND đặt tên như một task | Xóa tên cổng (luồng ra không có nhãn, đã đúng) hoặc đổi thành annotation | Tố |
| 5 | C1, S1, C3 (và C1 to-be) | N4 | Lane *Người bệnh* | Người bệnh là lane, trong khi M1, M3, S3 vẽ người bệnh là pool riêng | **Nhóm chốt quy ước**, đề xuất: người bệnh là **lane** khi trực tiếp thực hiện bước trong quy trình của bệnh viện (C1, S1: ký phiếu, đóng tiền, nhận thuốc; C1 to-be cần user task cho người bệnh khi chạy Camunda), là **pool** khi chỉ gửi/nhận thông tin (M1, M3, S3). Ghi quy ước này vào chương Mô hình hóa của báo cáo để giảng viên không coi là lỗi | Tố chốt, cả nhóm |
| 6 | M1 | N1 | `T_PheDuyet` | Tên *Phê duyệt, ban hành lịch…* mâu thuẫn với nhánh *Trả lại* ngay sau | Đổi thành *Xem xét, phê duyệt lịch kèm lịch trực*. **Đã sửa ở PR #104** | Phúc |
| 7 | S1 | N1 | `Start_S1` | Start event ghi *từ HIS*, pool gửi ghi *Hệ thống EMR* | Thống nhất một tên | Phát |
| 8 | S3 | N1 | `T_S3_ChuyenM3` | Chuyển sang quy trình M3 bằng task thường | Gợi ý: send task hoặc call activity | Phát |

**Ngoài phạm vi lỗi ký hiệu** (ghi lại để không sót, không tính vào mục 4):

| # | Sơ đồ | Tiêu chí | Phần tử | Vấn đề | Đề xuất | Người sửa |
|---|---|---|---|---|---|---|
| 9 | S1, S3 | N7 | Ảnh PNG | Cổng vàng, end event đỏ; các ảnh còn lại đen trắng. Màu không nằm trong file `.bpmn` mà do công cụ xuất ảnh. Đây là style trình bày, thuộc T41 | Xuất lại PNG cùng một công cụ, cùng style (T41) | Phương |

C3 (trước đây là mục 10, *chưa có file*) đã có ở PR #109: 0 lỗi K1–K13, không có lỗi ký hiệu khi đọc tay; điểm lệch
với mô tả xem review chéo T38, mục C3.

**Không tính là lỗi** (đã xem và giữ nguyên):

- Cổng gộp liên tiếp như `M1_S1` → `M2_S1` (S1), `M2_S3` → `M3_S3` (S3), `M5`, `M6` (M3): mỗi cổng đóng một cổng tách
  khác nhau, đúng cấu trúc khối.
- Text annotation không nối với phần tử nào (`Ann_GiaDinh` ở C1, M1): ghi chú chung cho cả sơ đồ, hợp lệ.
- *Lịch có hiệu lực* (M1) là intermediate event không loại, dùng làm mốc: hợp lệ.
- Hai cổng cùng tên *Buổi khám đã có người bệnh đặt hẹn?* (M1) nằm trên hai nhánh khác nhau, kết quả khác nhau: hợp lệ.
- C1 to-be: 62 phần tử `userTask` đếm thô là do `zeebe:userTask` trong `extensionElements` (Camunda 8), không phải task
  trùng; script đã bỏ qua phần mở rộng.

## 4. Ước lượng điểm có thể bị trừ

Nếu giảng viên tính mỗi mục 1–7 ở Bảng 4 là một lỗi (mục 8 là gợi ý; mục 9 là style ảnh của T41, không phải lỗi ký
hiệu), nhóm có thể mất tới khoảng **7 × 0,25 = 1,75 điểm** trên phần mô hình hóa. Mục 6 đã sửa ở PR #104, nên mức còn
lại hiện tại là **6 × 0,25 = 1,5 điểm**. Đây là ước lượng của người review, không phải cách chấm chính thức.
Mục 1–4 sửa trong vài phút trên Camunda Modeler; mục 5 chỉ cần chốt quy ước và ghi vào báo cáo.

## 5. Dùng script cho các PR sau

- Chạy `python scripts/lint_bpmn_ky_hieu.py bpmn` trước khi mở PR có file `.bpmn`; mục tiêu là 0 điểm cần xem.
- Script chỉ báo cáo, luôn thoát mã 0, nên **chưa** thêm vào CI để không chặn PR đang mở. Khi C3 merge và các mục ở
  Bảng 4 đã sửa, có thể thêm một bước vào `.github/workflows/check.yml` (việc của Phát, T04).
- Script không kiểm được nghĩa của tên phần tử (N1, N2, N4): vẫn cần người review đọc sơ đồ.
