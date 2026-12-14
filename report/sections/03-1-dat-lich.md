## 3.1. Quy trình đặt lịch hẹn và đăng ký khám (C4)

> Người viết: Huỳnh Duy Phúc (26410092). Số Bảng, Hình và số tài liệu tham khảo [n] sẽ được đánh lại khi ghép vào
> `report.docx`. Phần check-in, mở hồ sơ, định danh tại quầy trình bày ở Mục 3.2; mục này chỉ nói phần trước đó.

### 3.1.1. Mô tả quy trình

Phạm vi. Từ lúc người bệnh có nhu cầu khám đến khi check-in tại Quầy tiếp đón vào ngày hẹn (chuyển sang C1), gồm cả
đổi lịch, đến muộn và không đến. Không gồm đặt lịch tiêm chủng và mua gói khám sức khỏe [1].

Các bên tham gia.

**Bảng 3.1. Các bên tham gia quy trình đặt lịch hẹn**

| Bên tham gia | Vai trò trong quy trình |
|---|---|
| Người bệnh, người nhà | Chọn kênh; chọn cơ sở, chuyên khoa hoặc bác sĩ, ngày và khung giờ; đến khám hoặc báo đổi lịch [2][3] |
| Tổng đài đặt hẹn, CSKH | Nhận cuộc gọi, đặt hẹn chuyên khoa, bố trí lịch khác khi người bệnh báo không đến được [2]; gọi lại người gửi form tư vấn [2] |
| Hệ thống đặt lịch (online.vinmec.com, ứng dụng MyVinmec) | Hiển thị khung giờ còn trống, ghi nhận lịch hẹn, báo đặt thành công, nhắc lịch [3][4] |
| Quầy tiếp đón | Check-in theo lịch hẹn hoặc mã đăng ký; thông tin đặt online đã có sẵn trên hệ thống [5] |
| Bác sĩ, khoa khám bệnh | Lịch làm việc của bác sĩ là đầu vào cho khung giờ trống (quy trình M1) [1] |

Khách hàng và giá trị. Khách hàng chính là người bệnh: giá trị là được hẹn đúng chuyên khoa, đúng bác sĩ, đúng giờ và
ít phải chờ khi đến. Khách hàng nội bộ là khoa khám bệnh, nhận danh sách lịch hẹn để phân bổ bác sĩ [1].

Các bước (theo mô tả C4 [1]):

1. Người bệnh chọn **kênh**: tổng đài của bệnh viện (Central Park: 028 3622 1166), website online.vinmec.com, ứng dụng
   MyVinmec, form tư vấn trên vinmec.com (chỉ là yêu cầu được gọi lại) [2]; hoặc đến thẳng không hẹn (chưa có nguồn).
2. Kênh website: chọn cơ sở, chọn chuyên khoa hoặc bác sĩ, chọn ngày và khung giờ còn trống, xác nhận thông tin [3].
3. Kênh ứng dụng: lần đầu phải tạo tài khoản bằng email hoặc số điện thoại; người đã từng khám kết nối hồ sơ bằng mã y
   tế [6]; sau đó đặt, quản lý và theo dõi lịch hẹn trong ứng dụng [4].
4. Kênh tổng đài: tổng đài viên đặt hẹn khám chuyên khoa [2]. Kênh form tư vấn: Vinmec liên hệ lại "trong thời gian sớm
   nhất", không nêu thời hạn [2].
5. Không còn khung giờ phù hợp thì người bệnh chọn ngày, giờ hoặc bác sĩ khác (chưa có nguồn).
6. Hệ thống báo đặt lịch thành công [3]; ứng dụng nhắc lịch trước ngày khám [4]. Hình thức xác nhận (tin nhắn, cuộc gọi,
   email) chưa có nguồn.
7. Không đến được thì báo tổng đài để được bố trí lịch khác [2].
8. Ngày khám: đến sớm 10–15 phút, mang giấy tờ tùy thân và kết quả khám trước nếu có [3][5]; check-in tại Quầy tiếp
   đón (Mục 3.2). Đến muộn có thể phải chờ để được sắp xếp lại [2]; không đến, không báo thì lịch bị bỏ (chưa có nguồn).

Vinmec Central Park từ chối trả lời các câu hỏi về tổng đài và đặt lịch. Các bước ghi "chưa có nguồn" ở trên dùng giả định thống nhất
của nhóm (T25-01 đến T25-07 ở biên bản PV-TN-01 [7]), không phải lời của nhân viên Vinmec.

### 3.1.2. Phân tích quy trình

C4 không có sơ đồ BPMN riêng: nhóm vẽ 6 sơ đồ as-is, và phần cuối của C4 (check-in theo lịch hẹn hoặc lấy số, đăng
ký tại quầy) nằm ở đầu sơ đồ C1 as-is (Mục 3.2). Mô tả C4 dự kiến 9 cổng điều kiện, trong đó cổng chọn kênh có 5
nhánh [1].

Nhận xét về cấu trúc:

- **Bốn kênh vào, một điểm ra.** Đặt qua kênh nào thì ngày khám người bệnh vẫn phải qua quầy check-in (Mục 3.2). Kênh
  trực tuyến chỉ rút ngắn phần trước ngày khám.
- **Kênh form tư vấn không kết thúc bằng lịch hẹn**: người bệnh chờ được gọi lại, không biết bao lâu, và chưa có nguồn
  nói cuộc gọi đó có đặt lịch luôn không [2].
- **Kênh trực tuyến được dùng nhiều nhất** trong 11 phản hồi khảo sát: 7 người đặt qua ứng dụng hoặc website, 2 qua
  tổng đài, 1 qua nhân viên Vingroup, 1 không hẹn trước (câu C4) [8]. Câu C3 lại có 5/11 người chọn "đến trực tiếp, không
  hẹn"; hai câu không khớp nhau trên cùng mẫu, nên nhóm chỉ dùng số này để thấy kênh trực tuyến phổ biến, không dùng làm tỉ lệ.
- **No-show là việc chỉ C4 thấy được**: event log chỉ ghi người đã đến, nên tỉ lệ người hẹn mà không đến phải lấy từ
  hệ thống đặt lịch. Điều dưỡng PV-ĐD-01 ước 5–10% (nhớ lại, độ tin cậy thấp) [9].

### 3.1.3. Phân tích định tính

#### 3.1.3.1. Phân tích giá trị gia tăng

Phân loại theo cùng tiêu chí với phân tích C1, C3 của nhóm [10]: VA là bước người bệnh nhận giá trị trực tiếp, BVA là
bước bệnh viện cần (định danh, pháp lý, thu tiền, xếp lịch), NVA là chờ và làm lại. Phân tích của nhóm (T42) chưa có
bảng cho C4, nên bảng dưới đây do mục này lập.

**Bảng 3.2. Phân tích giá trị gia tăng đặt lịch hẹn và đăng ký khám**

| # | Công việc | Người làm | Loại | Lý do |
|---|---|---|---|---|
| 1 | Tạo tài khoản MyVinmec (lần đầu) | Người bệnh | BVA | Hệ thống cần định danh người đặt; người bệnh chưa nhận gì |
| 2 | Chọn cơ sở, chuyên khoa hoặc bác sĩ, ngày và khung giờ | Người bệnh | VA | Người bệnh có được giờ khám và bác sĩ mình chọn, là lý do họ đặt lịch |
| 3 | Đặt hẹn qua tổng đài | Tổng đài, người bệnh | VA | Như bước 2, qua người trung gian |
| 4 | Xác nhận thông tin đặt lịch | Người bệnh | BVA | Kiểm tra cho đúng, không tạo giá trị mới |
| 5 | Gửi form tư vấn rồi chờ được gọi lại | Người bệnh, CSKH | BVA (gửi) / NVA (chờ) | Chờ không có thời hạn, chưa có lịch hẹn [2] |
| 6 | Báo đặt thành công, nhắc lịch | Hệ thống | BVA | Giảm quên hẹn; với người bệnh là thông tin, không phải dịch vụ |
| 7 | Báo đổi lịch, đặt lại | Người bệnh, tổng đài | BVA | Cần khi người bệnh bận; lặp lại bước 2–4 |
| 8 | Đến muộn, chờ được sắp xếp lại | Người bệnh | NVA | Chờ, không tạo giá trị [2] |

Tóm tắt: VA 2/8, BVA 5/8, NVA 1/8 (cộng phần chờ ở bước 5). Phần tạo giá trị của C4 là có được lịch hẹn phù hợp; phần
còn lại là thủ tục và chờ.

#### 3.1.3.2. Phân tích lãng phí

**Bảng 3.3. Phân tích lãng phí đặt lịch hẹn và đăng ký khám**

| Nhóm | Mô tả | Bằng chứng | Khắc phục đề xuất |
|---|---|---|---|
| Hold | Chờ gọi lại sau khi gửi form tư vấn, không biết thời hạn | Trang Vinmec chỉ ghi "trong thời gian sớm nhất" [2]; thời hạn thật chưa có nguồn | Báo khung giờ gọi lại ngay khi gửi form; cho đặt lịch thẳng trong form |
| Hold | Chờ ở khâu đăng ký, check-in dù đã đặt lịch | 4/11 người trả lời khảo sát chờ đăng ký từ 11 phút trở lên (câu C7) [8]; Pareto thời gian chờ tối thiểu xếp "Đăng ký" thứ 3, 13,9% [11] | Check-in bằng QR cho người đã khai hồ sơ (TB-01, Mục 4.2) |
| Overdo | Người đã đặt và khai hồ sơ trên ứng dụng vẫn phải qua quầy check-in | BN-01 đặt lịch trên ứng dụng, đến quầy chỉ để xác nhận [12]; mô hình C1 as-is (Mục 3.2) | TB-01 |
| Hold (nguồn lực) | Khung giờ của người hẹn mà không đến bị bỏ trống | Điều dưỡng ước 5–10% người hẹn không đến [9]; chưa có số đo, dashboard để ô no-show là "Chưa có dữ liệu" | Nhắc lịch, cho hủy dễ trên ứng dụng để mở lại khung giờ (đề xuất của mục này, chưa có trong to-be) |

Theo câu C14, "Đặt lịch / đăng ký" là bước được chọn nhiều nhất khi hỏi người bệnh phải chờ ở đâu (7/29 lượt chọn),
nhưng thời gian chờ ở bước này ngắn hơn chờ khám và chờ kết quả [11]. Mẫu 11 phản hồi chỉ cho thấy hướng ưu tiên.

### 3.1.4. Phân tích định lượng

#### 3.1.4.1. Thời gian

Event log của nhóm bắt đầu từ lúc tiếp đón, nên không có thời gian của phần đặt lịch trước ngày khám (tạo tài khoản,
chọn giờ, gọi tổng đài). Số liệu duy nhất là thời gian chờ đăng ký mà người bệnh tự chọn trong khảo sát.

**Bảng 3.4. Thời gian chờ đăng ký (khảo sát, n = 11, câu C7)**

| Khoảng chờ | Số người |
|---|---|
| Dưới 5 phút | 4 |
| 5–10 phút | 3 |
| 11–20 phút | 3 |
| Trên 45 phút | 1 |

Nguồn: `interviews/survey/Data_real.md` [8]. Đây là khoảng do người trả lời nhớ lại, không phải số đo; thời gian thao tác
tại quầy (mô phỏng, trung bình 7,0 phút) ở Mục 3.2.

#### 3.1.4.2. Chi phí

Chưa tính được chi phí nhân công của C4: bảng đơn giá của nhóm không có vai trò tổng đài viên, CSKH, và không có số phút
họ làm việc cho mỗi lịch hẹn [13]. Chi phí của lễ tân khi check-in, mở hồ sơ (4.232 đồng/lượt, thời gian mô phỏng) đã
tính ở Mục 3.2. Kênh trực tuyến không tốn thời gian nhân viên cho bước đặt lịch, nên chuyển người bệnh sang kênh này giảm
tải cho tổng đài; mức giảm chưa đo được.

### Tài liệu tham khảo (Mục 3.1)

1. Nhóm đồ án. *Mô tả quy trình C4 Đặt lịch khám* `docs/processes/C4-dat-lich.md`.
2. Vinmec. *Hướng dẫn đặt lịch khám tại Vinmec* (cập nhật 17/08/2026), truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-dat-lich-kham-tai-vinmec-vi
3. Vinmec. *Hướng dẫn đặt lịch khám Vinmec trên website Online Vinmec* (cập nhật 28/10/2026), truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-dat-lich-kham-vinmec-tren-website-online-vinmec
4. Vinmec. *MyVinmec: Ứng dụng điện thoại giúp quản lý trọn vẹn sức khỏe cá nhân và gia đình* (cập nhật 22/07/2024),
   truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/my-vinmec-ung-dung-dien-thoai-giup-quan-ly-tron-ven-suc-khoe-ca-nhan-va-gia-dinh-vi
5. Vinmec. *Hướng dẫn sử dụng dịch vụ Vinmec sau khi đăng ký online* (cập nhật 28/10/2026), truy cập 17/11/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-su-dung-dich-vu-vinmec-sau-khi-dang-ky-online
6. Vinmec. *Hướng dẫn theo dõi kết quả Khám sức khỏe tổng quát tại ứng dụng MyVinmec* (cập nhật 02/11/2026), truy cập
   08/12/2026.
   https://www.vinmec.com/vie/bai-viet/huong-dan-theo-doi-ket-qua-kham-suc-khoe-tong-quat-tai-ung-dung-myvinmec-vi
7. Nhóm đồ án. *Biên bản giả định thu ngân, bảo hiểm, tổng đài PV-TN-01* (không phải phỏng vấn)
   `interviews/notes/2026-12-08-thu-ngan-bao-hiem-01.md`, 08/12/2026.
8. Nhóm đồ án. *Dữ liệu khảo sát người bệnh (Google Form), 11 phản hồi*, đọc ngày 01/12/2026, `interviews/survey/Data_real.md`.
9. Nhóm đồ án. *Biên bản phỏng vấn điều dưỡng PV-ĐD-01* `interviews/notes/2026-12-03-dieu-duong-01.md`, 03/12/2026.
10. Nhóm đồ án. *Phân tích VA/BVA/NVA và lãng phí C1, C3* `analysis/qualitative.md`.
11. Nhóm đồ án. *Fishbone và Pareto cho C1* `analysis/fishbone-pareto.md`, 09/12/2026.
12. Nhóm đồ án. *Biên bản phỏng vấn người bệnh BN-01* `interviews/notes/2026-11-27-nguoi-benh-01.md`, 27/11/2026.
13. Nhóm đồ án. *Đơn giá nhân công từ tin tuyển dụng* `data/cost_rates.csv`, truy cập 04/12/2026.
