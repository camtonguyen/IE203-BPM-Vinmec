## 4.3. Mô hình hóa quy trình sau cải tiến (TO-BE) của C1

> Người viết: Nguyễn Thị Cẩm Tố (26410134). To-be của C3 do Huỳnh Duy Phúc viết. Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép.

Mô hình to-be của C1 áp dụng 8 thay đổi TB-01 đến TB-08 ở Bảng 4.2 lên mô hình as-is, giữ nguyên các bước không có điểm
đau đủ rõ: định danh bằng ít nhất 2 thông tin, khám, cận lâm sàng song song, chỉ định bổ sung, hội chẩn, kết luận,
nhập viện, chuyển viện, xử trí cấp cứu, hẹn tái khám và nhánh về chờ kết quả chuyên sâu [1].

![Mô hình BPMN C1 to-be](../../bpmn/png/C1-kham-ngoai-tru-to-be.png)

Hình 4.1. Mô hình BPMN quy trình khám ngoại trú sau cải tiến (TO-BE)

**Bảng 4.3. So sánh cấu trúc mô hình C1 as-is và to-be**

| Chỉ tiêu | As-is | To-be |
|---|---|---|
| Số công việc | 31 | 36 |
| Số cổng XOR tách | 17 | 19 |
| Số cặp cổng song song (tách và gộp) | 1 | 2 |
| Số kết thúc | 6 | 6 |
| Số luồng thông điệp | 3 | 3 |
| Số làn | 7 | 8 (thêm làn *Hệ thống My Vinmec / HIS*) |

Nguồn: kiểm tra bằng `scripts/check_bpmn.py` và đếm trực tiếp trên hai file BPMN [2][3].

Những điểm khác biệt chính của mô hình to-be:

- Đầu vào: cổng *Đã khai hồ sơ trên app?* thay cho *Có đặt lịch trước?*: người đã khai hồ sơ *quét mã QR check-in*,
  người chưa khai vẫn đăng ký tại quầy. Bỏ bước *lấy số*; hệ thống *gửi số thứ tự và giờ chờ dự kiến* (TB-01, TB-02).
- Chỉ định: thêm *xác nhận chỉ định và chi phí dự kiến* trước cổng người bệnh đồng ý (TB-04). Đóng tạm ứng và thanh
  toán chỉ định đi qua app hoặc QR (TB-03).
- Chờ kết quả: thêm *báo có kết quả và giờ quay lại*; bác sĩ *đọc kết quả, ưu tiên lượt quay lại* (TB-05).
- Kê đơn: thêm *xác nhận chi phí đơn thuốc* và vòng điều chỉnh đơn ngay khi kê (TB-06).
- Cuối lượt: cổng song song giữa chờ bảo lãnh và *soạn thuốc theo đơn*, gộp lại rồi thanh toán, *phát thuốc đã
  soạn* (TB-08). Hồ sơ bảo lãnh gửi tự động khi kết luận xong, thu ngân chỉ *xác nhận kết quả bảo lãnh* (TB-07).

Mô hình tuân thủ các quy tắc BPMN của đề tài: tên task dạng động từ và danh từ, tên cổng là câu hỏi và mọi nhánh ra đều có
nhãn, luồng thông điệp chỉ nối giữa các pool, cặp cổng song song tách và gộp cùng loại [2].

Khả năng chạy thực tế. Sơ đồ to-be đặt `isExecutable="true"` và người làm là *user task* theo nhóm công việc của
từng làn. Nhóm đã triển khai và chạy thử trên Camunda 8.9.30 cài cục bộ bằng Docker: lần chạy ngày 01/12/2026 đi qua
74/74 phần tử và đến cả 5 kết thúc; sau khi thêm nhánh chờ kết quả chuyên sâu, lần chạy ngày 08/12/2026 hoàn tất 9 lượt
đến đủ 6 kết thúc, không có sự cố [4]. Task T50 chạy lại ngày 09 và 10/12/2026 qua REST API trên hai cụm Camunda riêng:
hai ca kiểm thử A (không chuyển chuyên sâu, kết thúc *Ra về*) và B (chuyển chuyên sâu, kết thúc *Đã thông báo kết quả
sau*) đều ở trạng thái `COMPLETED`, không có incident, với 11 user task mỗi ca. Ảnh chụp Operate của hai ca được lưu
tại `evidence/t50-camunda-operate-ca-a.png` và `evidence/t50-camunda-operate-ca-b.png` [4]. Hai ca dùng dữ liệu giả lập
để kiểm tra điều kiện rẽ nhánh, không đo thời gian thực tế. Ba bước tự động (gửi số thứ tự, báo kết quả, gửi hồ sơ bảo
lãnh) mới là task trừu tượng, chưa gọi hệ thống nào. Nhóm chưa thử form, giao diện Tasklist và phân quyền theo nhóm.

### Tài liệu tham khảo (Mục 4.3)

1. Nhóm đồ án. *Thay đổi as-is → to-be C1, C3* `analysis/to-be-changes.md`, 10/12/2026.
2. Nhóm đồ án. *Mô hình BPMN C1 to-be* `bpmn/to-be/C1-kham-ngoai-tru.bpmn`, `bpmn/png/C1-kham-ngoai-tru-to-be.png`; kiểm tra bằng `scripts/check_bpmn.py`.
3. Nhóm đồ án. *Mô hình BPMN C1 as-is* `bpmn/as-is/C1-kham-ngoai-tru.bpmn`, `bpmn/png/C1-kham-ngoai-tru.png`.
4. Nhóm đồ án. *Triển khai và chạy thử C1 to-be trên Camunda* `infra/`, mục 3 của `analysis/to-be-changes.md`, 01/12, 08/12, 09/12 và 10/12/2026; xem `infra/camunda/README.md` và `evidence/t50-camunda-operate-ca-*.png`.
