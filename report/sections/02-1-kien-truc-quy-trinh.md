## 2.1. Kiến trúc quy trình

Mục này xác định các quy trình của khu khám ngoại trú Vinmec Central Park và sắp xếp chúng thành một bức tranh tổng
thể, làm cơ sở chọn quy trình phân tích ở các chương sau. Các quy trình được phân thành ba nhóm theo Dumas và cộng sự
[1]: quy trình **quản lý** điều phối và kiểm soát hoạt động; quy trình **cốt lõi** trực tiếp tạo ra dịch vụ cho người
bệnh; quy trình **hỗ trợ** cung cấp nguồn lực cho hai nhóm còn lại. Danh sách quy trình lấy từ các mô tả của nhóm trong
thư mục `docs/processes/`, được dựng từ thông tin công khai của Vinmec và các buổi phỏng vấn. Các mô tả này chưa được
bệnh viện xác nhận.

### 2.1.1. Bức tranh tổng quan

Khu khám ngoại trú được chia thành 10 quy trình ở 3 tầng (Hình 2.1 và Bảng 2.1): 3 quy trình quản lý (M1 đến M3), 4 quy
trình cốt lõi (C1 đến C4) và 3 quy trình hỗ trợ (S1 đến S3).

![Kiến trúc quy trình 3 tầng](../../architecture/architecture.png)

Hình 2.1. Kiến trúc quy trình 3 tầng khu khám ngoại trú Vinmec Central Park

Nguồn: nhóm xây dựng từ mô tả 10 quy trình; cách chia tầng theo [1].

Hình 2.1 thể hiện các quy trình và chuỗi cốt lõi **C4 → C1**: người bệnh đặt lịch (C4), kết thúc ở bước check-in,
sau đó được khám ngoại trú (C1) và ra về. C1 là quy trình khung của lượt khám; cận lâm sàng (C2) và thanh toán, bảo
lãnh bảo hiểm (C3) là hai đoạn chi tiết của C1 nên được nối bằng mũi tên nét đứt. Người bệnh đến khám không đặt lịch
bắt đầu trực tiếp từ C1. Liên kết giữa các quy trình được trình bày ở Bảng 2.2.

Bảng 2.1. Danh sách 10 quy trình theo tầng

| Tầng | Mã | Quy trình | Vai trò trong khu khám ngoại trú |
|---|---|---|---|
| Quản lý | M1 | Lập lịch bác sĩ | Xếp lịch làm việc của bác sĩ, quyết định số bác sĩ mỗi buổi và khung giờ đặt lịch |
| Quản lý | M2 | Đánh giá KPI | Đo và đánh giá chỉ số vận hành, chất lượng dịch vụ |
| Quản lý | M3 | Quản lý sự cố y khoa | Ghi nhận, xử lý và phòng ngừa sự cố trong khám chữa bệnh |
| Cốt lõi | C4 | Đặt lịch khám | Người bệnh chọn bác sĩ, khung giờ; kết thúc ở check-in |
| Cốt lõi | C1 | Khám ngoại trú | Tiếp đón, khám, kết luận, kê đơn, hẹn tái khám |
| Cốt lõi | C2 | Cận lâm sàng | Xét nghiệm, chẩn đoán hình ảnh, thăm dò chức năng theo chỉ định hoặc theo gói khám |
| Cốt lõi | C3 | Thanh toán, bảo lãnh bảo hiểm | Thu viện phí, xử lý bảo lãnh và bảo hiểm y tế |
| Hỗ trợ | S1 | Cấp phát thuốc ngoại trú | Cấp thuốc theo đơn của lượt khám |
| Hỗ trợ | S2 | Tuyển dụng và đào tạo nhân sự y tế | Cung cấp và duy trì năng lực nhân sự |
| Hỗ trợ | S3 | Tiếp nhận, giải quyết khiếu nại | Xử lý phản hồi, khiếu nại của người bệnh |

Nguồn: mô tả quy trình trong `docs/processes/` của nhóm.

### 2.1.2. Liên kết giữa các quy trình

Bảng 2.2 tổng hợp liên kết giữa các quy trình, lấy từ mục "Liên kết với quy trình khác" trong từng mô tả.

Bảng 2.2. Liên kết giữa các quy trình

| Từ | Đến | Nội dung liên kết |
|---|---|---|
| M1 | C4 | Lịch làm việc của bác sĩ là khung giờ có thể đặt; đổi lịch bác sĩ kích hoạt việc liên hệ đổi lịch hẹn |
| M1 | C1 | Số bác sĩ mỗi buổi quyết định thời gian chờ khám |
| C4 | C1 | C4 kết thúc ở check-in và định danh người bệnh; C1 bắt đầu từ đó |
| C4 | C3 | Mô tả C3 ghi nhận người bệnh có thể hỏi thông tin bảo hiểm trước khi đến; chưa có nguồn công khai xác nhận |
| C1 | C2 | Bác sĩ chỉ định cận lâm sàng và nhận lại kết quả để đọc |
| C1, C2 | C3 | Khai báo hình thức chi trả, thanh toán chỉ định, thanh toán cuối lượt khám |
| C1 | S1 | Đơn thuốc của lượt khám là sự kiện bắt đầu cấp phát thuốc |
| C1, C2, S1 | M3 | Nơi có thể phát sinh sự cố: nhầm người bệnh, nhầm mẫu, nhầm thuốc |
| C3 | S3 | Tranh chấp bảo lãnh hoặc chi phí dẫn tới khiếu nại |
| M3 | S3 | Khiếu nại có thể là nguồn phát hiện sự cố; sự cố có thể dẫn tới khiếu nại |
| M3 | S2 | Đào tạo lại là biện pháp khắc phục sự cố |
| C1 đến C4, S1, S3, M1, M3 | M2 | Cung cấp dữ liệu cho chỉ số: thời gian chờ, tỉ lệ không đến, tỉ lệ từ chối bảo lãnh, số sự cố |

Nguồn: mô tả quy trình trong `docs/processes/` của nhóm.

### 2.1.3. Quy trình được chọn để phân tích

**C1 Khám ngoại trú** là trục của khu khám: C4 dẫn vào C1, C2 và C3 nằm trong C1, S1 nhận đơn thuốc từ C1, và các
quy trình quản lý lấy dữ liệu từ C1. Do đó các chương sau tập trung phân tích và cải tiến C1 cùng hai đoạn chi tiết
của nó là C2 (Mục 3.4) và C3 (Mục 3.5). Các quy trình còn lại chỉ được mô tả, không phân tích định lượng.

## Tài liệu tham khảo (Mục 2.1)

Tiếng Anh

[1] M. Dumas, M. La Rosa, J. Mendling, and H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed. Berlin,
  Germany: Springer, 2018, ch. 2.
