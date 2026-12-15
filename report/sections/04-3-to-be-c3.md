## 4.3 (tiếp). Mô hình hóa quy trình sau cải tiến (TO-BE) của C3

> Người viết: Huỳnh Duy Phúc (26410092). To-be của C1 do Nguyễn Thị Cẩm Tố viết. Mô hình C3 to-be do nhóm dựng ở T45
> (PR #114). Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép.

Mô hình to-be của C3 áp dụng TB-03, TB-07, TB-08 của C1 và bốn thay đổi riêng TB-09 đến TB-12 (Bảng 4.4) lên mô hình
as-is (Mục 3.5) [1].

![Mô hình BPMN C3 to-be](../../bpmn/png/C3-thanh-toan-bao-hiem-to-be.png)

Hình 4.2. Mô hình BPMN quy trình thanh toán viện phí và bảo lãnh bảo hiểm sau cải tiến (C3 to-be)

**Bảng 4.5. So sánh cấu trúc mô hình C3 as-is và to-be**

| Chỉ tiêu | As-is | To-be |
|---|---|---|
| Số công việc | 23 | 22 (bỏ 6, thêm 5, đổi cách làm 5) |
| Số cổng XOR tách | 14 | 15 |
| Số cặp cổng song song (tách và gộp) | 1 | 2 |
| Số kết thúc | 2 | 2 |
| Số luồng thông điệp | 4 | 4 |
| Số làn | 6 | 7 (thêm làn *Hệ thống My Vinmec / HIS*) |
| Bước thu rồi trả lại | 2 (hoàn tạm ứng; hoàn phần BHYT) | 1 (hoàn tạm ứng, tự động) |
| Bước thu tiền cuối lượt | 4 (mỗi hình thức chi trả một bước) | 1 (thanh toán qua app hoặc QR) |

Nguồn: kiểm tra bằng `scripts/check_bpmn.py` và đếm trực tiếp trên hai file BPMN [2][3]; số bỏ, thêm, đổi theo bảng
thay đổi C3 [1].

Những điểm khác biệt chính:

- **Đăng ký**: kiểm tra giấy tờ BHYT và ba cổng điều kiện BHYT chuyển lên lúc đăng ký, ở làn Quầy tiếp đón (TB-09).
- **Tạm ứng**: người bệnh *Đóng tạm ứng qua app hoặc QR* và *Đóng thêm tạm ứng qua app hoặc QR* khi chỉ định vượt mức
  đã tạm ứng (TB-03).
- **Bảo lãnh**: làn hệ thống *Gửi hồ sơ bảo lãnh tự động* khi khám xong; thu ngân *Xác nhận kết quả bảo lãnh* (TB-07).
- **Tính tiền**: cặp song song *Soạn thuốc theo đơn* ∥ tính tiền và bảo lãnh (TB-08); sau đó một cổng *Số đã đóng so với
  số phải trả?* cho mọi hình thức: còn thiếu thì *Thanh toán viện phí qua app hoặc QR*, dư thì *Hoàn tạm ứng tự động về
  tài khoản đã trả* (TB-10, TB-11).
- **Kết thúc**: *Lập bảng kê, biên lai điện tử*, người bệnh *Ký xác nhận chứng từ điện tử* song song với *Phát thuốc đã
  soạn* (TB-12, TB-08).

Mô hình qua kiểm tra của nhóm: `scripts/check_bpmn.py` không cảnh báo, `scripts/lint_bpmn_ky_hieu.py` không có điểm cần
xem; tên cổng là câu hỏi, mọi nhánh ra có nhãn, luồng thông điệp chỉ nối giữa các pool [1][2]. Sơ đồ đặt
`isExecutable="false"`: chỉ C1 to-be được triển khai thử trên Camunda (Mục 4.3, phần C1).

Giới hạn. C3 to-be **chưa được mô phỏng riêng**; mô phỏng SimPy của nhóm chỉ chạy C1. Hai thay đổi dùng chung với C1
(TB-07, TB-08) có số ở phần so sánh C1: chờ bảo lãnh của lượt bảo hiểm tư nhân giảm từ 30,40 xuống 22,67 phút, số lần
trả tiền tại quầy mỗi lượt giảm từ 1,77 xuống 0,70 (số mô phỏng) [4]. Bốn thay đổi riêng của C3 là giả thuyết, cần
Vinmec xác nhận cách thu phần BHYT và việc dùng chữ ký điện tử trên bảng kê.

### Tài liệu tham khảo (Mục 4.3, phần C3)

1. Nhóm đồ án. *Thay đổi as-is → to-be C1, C3* `analysis/to-be-changes.md`, mục 4, 10/12/2026.
2. Nhóm đồ án. *Mô hình BPMN C3 to-be* `bpmn/to-be/C3-thanh-toan-bao-hiem.bpmn`, `bpmn/png/C3-thanh-toan-bao-hiem-to-be.png`.
3. Nhóm đồ án. *Mô hình BPMN C3 as-is* `bpmn/as-is/C3-thanh-toan-bao-hiem.bpmn`, `bpmn/png/C3-thanh-toan-bao-hiem.png`.
4. Nhóm đồ án. *Mô phỏng SimPy C1 as-is và to-be* `simulation/README.md`, `simulation/output/t49-tong-hop-as-is-vs-to-be.csv`.
