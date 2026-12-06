# Review chéo BPMN của Phúc và Phát (T38)

- **Người review:** Nguyễn Quang Hòa (26410042). Ngày review: 06/12/2026, trên `main` commit `05ee67a`.
- **Phạm vi:** `bpmn/as-is/M1-lap-lich-bac-si.bpmn` (Phúc, T36), `bpmn/as-is/S1-cap-phat-thuoc.bpmn` và
  `bpmn/as-is/S3-khieu-nai.bpmn` (Phát, T37), cùng ảnh trong `bpmn/png/`.
- **Chưa review được:** **C3 Thanh toán, bảo lãnh bảo hiểm (Phúc, T35)**. Ngày 06/12 trên `main` và trên các nhánh của
  repo chưa có file `bpmn/as-is/C3-*.bpmn`. C3 to-be (T45) và phần C3 của T42 đang chờ file này. Khi có PR C3, Hòa review
  bổ sung vào file này theo đúng các tiêu chí dưới đây.
- **Cách review:** đọc XML từng sơ đồ, liệt kê mọi luồng bằng script; xem ảnh PNG; đối chiếu với mô tả quy trình
  (`docs/processes/M1-…`, `S1-…`, `S3-…`); chạy `scripts/check_bpmn.py` (đếm cổng, split/join) và
  `scripts/lint_bpmn_ky_hieu.py` (lỗi ký hiệu, xem T39 (`bpmn/REVIEW-T39-ky-hieu.md`)). Mã phần tử (ví dụ `T_PheDuyet`) ghi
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
| M1 | Duy Phúc | ✓ | 15 cổng; 1 cặp AND ✓ | ✓ | △ (1 tên task) | ✓ (đủ 9 cổng của mô tả) | ✓ | △ | Đạt, sửa nhỏ |
| S1 | Hoàng Phát | ✓ | 17 cổng; 1 cặp AND ✓ | ✓ | △ (nhãn trên luồng AND) | ✓ (đủ 12 cổng của mô tả) | △ (người bệnh là lane, cần chốt quy ước) | △ (style khác) | Đạt, sửa nhỏ |
| S3 | Hoàng Phát | ✓ | 19 cổng; 1 cặp AND ✓ | ✓ | △ (⚠ và hạn giờ trong tên task) | △ (3 cổng chưa có trong mô tả) | ✓ | △ (style khác) | Đạt, sửa nhỏ |

Cả ba sơ đồ **không có lỗi ký hiệu bắt buộc phải sửa** theo checklist T39 (không cổng vừa tách vừa gộp, không task
gộp/tách ngầm, không phần tử cụt hay không tới được end, cặp tách/gộp cùng loại, message flow đều nối hai pool khác nhau).
Các điểm dưới đây là chỗ giảng viên có thể bắt lỗi hoặc làm sơ đồ khó đọc.

## 3. Chi tiết

### M1 – Lập lịch bác sĩ (Phúc)

**Điểm tốt:** dùng đúng loại event cho bài toán: timer start *Đầu kỳ lập lịch*, cổng event-based chờ *Hết kỳ lịch*
(timer) hoặc *Bác sĩ báo nghỉ / đổi ca* (conditional), vòng lặp quay về `J_Cho` sau mỗi thay đổi. Cặp AND sau phê duyệt
đúng như mô tả (3 nhánh). Các vòng *Có trùng lịch*, *Có xung đột*, *Trả lại* đều quay về một cổng gộp `J_LapNhap`.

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
| S1-1 | **Cần nhóm chốt** | `Lane_NB_S1` *Người bệnh / Thân nhân* | Người bệnh là **lane trong pool Bệnh viện**. Theo BPMN, bên ngoài tổ chức thường là pool riêng, trao đổi bằng message flow. M1, M3, S3 vẽ người bệnh là pool riêng; C1 và S1 để là lane, nên 6 sơ đồ chưa theo một quy ước. Giảng viên có thể trừ điểm nếu không giải thích | Đề xuất quy ước (xem T39 mục 3, `bpmn/REVIEW-T39-ky-hieu.md`): người bệnh là **lane** khi trực tiếp làm bước trong quy trình của bệnh viện (C1, S1: ký, đóng tiền, nhận thuốc), là **pool** khi chỉ gửi/nhận thông tin (M1, M3, S3). Nếu nhóm đồng ý thì S1 giữ nguyên, chỉ cần ghi quy ước vào báo cáo. Nếu nhóm chọn pool cho tất cả thì 4 task trong lane đổi thành task của dược sĩ/thu ngân + message flow, ví dụ *Thông báo hết thuốc, đưa đơn mua ngoài* → người bệnh |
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

## 4. Việc cần làm sau review

**Bảng 3. Danh sách sửa theo người phụ trách**

| Người | Việc | Mức |
|---|---|---|
| Cả nhóm (Tố chốt) | S1-1: quy ước người bệnh là pool hay lane, áp dụng cho cả C1 | Cần chốt |
| Phát | S1-2, S3-1, S3-2, S3-3 | Nên sửa |
| Phúc | M1-1 | Nên sửa |
| Phúc | Mở PR BPMN C3 (T35) để Hòa review và Tố làm C3 to-be | Trễ hạn 06/12 |
| Phương | S1-5, S3-7 khi chuẩn hóa style (T41) | Gợi ý |

Các mục *Gợi ý* tác giả tự quyết, không bắt buộc. Sau khi sửa, chạy lại:

```bash
python scripts/check_bpmn.py bpmn
python scripts/lint_bpmn_ky_hieu.py bpmn
```
