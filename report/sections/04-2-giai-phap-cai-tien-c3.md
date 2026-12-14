## 4.2 (tiếp). Đề xuất giải pháp cải tiến (C3 Thanh toán, bảo lãnh bảo hiểm)

> Người viết: Huỳnh Duy Phúc (26410092). Phần C1 (TB-01 đến TB-08) do Nguyễn Thị Cẩm Tố viết. Bốn giải pháp dưới đây
> lấy từ bảng thay đổi C3 của nhóm (T45) [1]. Số Bảng và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép.

C3 to-be dùng lại ba giải pháp của C1, áp vào phần thanh toán, và thêm bốn giải pháp riêng [1]:

- **TB-03** (thanh toán qua app hoặc QR): tạm ứng, đóng thêm tạm ứng và thanh toán viện phí do người bệnh tự trả trên
  app hoặc QR, không xếp hàng ở thu ngân. Tạm ứng vẫn đóng ngay sau check-in như hiện trạng (giả định T25-20 [2]).
- **TB-07** (gửi hồ sơ bảo lãnh tự động): hệ thống gửi hồ sơ khi khám xong; thu ngân chỉ xác nhận kết quả.
- **TB-08** (soạn thuốc song song): nhà thuốc soạn thuốc trong lúc tính tiền và chờ bảo lãnh, thanh toán xong thì phát.

**Bảng 4.4. Giải pháp cải tiến riêng của C3**

| Mã | Giải pháp | Nhóm | Heuristic | Lãng phí xử lý | Bằng chứng | Đánh đổi, giả định cần xác minh |
|---|---|---|---|---|---|---|
| TB-09 | Kiểm tra giấy tờ BHYT, giờ khám BHYT, nơi đăng ký ban đầu, giấy chuyển tuyến **lúc đăng ký**, do quầy tiếp đón làm; sau khám người bệnh chỉ trả phần tự chịu. Bỏ bước thu toàn bộ rồi nhận lại phần BHYT | Quy trình | H4 sắp xếp lại; H1 loại bỏ | Overdo (thu rồi trả lại); Move (thêm quầy bảo hiểm) | Bước nhận lại phần BHYT là NVA [3]; BN-03 kể thủ tục mất khoảng 10 phút vì tách khoản BHYT [4]; giả định T25-06: bảo hiểm được khai và kiểm tra lúc check-in [2] | Hướng dẫn của Vinmec ghi trả toàn bộ rồi nhận lại phần BHYT [5], còn BN-03 kể thu ngân tách khoản ngay khi thu [4]; chưa xác minh Central Park làm cách nào. Central Park có khám BHYT hay không vẫn là giả định T25-09 [2] |
| TB-10 | Gộp bốn bước thu cuối lượt (mỗi hình thức chi trả một bước) thành **một** cổng *Số đã đóng so với số phải trả?* và **một** bước *Thanh toán viện phí qua app hoặc QR* | Quy trình, công nghệ | H2 kết hợp nhiệm vụ; H9 tự động hóa | Overdo (thu tiền nhiều lần); Hold (hàng đợi thu ngân) | BN-01 xếp hàng 5 phút, BN-03 khoảng 10 phút [4]; 2/11 người trả lời khảo sát chờ thanh toán trên 20 phút [6] | Người trả tiền mặt vẫn cần quầy. Thanh toán chỉ định giữa lượt (TB-03 của C1) vẫn giữ |
| TB-11 | Hệ thống **hoàn tạm ứng tự động** về tài khoản đã trả, thay cho thu ngân tính lại và hoàn tại quầy (giả định T25-15 [2]) | Công nghệ | H9 tự động hóa | Overdo (thu rồi trả lại); Move | Bước hoàn tạm ứng là NVA [3]; BN-01 kể tạm ứng được hoàn sau khi bảo hiểm đồng ý [4] | Vẫn còn thu rồi trả lại vì tạm ứng được giữ. Chưa có lời kể về thời gian chờ hoàn tiền, nên lợi ích chưa đo được |
| TB-12 | **Bảng kê, biên lai điện tử**, người bệnh ký xác nhận một lần trên app (kể cả bản thanh toán bảo hiểm nếu dùng bảo hiểm tư nhân) | Công nghệ | H9 tự động hóa | Move (ký giấy nhiều bản) | Trang Vinmec yêu cầu ký 2 bảng kê và 1 biên lai ở mỗi bước thanh toán [7] | Chưa xác minh bảng kê BHYT và hồ sơ bồi thường của công ty bảo hiểm có nhận chữ ký điện tử. Chưa có lời kể nào phàn nàn về việc ký giấy |

Nguồn: bảng thay đổi C3 của nhóm, Bảng 3 trong `analysis/to-be-changes.md` [1].

**Giữ nguyên trong C3:** xuất trình giấy tờ, mở hồ sơ, phiếu đăng ký khách mới, kiểm tra bảo lãnh trực tiếp, đơn yêu cầu
bồi thường, cổng *Chi phí chỉ định vượt mức đã tạm ứng?* và bước đóng thêm tạm ứng (chỉ đổi sang app hoặc QR, giả định
T25-14 [2]), lựa chọn chờ hay không chờ bảo lãnh, ký thư bảo lãnh, xử lý khi bị từ chối, tự nộp hồ sơ bồi thường. **Không
áp dụng** việc xin bảo lãnh ngay trong lúc khám: hướng dẫn của Vinmec ghi chỉ gửi khi đã khám xong và đủ hồ sơ [8].

Xếp theo ba nhóm như phần C1:

- **Quy trình**: TB-09 đổi thứ tự (kiểm tra BHYT lên trước khi khám) và bỏ một lần thu rồi trả lại. Đây là thay đổi lớn
  nhất về cấu trúc, nhưng phụ thuộc vào việc Central Park thật sự trả phần BHYT sau hay tách khoản ngay.
- **Công nghệ**: TB-10, TB-11, TB-12 cùng dựa trên ứng dụng My Vinmec và hệ thống HIS. Vinmec đã có My Vinmec cho đặt lịch;
  việc ứng dụng thanh toán, hoàn tiền và ký chứng từ được hay không chưa có nguồn.
- **Nguồn lực**: không có giải pháp riêng. Gộp thu tiền giảm tải cho thu ngân, nhưng chỉ khoảng 3.900 đồng nhân công mỗi
  lượt [9]; lợi ích chính là số lần người bệnh đến quầy.

### Tài liệu tham khảo (Mục 4.2, phần C3)

1. Nhóm đồ án. *Thay đổi as-is → to-be C1, C3* `analysis/to-be-changes.md`, mục 4, 10/12/2026.
2. Nhóm đồ án. *Biên bản giả định thu ngân, bảo hiểm, tổng đài PV-TN-01* (không phải phỏng vấn)
   `interviews/notes/2026-12-08-thu-ngan-bao-hiem-01.md`, 08/12/2026.
3. Nhóm đồ án. *Phân tích VA/BVA/NVA và lãng phí C1, C3* `analysis/qualitative.md`, Bảng 4 và Bảng 6.
4. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01, BN-02, BN-03* `interviews/notes/`, 27–28/11/2026.
5. Vinmec. *Hướng dẫn dành cho khách hàng có Bảo hiểm Y tế* (cập nhật 17/10/2025), truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-danh-cho-khach-hang-thanh-toan-khi-co-bao-hiem-y-te-vi
6. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026, `interviews/survey/Data_real.md`.
7. Vinmec. *Quy trình khám chữa bệnh tại Vinmec* (cập nhật 19/10/2026), truy cập 20/11/2026.
   https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
8. Vinmec. *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec* (cập nhật 09/05/2026), truy cập 27/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
9. Nhóm đồ án. *Định lượng chi phí nhân công mỗi lượt khám* `analysis/T48-chi-phi.md`.
