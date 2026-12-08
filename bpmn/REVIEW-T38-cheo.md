# Review chéo BPMN của Phúc và Phát (T38)

- **Người review:** Nguyễn Quang Hòa (26410042). Ngày review: 06/12/2026, trên `main` commit `05ee67a`.
- **Phạm vi:** `bpmn/as-is/M1-lap-lich-bac-si.bpmn` (Phúc, T36), `bpmn/as-is/S1-cap-phat-thuoc.bpmn` và
  `bpmn/as-is/S3-khieu-nai.bpmn` (Phát, T37), cùng ảnh trong `bpmn/png/`.
- **Bổ sung 08/12/2026:** **C3 Thanh toán, bảo lãnh bảo hiểm (Phúc, T35)**, file `bpmn/as-is/C3-thanh-toan-bao-hiem.bpmn`
  trên PR #109 (commit `14d79e3`, chưa merge). Kết quả ở mục C3 dưới đây.
- **Góp ý nằm ở file này.** PR #93 (M1) và #94 (S1, S3) đã merge trước khi review xong, nên góp ý cho từng sơ đồ được
  ghi ở mục 3 của file này thay cho comment trên PR. Tác giả sửa bằng PR mới (ví dụ #104 của Phúc sửa M1-1, M1-2).
  Với C3 (PR #109 còn mở), Hòa dán tóm tắt C3-1 đến C3-5 lên PR #109.
- **Cách review:** đọc XML từng sơ đồ, liệt kê mọi luồng bằng script; xem ảnh PNG; đối chiếu với mô tả quy trình
  (`docs/processes/M1-…`, `S1-…`, `S3-…`, `C3-…`); chạy `scripts/check_bpmn.py` (đếm cổng, split/join) và
  `scripts/lint_bpmn_ky_hieu.py` (lỗi ký hiệu, xem T39 (`bpmn/REVIEW.md`)). Mã phần tử (ví dụ `T_PheDuyet`) ghi
  kèm để tác giả tìm nhanh trong Camunda Modeler.

## 1. Tiêu chí

**Bảng 1. Tiêu chí review chéo BPMN**

| # | Tiêu chí | Căn cứ |
|---|---|---|
| 1 | XML hợp lệ, mở được trên Camunda Modeler / bpmn.io (có BPMNDI) | CI `bpmn` |
| 2 | > 7 cổng điều kiện, có cặp split/join song song | CONTRIBUTING mục 4; rubric hạng mục 2 |
| 3 | Không lỗi ký hiệu: cổng tách/gộp đúng loại, không có task cụt, start/end đúng, message flow chỉ giữa các pool | Checklist T39 |
| 4 | Cổng tách có câu hỏi, mọi nhánh ra có nhãn; task đặt tên động từ + đối tượng; event đặt tên trạng thái | Checklist PR template |
| 5 | Khớp mô tả quy trình: các cổng trong mô tả đều có trên sơ đồ, phần thêm mới được ghi lại trong mô tả | `docs/processes/` |
| 6 | Pool/lane hợp lý: bên ngoài tổ chức là pool riêng, vai trò nội bộ là lane | Quy ước nhóm (C1, M3) |
| 7 | Bố cục đọc được: nhãn không đè nhau, ít đường cắt, style đồng bộ với các sơ đồ khác | T41 |

## 2. Bảng tổng hợp

Ký hiệu: ✓ đạt · △ đạt nhưng nên sửa · ✗ chưa đạt.

**Bảng 2. Kết quả review chéo BPMN**

| Sơ đồ | Tác giả | 1. XML | 2. Cổng / split-join | 3. Ký hiệu | 4. Nhãn | 5. Khớp mô tả | 6. Pool/lane | 7. Bố cục | Kết luận |
|---|---|---|---|---|---|---|---|---|---|
| M1 | Duy Phúc | ✓ | 15 cổng; 1 cặp AND ✓ | ✓ | △ (1 tên task, đã sửa ở #104) | ✓ (đủ 9 cổng của mô tả) | ✓ | △ | Đạt, sửa nhỏ |
| S1 | Hoàng Phát | ✓ | 17 cổng; 1 cặp AND ✓ | △ (nhãn trên luồng AND, S1-2) | △ (tên HIS/EMR, S1-4) | ✓ (đủ 12 cổng của mô tả) | △ (người bệnh là lane, cần chốt quy ước) | △ (style khác) | Cần sửa ký hiệu |
| S3 | Hoàng Phát | ✓ | 19 cổng; 1 cặp AND ✓ | △ (⚠ và hạn giờ trong tên task S3-1; nhãn trên luồng AND S3-3) | △ (1 câu hỏi cổng, S3-6) | △ (3 cổng chưa có trong mô tả) | ✓ | △ (style khác) | Cần sửa ký hiệu |
| C3 | Duy Phúc | ✓ | 27 cổng; 1 cặp AND ✓ | ✓ | ✓ | △ (C3-1, C3-2) | △ (người bệnh là lane, như S1-1) | ✓ | Đạt, sửa nhỏ |

Cả bốn sơ đồ **không có lỗi cấu trúc** (K1–K13 của T39: không cổng vừa tách vừa gộp, không task gộp/tách ngầm, không
phần tử cụt hay không tới được end, cặp tách/gộp cùng loại, message flow đều nối hai pool khác nhau). Khi đọc tay, **S1
và S3 còn lỗi ký hiệu** giảng viên có thể trừ điểm: S1-2, S3-1, S3-3 (tương ứng mục 2, 3 Bảng 4 của T39, tiêu chí N2,
N3). Các lỗi này nằm trong ước lượng điểm có thể bị trừ ở T39 mục 4; cần sửa trước khi nộp. Các điểm còn lại là chỗ
làm sơ đồ khó đọc hoặc lệch với mô tả.

## 3. Chi tiết

### M1 – Lập lịch bác sĩ (Phúc)

**Điểm tốt:** dùng đúng loại event cho bài toán: timer start *Đầu kỳ lập lịch*, cổng event-based chờ *Hết kỳ lịch*
(timer) hoặc *Bác sĩ báo nghỉ / đổi ca* (conditional), vòng lặp quay về `J_Cho` sau mỗi thay đổi. Cặp AND sau phê duyệt
đúng như mô tả (3 nhánh). Các vòng *Có trùng lịch*, *Có xung đột*, *Trả lại* đều quay về một cổng gộp `J_LapNhap`.

Trạng thái 08/12: M1-1 và M1-2 đã sửa ở PR #104 (`T_PheDuyet` thành *Xem xét, phê duyệt lịch kèm lịch trực*,
`T_SapXep` thành *Sắp xếp lịch hẹn khác cho người bệnh (C4)*).

| # | Mức | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|---|
| M1-1 | Nên sửa | `T_PheDuyet` → cổng *Lịch được phê duyệt?* | Tên task *Phê duyệt, ban hành lịch kèm lịch trực* nói lịch đã được ban hành, nhưng cổng ngay sau lại có nhánh *Trả lại*. Người chấm đọc sẽ thấy mâu thuẫn | Đổi tên thành *Xem xét, phê duyệt lịch kèm lịch trực*; việc *ban hành* đã thể hiện ở nhánh *Duyệt* → AND |
| M1-2 | Gợi ý | `T_BaoNB` (Đổi ngày) → `J_SapXep` → `T_SapXep` | Nhánh người bệnh *Đổi ngày* sau khi đã được gọi (`T_BaoNB`) lại đi vào task *Gọi báo, sắp xếp lịch hẹn khác*: gọi người bệnh hai lần | Đổi tên `T_SapXep` thành *Sắp xếp lịch hẹn khác cho người bệnh (C4)*, hoặc ghi chú là cùng một cuộc gọi |
| M1-3 | Gợi ý | Đường từ *Đăng ký ngày nghỉ, nguyện vọng ca* lên `J_LapNhap` | Đường này chạy trùng một đoạn với vòng *Có xung đột* (từ cổng *Bác sĩ đồng ý lịch?*), khó biết đường nào đi đâu trên ảnh PNG | Tách hai đường ra hai cao độ khác nhau trong lane *Bác sĩ* |
| M1-4 | Gợi ý | `E_HieuLuc` | Intermediate event *Lịch có hiệu lực* không có loại (none event) dùng làm mốc: hợp lệ, nhưng nếu muốn báo cho các quy trình khác (C4) thì có thể đổi thành *message/signal throw* | Giữ nguyên nếu chỉ là mốc |

### S1 – Cấp phát thuốc (Phát)

**Điểm tốt:** đủ 12 cổng của mô tả, đúng thứ tự. Start event là *message start* nhận đơn từ pool bác sĩ/EMR, có
message flow hai chiều cho tham vấn bác sĩ và bảo lãnh. Vòng kiểm tra chéo (*Sai lệch* → *Hiệu chỉnh lại khay thuốc*
→ quay về `M_S1_PreCheck`) đúng cách: có cổng gộp trước task, không nối thẳng vào task. Các cổng gộp lồng nhau
(`M1_S1` rồi `M2_S1`) là đúng cấu trúc khối: `M1_S1` đóng cổng *Bác sĩ đồng ý đổi thuốc?*, `M2_S1` đóng cổng *Có cảnh báo?*.

| # | Mức | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|---|
| S1-1 | **Cần nhóm chốt** | `Lane_NB_S1` *Người bệnh / Thân nhân* | Người bệnh là **lane trong pool Bệnh viện**. Theo BPMN, bên ngoài tổ chức thường là pool riêng, trao đổi bằng message flow. M1, M3, S3 vẽ người bệnh là pool riêng; C1 và S1 để là lane, nên 6 sơ đồ chưa theo một quy ước. Giảng viên có thể trừ điểm nếu không giải thích | Đề xuất quy ước (xem T39 mục 3, `bpmn/REVIEW.md`): người bệnh là **lane** khi trực tiếp làm bước trong quy trình của bệnh viện (C1, S1: ký, đóng tiền, nhận thuốc), là **pool** khi chỉ gửi/nhận thông tin (M1, M3, S3). Nếu nhóm đồng ý thì S1 giữ nguyên, chỉ cần ghi quy ước vào báo cáo. Nếu nhóm chọn pool cho tất cả thì 4 task trong lane đổi thành task của dược sĩ/thu ngân + message flow, ví dụ *Thông báo hết thuốc, đưa đơn mua ngoài* → người bệnh |
| S1-2 | Nên sửa | `AND_Split_S1`, `AND_Join_S1` | Hai cổng song song có tên, hai luồng ra có nhãn (*Soạn thuốc thực tế*, *Trừ kho & hóa đơn*). Cổng AND không có điều kiện; nhãn trên luồng ra dễ bị đọc là điều kiện rẽ nhánh | Xóa nhãn trên hai luồng ra; tên cổng có thể giữ hoặc chuyển thành text annotation |
| S1-3 | Gợi ý | `P_BaoHiem_S1` | Một pool gộp hai bên khác nhau: *Công ty bảo hiểm tư nhân* và *Cơ quan BHXH*. Message *Dữ liệu thanh toán BHYT* đi BHXH, *Hồ sơ bảo lãnh* đi công ty bảo hiểm | Giữ được (C1 cũng gộp), nhưng nên ghi rõ trong mô tả; nếu tách thì mỗi bên một pool |
| S1-4 | Gợi ý | `Start_S1` | Tên start event ghi *từ HIS*, tên pool gửi ghi *Hệ thống EMR* | Thống nhất một tên (HIS hoặc EMR) |
| S1-5 | Gợi ý | Toàn sơ đồ | Cổng màu vàng, end event màu đỏ, khác 5 sơ đồ còn lại (đen trắng) | Để T41 (Phương) chuẩn hóa style trước khi xuất PNG |

### S3 – Giải quyết khiếu nại (Phát)

**Điểm tốt:** phân 3 mức khiếu nại rõ, mức 3 nối sang M3 (sự cố y khoa) đúng liên kết đã mô tả. Cặp AND (RCA ∥ tính
bồi hoàn) chỉ chạy khi bệnh viện có sai sót, đúng mô tả. Người bệnh và Hội đồng hòa giải là pool riêng, 7 message flow
đều đúng chiều.

| # | Mức | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|---|
| S3-1 | Nên sửa | `T_S3_GhiNhanTuXa` (2h ⚠), `T_S3_XuLyMuc1` (24h ⚠), `T_S3_HopKhanHoiDong` (24h ⚠) | Hạn giờ và ký hiệu ⚠ nằm trong tên task. ⚠ là quy ước của nhóm trong file mô tả, không phải ký hiệu BPMN; hạn giờ trong BPMN vẽ bằng **timer boundary event** hoặc ghi chú | Bỏ "(2h ⚠)", "(24h ⚠)" khỏi tên; thêm text annotation "Mục tiêu 2 giờ – giả định của nhóm" gắn vào task, hoặc timer boundary event không ngắt (non-interrupting) dẫn tới task *Nhắc xử lý quá hạn* |
| S3-2 | Nên sửa | Cổng *Có đề xuất hỗ trợ thiện chí?*, `G6_S3_LoaiBoiHoan`, `G9_S3_ChiTra` | Ba cổng này có trên sơ đồ nhưng chưa có trong mục 7 của `docs/processes/S3-khieu-nai.md` (mô tả có 9 cổng, sơ đồ có 12 cổng tách) | Bổ sung 3 cổng vào mô tả để hai file khớp nhau |
| S3-3 | Nên sửa | `AND_Split_S3`, `AND_Join_S3` | Như S1-2: luồng ra của cổng AND có nhãn (*Điều tra RCA*, *Tính bồi hoàn*) | Xóa nhãn trên luồng |
| S3-4 | Gợi ý | Nhánh *Không đồng thuận* → *Chuyển cấp cao / Hội đồng hòa giải vòng 2* → end | Nhánh này kết thúc mà không qua *Cập nhật CRM, gửi khảo sát & lưu hồ sơ*, nên hồ sơ khiếu nại chuyển cấp cao không được ghi nhận trên CRM | Cho nhánh này đi qua bước cập nhật CRM trước end, hoặc ghi rõ là hồ sơ được mở lại ở quy trình khác |
| S3-5 | Gợi ý | `T_S3_ChuyenM3` | Chuyển sang quy trình khác (M3) vẽ bằng task thường | Có thể dùng *send task* hoặc *call activity* "M3 Quản lý sự cố y khoa" để người đọc thấy là liên kết quy trình |
| S3-6 | Gợi ý | `G9_S3_ChiTra` *Có phát sinh bồi hoàn tài chính?* | Thông tin này đã biết từ cổng `G6_S3_LoaiBoiHoan` trước đó; cổng thứ hai hỏi lại cùng một điều | Giữ được (để có nhánh *Không phát sinh* cho ca do hiểu nhầm), nhưng nên đổi câu hỏi thành *Phương án có chi trả tiền?* cho rõ |
| S3-7 | Gợi ý | Toàn sơ đồ | Style màu như S1-5 | T41 |

### C3 – Thanh toán, bảo lãnh bảo hiểm (Phúc, PR #109)

**Điểm tốt:** 23 task, 27 cổng, đủ 3 nhánh chi trả (tự chi trả, BHYT, bảo hiểm tư nhân) như mô tả. Hai bên ngoài
(*Công ty bảo hiểm tư nhân*, *Cơ quan BHXH*) là hai pool riêng, 4 message flow đúng chiều. Chờ bảo lãnh vẽ bằng
*message intermediate catch event* (*Đã nhận kết quả bảo lãnh*), đúng ký hiệu. Cổng AND không tên, luồng ra không nhãn.
Giả định của nhóm ghi bằng text annotation, không đặt ⚠ trong tên task. Ảnh PNG đen trắng, cùng style với C1, M1, M3.
Script `lint_bpmn_ky_hieu.py`: 0 điểm cần xem.

| # | Mức | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|---|
| C3-1 | Nên sửa | `G6_KetQuaBL` *Kết quả bảo lãnh?* | Sơ đồ có 2 nhánh (*Chấp thuận*, *Từ chối*), mô tả mục cổng 6 có 3 kết quả: *chấp thuận toàn bộ / một phần / từ chối* | Đổi nhãn nhánh thành *Chấp thuận (toàn bộ hoặc một phần)*; phần không được chấp thuận đã đi qua cổng `G7_DoiChieu` (*Thiếu*) nên không cần thêm task |
| C3-2 | Nên sửa | `P_Split`/`P_Join`; `G_KhachMoi`, `G_SauKham`, `G12_TuBoiThuong` | Mô tả đề xuất song song *gửi bảo lãnh ∥ lĩnh thuốc*, sơ đồ vẽ *ký chứng từ ∥ lĩnh thuốc*. Ba cổng trên có trong sơ đồ nhưng chưa có trong danh sách cổng của mô tả (11 cổng, sơ đồ có 14 cổng tách) | Cách vẽ của sơ đồ hợp lý (bảo lãnh phải xong mới biết số tiền); sửa đoạn *Song song* và bổ sung 3 cổng vào `docs/processes/C3-thanh-toan-bao-hiem.md` cho khớp |
| C3-3 | Gợi ý | `E_NhanKQ` sau `T_GuiBL` | Nếu công ty bảo hiểm không phản hồi, luồng đứng mãi ở catch event. Mô tả nêu thời gian xử lý 15–45 phút | Thêm cổng event-based: *Đã nhận kết quả bảo lãnh* hoặc timer *Quá 45 phút* → hướng dẫn người bệnh tự thanh toán, tự nộp hồ sơ (nối vào nhánh *Không chờ*) |
| C3-4 | Gợi ý | `G_SauKham` *Lượt khám thanh toán theo hình thức nào?* | Hỏi lại câu của `G1_HinhThuc` sau khi khám (như S3-6). Hợp lệ vì cổng không mang dữ liệu, nhưng người đọc dễ thấy trùng | Giữ, hoặc thêm text annotation "theo hình thức đã khai ở tiếp đón" |
| C3-5 | Cần nhóm chốt | `Lane_NB`; `T_TuNop` → pool *Công ty bảo hiểm* | Người bệnh là lane (như C1, S1, xem S1-1). Riêng *Tự nộp hồ sơ bồi thường* xảy ra sau khi rời bệnh viện, không thuộc quy trình của bệnh viện | Theo quy ước đề xuất ở S1-1 thì giữ lane; có thể bỏ `T_TuNop` và cổng `G12_TuBoiThuong`, kết thúc ở *Đã hoàn tất thanh toán*, ghi việc tự nộp vào mô tả |

## 4. Việc cần làm sau review

**Bảng 3. Danh sách sửa theo người phụ trách**

| Người | Việc | Mức |
|---|---|---|
| Cả nhóm (Tố chốt) | S1-1, C3-5: quy ước người bệnh là pool hay lane, áp dụng cho cả C1, C3 | Cần chốt |
| Phát | S1-2, S3-1, S3-2, S3-3 | Nên sửa |
| Phúc | M1-1, M1-2 | Đã sửa (#104) |
| Phúc | C3-1, C3-2 (trên PR #109 hoặc PR sau) | Nên sửa |
| Phương | S1-5, S3-7 khi chuẩn hóa style (T41) | Gợi ý |

Các mục *Gợi ý* tác giả tự quyết, không bắt buộc. Sau khi sửa, chạy lại:

```bash
python scripts/check_bpmn.py bpmn
python scripts/lint_bpmn_ky_hieu.py bpmn
```
