# Dữ liệu khảo sát MÔ PHỎNG

> **DỮ LIỆU MÔ PHỎNG.** 30 dòng dưới đây **không phải** phản hồi của người bệnh thật. Cách tạo: dựng sẵn theo 5 nhóm
> người bệnh giả định để thử cách tổng hợp và vẽ các nhánh as-is trong lúc form chưa có phản hồi (sheet "Tổng hợp" của file
> nguồn cũng ghi đây là dữ liệu giả định). Người tạo: Qua Tú Phương (26410095), tự tạo toàn bộ 30 dòng. ID dùng tiền tố MP-.
> Dữ liệu thật tách riêng ở `Data_real.md`, không trộn với file này.
> Nhãn đáp án đã thống nhất theo form (dấu `–`, ví dụ `31–45 phút`); mục chờ kết quả "11–20 phút" ở C8/C9 đã sửa thành "10–20 phút" cho đúng form.

## Dữ liệu

Bảng 1. Dữ liệu mô phỏng (đã bỏ cột nhóm người bệnh giả định, thuộc T28)

| ID | Chấp thuận | C1 Vai trò | C2 Số lần khám | C3 Hình thức đến | C4 Kênh đặt lịch | C5 Thanh toán | C6 Đã trải qua | C7 Đăng ký | C8 Chờ vào khám | C9 Chờ kết quả CLS | C10 Chờ thanh toán | C11 Chờ nhận thuốc | C12 Tổng thời gian | C13 Số lần chờ | C14 Điểm phải chờ | C15.1 Được báo thời gian chờ | C15.2 Khai thông tin 1 lần | C15.3 Biển chỉ dẫn | C15.4 Hướng dẫn sang CLS | C15.5 Biết chi phí trước | C15.6 Hiểu thuốc, tái khám | C16.1 HL đặt lịch/đăng ký | C16.2 HL thời gian chờ | C16.3 HL thái độ NV | C16.4 HL thanh toán | C16.5 HL nhận thuốc | C16.6 HL chung tổng thời gian | C17 Bước tốn thời gian nhất | C18 Khó khăn | C19 Muốn thay đổi | C20 NPS (0-10) | C21 Quay lại | Nhánh as-is |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MP-01 | Đồng ý | Người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...) | 5–10 phút | 31–45 phút | 31–45 phút | 21–30 phút | Không nhận thuốc tại Vinmec | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 1 | 2 | 3 | 4 | 2 | 3 | 3 | 2 | 5 | 3 | Không áp dụng | 1 | Thanh toán / bảo lãnh bảo hiểm; Đo sinh hiệu, chờ vào phòng khám | Phải ra quầy thanh toán hai lần, lần sau chờ bảo lãnh khá lâu | Thanh toán một lần cuối buổi thay vì hai lần | 6 | Chưa chắc | TH18; TH19; TH23 |
| MP-02 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | Dưới 10 phút | 31–45 phút | 21–30 phút | Dưới 5 phút | Từ 2 đến dưới 3 giờ | 5–6 lần | Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 3 | 2 | 3 | 5 | 3 | 5 | 3 | 2 | 3 | 2 | 4 | 1 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Chờ công ty bảo hiểm duyệt bảo lãnh gần 40 phút | Báo trạng thái bảo lãnh qua app hoặc tin nhắn | 9 | Chắc chắn sẽ quay lại | TH18; TH19 |
| MP-03 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 10–20 phút | 31–45 phút | 21–30 phút | Dưới 5 phút | Từ 2 đến dưới 3 giờ | 5–6 lần | Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 3 | 3 | 5 | 2 | 4 | 3 | 2 | 4 | 1 | 4 | 1 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Đã đặt lịch trên app nhưng ở quầy vẫn phải khai lại thông tin | Không phải khai lại thông tin đã nhập trên app | 8 | Có thể | TH18; TH19 |
| MP-04 | Đồng ý | Người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 21–30 phút | 31–45 phút | 21–30 phút | 5–10 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 2 | 3 | 3 | 4 | 2 | 4 | 3 | 1 | 3 | 2 | 3 | 2 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Không biết bảo lãnh đã duyệt chưa, phải hỏi lại quầy mấy lần | Xác nhận lịch ngay trên app, không chờ tổng đài gọi | 8 | Có thể | TH18; TH19 |
| MP-05 | Đồng ý | Người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 10–20 phút | Không có chỉ định cận lâm sàng | 21–30 phút | 5–10 phút | Từ 1 đến dưới 2 giờ | 3–4 lần | Chờ vào phòng khám; Thanh toán / bảo lãnh; Nhận thuốc | 4 | 1 | 4 | Không áp dụng | 5 | 3 | 4 | 2 | 3 | 3 | 4 | 3 | Thanh toán / bảo lãnh bảo hiểm | Chờ tổng đài gọi xác nhận lịch, có lúc không thấy gọi | Cho thanh toán trên app để khỏi xếp hàng | 9 | Chắc chắn sẽ quay lại | TH17; TH19 |
| MP-06 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Tổng đài | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 10–20 phút | 21–30 phút | 21–30 phút | Dưới 5 phút | Từ 1 đến dưới 2 giờ | 5–6 lần | Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 1 | 3 | 4 | 3 | 5 | 4 | 1 | 3 | 1 | 5 | 3 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Phải ra quầy thanh toán hai lần, lần sau chờ bảo lãnh khá lâu | Thanh toán một lần cuối buổi thay vì hai lần | 7 | Có thể | TH18; TH19 |
| MP-07 | Đồng ý | Người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Tổng đài | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm | 11–20 phút | 21–30 phút | 21–30 phút | 21–30 phút | Không nhận thuốc tại Vinmec | Từ 2 đến dưới 3 giờ | 5–6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Xét nghiệm; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 2 | 4 | 4 | 2 | 3 | 3 | 2 | 4 | 2 | Không áp dụng | 3 | Thanh toán / bảo lãnh bảo hiểm; Đo sinh hiệu, chờ vào phòng khám | Chờ công ty bảo hiểm duyệt bảo lãnh gần 40 phút | Báo trạng thái bảo lãnh qua app hoặc tin nhắn | 9 | Chắc chắn sẽ quay lại | TH18; TH19; TH23 |
| MP-08 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Ứng dụng / website; Tổng đài | Bảo hiểm, thanh toán trước rồi yêu cầu hoàn | Khám bác sĩ; Xét nghiệm | 11–20 phút | 10–20 phút | 31–45 phút | 31–45 phút | Không nhận thuốc tại Vinmec | Từ 2 đến dưới 3 giờ | 5–6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Xét nghiệm; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 2 | 4 | 4 | 3 | 5 | 2 | 3 | 5 | 3 | Không áp dụng | 1 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Đã đặt lịch trên app nhưng ở quầy vẫn phải khai lại thông tin | Không phải khai lại thông tin đã nhập trên app | 6 | Chưa chắc | TH18; TH23 |
| MP-09 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Ứng dụng / website; Tổng đài | Bảo hiểm, thanh toán trước rồi yêu cầu hoàn | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 11–20 phút | 10–20 phút | 31–45 phút | 11–20 phút | Dưới 5 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 1 | 4 | 4 | 3 | 4 | 2 | 2 | 4 | 3 | 4 | 2 | Xét nghiệm / chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả | Không biết bảo lãnh đã duyệt chưa, phải hỏi lại quầy mấy lần | Xác nhận lịch ngay trên app, không chờ tổng đài gọi | 8 | Có thể | TH18 |
| MP-10 | Đồng ý | Người bệnh | Lần đầu | Không hẹn (đến trực tiếp) |   | Tự thanh toán | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 5–10 phút | 21–30 phút | 21–30 phút | 5–10 phút | Dưới 5 phút | Từ 1 đến dưới 2 giờ | 5–6 lần | Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 2 | 3 | 4 | 2 | 4 | 2 | 2 | 4 | 4 | 3 | 2 | Đo sinh hiệu, chờ vào phòng khám; Xét nghiệm / chẩn đoán hình ảnh | Điền phiếu đăng ký và chờ mở hồ sơ mất nhiều thời gian | Cho điền thông tin trước trên điện thoại | 8 | Có thể | TH18 |
| MP-11 | Đồng ý | Người bệnh | Lần đầu | Không hẹn (đến trực tiếp) |   | Tự thanh toán | Khám bác sĩ; Nhận thuốc tại nhà thuốc Vinmec | 21–30 phút | 31–45 phút | Không có chỉ định cận lâm sàng | 11–20 phút | Dưới 5 phút | Từ 1 đến dưới 2 giờ | 3–4 lần | Đặt lịch / đăng ký; Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Thanh toán / bảo lãnh | 3 | 2 | 5 | Không áp dụng | 1 | 5 | 3 | 3 | 3 | 4 | 4 | 3 | Đo sinh hiệu, chờ vào phòng khám; Đặt lịch / đăng ký | Không biết khám xong phải đi quầy nào để thanh toán | Có màn hình báo số thứ tự và thời gian chờ | 10 | Chắc chắn sẽ quay lại | TH17 |
| MP-12 | Đồng ý | Người bệnh | Lần đầu | Không hẹn (đến trực tiếp) |   | Tự thanh toán | Khám bác sĩ; Xét nghiệm | 11–20 phút | Trên 60 phút | 21–30 phút | 5–10 phút | Không nhận thuốc tại Vinmec | Từ 2 đến dưới 3 giờ | Trên 6 lần | Đặt lịch / đăng ký; Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 1 | 2 | 4 | 3 | 3 | 3 | 2 | 1 | 3 | 3 | Không áp dụng | 1 | Đo sinh hiệu, chờ vào phòng khám; Xét nghiệm / chẩn đoán hình ảnh | Không ai nói trước phải chờ bao lâu | Có người hướng dẫn đường đi ở sảnh | 6 | Chưa chắc | TH18; TH23 |
| MP-13 | Đồng ý | Người bệnh | Lần đầu | Không hẹn (đến trực tiếp) |   | Tự thanh toán | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 31–45 phút | 31–45 phút | 21–30 phút | 5–10 phút | 5–10 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Đặt lịch / đăng ký; Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 3 | 1 | 3 | 2 | 1 | 5 | 4 | 1 | 5 | 4 | 4 | 1 | Đặt lịch / đăng ký; Đo sinh hiệu, chờ vào phòng khám | Không biết chi phí trước khi làm xét nghiệm | Báo giá dự kiến trước khi làm cận lâm sàng | 7 | Có thể | TH18 |
| MP-14 | Đồng ý | Người bệnh | Lần đầu | Không hẹn (đến trực tiếp) |   | Tự thanh toán | Khám bác sĩ; Xét nghiệm | 21–30 phút | 46–60 phút | 10–20 phút | 5–10 phút | Không nhận thuốc tại Vinmec | Từ 2 đến dưới 3 giờ | 5–6 lần | Đặt lịch / đăng ký; Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Thanh toán / bảo lãnh | 2 | 2 | 4 | 3 | 2 | 5 | 3 | 2 | 4 | 4 | Không áp dụng | 1 | Đo sinh hiệu, chờ vào phòng khám; Đặt lịch / đăng ký | Đến trực tiếp nên chờ rất lâu mới tới lượt | Có quầy riêng cho khách lần đầu | 8 | Có thể | TH18; TH23 |
| MP-15 | Đồng ý | Người bệnh | Lần đầu | Không hẹn (đến trực tiếp) |   | Bảo hiểm, thanh toán trước rồi yêu cầu hoàn | Khám bác sĩ | 11–20 phút | Trên 60 phút | Không có chỉ định cận lâm sàng | Dưới 5 phút | Không nhận thuốc tại Vinmec | Từ 1 đến dưới 2 giờ | 3–4 lần | Đặt lịch / đăng ký; Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng | 3 | 3 | 5 | Không áp dụng | 1 | 5 | 3 | 3 | 4 | 5 | Không áp dụng | 3 | Đo sinh hiệu, chờ vào phòng khám | Điền phiếu đăng ký và chờ mở hồ sơ mất nhiều thời gian | Cho điền thông tin trước trên điện thoại | 7 | Có thể | TH17; TH23 |
| MP-16 | Đồng ý | Người nhà đi cùng người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Tổng đài | Tự thanh toán | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 21–30 phút | 31–45 phút | 11–20 phút | 5–10 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 1 | 4 | 3 | 2 | 2 | 4 | 3 | 2 | 4 | 2 | 5 | 3 | Xét nghiệm / chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả | Phải đưa người nhà đi qua nhiều khu, người già đi lại mệt | Có xe lăn hoặc người dẫn cho người cao tuổi | 9 | Chắc chắn sẽ quay lại | TH18 |
| MP-17 | Đồng ý | Người nhà đi cùng người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Tổng đài | Tự thanh toán | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 21–30 phút | 31–45 phút | 5–10 phút | 5–10 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 3 | 3 | 1 | 4 | 4 | 4 | 4 | 2 | 5 | 3 | 4 | 2 | Xét nghiệm / chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả | Chờ kết quả chụp chiếu lâu, không biết lúc nào có | Báo khi có kết quả để khỏi ngồi chờ | 9 | Chắc chắn sẽ quay lại | TH18 |
| MP-18 | Đồng ý | Người nhà đi cùng người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Tổng đài | Tự thanh toán | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 11–20 phút | Trên 60 phút | 21–30 phút | 21–30 phút | 5–10 phút | Từ 3 đến 4 giờ | Trên 6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 1 | 2 | 2 | 3 | 4 | 3 | 4 | 2 | 5 | 3 | 4 | 1 | Đo sinh hiệu, chờ vào phòng khám; Thanh toán / bảo lãnh bảo hiểm | Phải quay lại phòng khám để bác sĩ đọc kết quả, lại chờ | Gom xét nghiệm và chụp chiếu ở gần nhau | 5 | Chưa chắc | TH18 |
| MP-19 | Đồng ý | Người nhà đi cùng người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Tổng đài | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Nhận thuốc tại nhà thuốc Vinmec | 5–10 phút | 31–45 phút | 31–45 phút | 11–20 phút | 11–20 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 2 | 3 | 1 | 2 | 2 | 4 | 4 | 2 | 4 | 4 | 3 | 2 | Đo sinh hiệu, chờ vào phòng khám; Xét nghiệm / chẩn đoán hình ảnh | Xếp hàng ở nhiều quầy khác nhau | Ưu tiên người cao tuổi ở quầy | 5 | Chưa chắc | TH18; TH19 |
| MP-20 | Đồng ý | Người nhà đi cùng người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Đặt tại quầy lần khám trước | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 5–10 phút | 31–45 phút | 21–30 phút | 11–20 phút | 5–10 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 2 | 2 | 2 | 3 | 4 | 5 | 4 | 2 | 5 | 3 | 5 | 1 | Đo sinh hiệu, chờ vào phòng khám; Xét nghiệm / chẩn đoán hình ảnh | Biển chỉ dẫn chữ nhỏ, khó tìm phòng | Báo thứ tự gọi khám rõ ràng hơn | 7 | Có thể | TH18; TH19 |
| MP-21 | Đồng ý | Người nhà đi cùng người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Đặt tại quầy lần khám trước | Bảo hiểm y tế (BHYT) | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 5–10 phút | 46–60 phút | 21–30 phút | 11–20 phút | 11–20 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 1 | 3 | 2 | 3 | 3 | 4 | 3 | 2 | 5 | 3 | 3 | 1 | Đo sinh hiệu, chờ vào phòng khám; Xét nghiệm / chẩn đoán hình ảnh | Phải đưa người nhà đi qua nhiều khu, người già đi lại mệt | Có xe lăn hoặc người dẫn cho người cao tuổi | 5 | Chưa chắc | TH18; TH20 |
| MP-22 | Đồng ý | Người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Tổng đài | Bảo hiểm y tế (BHYT) | Khám bác sĩ; Xét nghiệm; Nhận thuốc tại nhà thuốc Vinmec | 21–30 phút | 21–30 phút | 21–30 phút | 21–30 phút | 11–20 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Xét nghiệm; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 1 | 2 | 4 | 4 | 1 | 4 | 5 | 2 | 3 | 1 | 2 | 2 | Thanh toán / bảo lãnh bảo hiểm; Tiếp đón, check-in | Phải thanh toán hết rồi mới ra quầy bảo hiểm nhận lại tiền | Trừ phần BHYT ngay khi thanh toán | 9 | Chắc chắn sẽ quay lại | TH18; TH20 |
| MP-23 | Đồng ý | Người bệnh | 4–5 lần | Có đặt lịch hẹn trước | Tổng đài | Bảo hiểm y tế (BHYT) | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 5–10 phút | 31–45 phút | 10–20 phút | 31–45 phút | 11–20 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Chờ vào phòng khám; Đo sinh hiệu / điều dưỡng; Xét nghiệm; Chẩn đoán hình ảnh; Thanh toán / bảo lãnh; Nhận thuốc | 1 | 1 | 4 | 4 | 2 | 5 | 4 | 1 | 5 | 1 | 4 | 1 | Thanh toán / bảo lãnh bảo hiểm; Đo sinh hiệu, chờ vào phòng khám | Giấy tờ BHYT nhiều, phải nộp ở nhiều chỗ | Hướng dẫn rõ giấy tờ BHYT cần mang | 5 | Chưa chắc | TH18; TH20 |
| MP-24 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Đặt tại quầy lần khám trước | Bảo hiểm y tế (BHYT) | Khám bác sĩ; Xét nghiệm; Nhận thuốc tại nhà thuốc Vinmec | 21–30 phút | 10–20 phút | 31–45 phút | 31–45 phút | 11–20 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Xét nghiệm; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh; Nhận thuốc | 2 | 1 | 3 | 5 | 2 | 4 | 5 | 3 | 4 | 3 | 3 | 1 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Không rõ khoản nào BHYT trả, khoản nào tự trả | Gộp quầy thu ngân và quầy bảo hiểm | 5 | Chưa chắc | TH18; TH20 |
| MP-25 | Đồng ý | Người bệnh | 2–3 lần | Có đặt lịch hẹn trước | Đặt tại quầy lần khám trước | Bảo hiểm y tế (BHYT) | Khám bác sĩ; Xét nghiệm; Chẩn đoán hình ảnh (siêu âm, X-quang, CT/MRI...); Nhận thuốc tại nhà thuốc Vinmec | 11–20 phút | 10–20 phút | 21–30 phút | 21–30 phút | Dưới 5 phút | Từ 2 đến dưới 3 giờ | Trên 6 lần | Check-in, mở hồ sơ; Chờ vào phòng khám; Xét nghiệm; Chẩn đoán hình ảnh; Chờ bác sĩ đọc kết quả; Thanh toán / bảo lãnh | 2 | 4 | 4 | 4 | 2 | 4 | 5 | 3 | 3 | 2 | 3 | 2 | Thanh toán / bảo lãnh bảo hiểm; Xét nghiệm / chẩn đoán hình ảnh | Chờ ở quầy bảo hiểm sau khi khám xong | Báo trước phần chênh lệch phải tự trả | 7 | Có thể | TH18; TH20 |
| MP-26 | Đồng ý | Người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Tự thanh toán | Khám bác sĩ; Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | Dưới 10 phút | Không có chỉ định cận lâm sàng | 5–10 phút | Dưới 5 phút | Dưới 1 giờ | 1–2 lần | Thanh toán / bảo lãnh | 5 | 4 | 4 | Không áp dụng | 4 | 4 | 3 | 4 | 4 | 5 | 5 | 5 | Thanh toán / bảo lãnh bảo hiểm | Không có khó khăn gì đáng kể | Giữ đúng giờ hẹn hơn | 9 | Chắc chắn sẽ quay lại | TH17 |
| MP-27 | Đồng ý | Người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Tự thanh toán | Khám bác sĩ; Nhận thuốc tại nhà thuốc Vinmec | 5–10 phút | 10–20 phút | Không có chỉ định cận lâm sàng | Dưới 5 phút | Dưới 5 phút | Dưới 1 giờ | 1–2 lần | Chờ vào phòng khám | 5 | 5 | 5 | Không áp dụng | 3 | 3 | 4 | 4 | 4 | 4 | 3 | 4 | Đo sinh hiệu, chờ vào phòng khám |   |   | 8 | Có thể | TH17 |
| MP-28 | Đồng ý | Người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Ứng dụng / website | Tự thanh toán | Khám bác sĩ | Dưới 5 phút | 10–20 phút | Không có chỉ định cận lâm sàng | Dưới 5 phút | Không nhận thuốc tại Vinmec | Dưới 1 giờ | 1–2 lần | Chờ vào phòng khám | 4 | 5 | 4 | Không áp dụng | 4 | 4 | 4 | 3 | 4 | 4 | Không áp dụng | 3 | Đo sinh hiệu, chờ vào phòng khám | Chờ vào phòng khám hơi lâu dù đã đặt giờ | Gửi đơn thuốc qua app để nhận nhanh | 10 | Chắc chắn sẽ quay lại | TH17; TH23 |
| MP-29 | Đồng ý | Người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Đặt tại quầy lần khám trước | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | Dưới 10 phút | Không có chỉ định cận lâm sàng | Dưới 5 phút | 5–10 phút | Dưới 1 giờ | 1–2 lần | Nhận thuốc | 5 | 5 | 4 | Không áp dụng | 4 | 3 | 3 | 5 | 5 | 3 | 4 | 3 | Nhận thuốc |   |   | 8 | Có thể | TH17; TH19 |
| MP-30 | Đồng ý | Người bệnh | Trên 5 lần | Có đặt lịch hẹn trước | Đặt tại quầy lần khám trước | Bảo hiểm có bảo lãnh trực tiếp | Khám bác sĩ; Nhận thuốc tại nhà thuốc Vinmec | Dưới 5 phút | 10–20 phút | Không có chỉ định cận lâm sàng | Dưới 5 phút | Dưới 5 phút | Dưới 1 giờ | 1–2 lần | Chờ vào phòng khám | 5 | 4 | 5 | Không áp dụng | 4 | 4 | 4 | 5 | 4 | 4 | 3 | 5 | Đo sinh hiệu, chờ vào phòng khám | Phải chờ nhận thuốc một chút | Nhắc lịch tái khám qua app | 10 | Chắc chắn sẽ quay lại | TH17; TH19 |

## Tổng hợp (từ dữ liệu mô phỏng)

**TỔNG HỢP TỪ DỮ LIỆU FORM KHẢO SÁT**

| Số phản hồi | 30 |
| --- | --- |
| Có đặt lịch trước | 80% |
| NPS (C20) | 7 |
| Có mặt từ 2 giờ trở lên (C12) | 67% |
| Chờ thanh toán trên 20 phút (C10) | 13/30 (43%) |

**Bước tốn thời gian nhất (C17), xếp theo Pareto**

| Bước | Lượt chọn | % người chọn | % tích lũy |
| --- | --- | --- | --- |
| Đo sinh hiệu, chờ vào phòng khám | 16 | 53% | 30% |
| Xét nghiệm / chẩn đoán hình ảnh | 15 | 50% | 58% |
| Thanh toán / bảo lãnh bảo hiểm | 14 | 47% | 85% |
| Đặt lịch / đăng ký | 3 | 10% | 91% |
| Chờ bác sĩ đọc kết quả | 3 | 10% | 96% |
| Tiếp đón, check-in | 1 | 3% | 98% |
| Nhận thuốc | 1 | 3% | 100% |
| Khám bác sĩ | 0 | 0% | 100% |

**Thứ tự xếp theo dữ liệu mô phỏng; dữ liệu thật xem `Data_real.md`.**

**Mức đồng ý và hài lòng (C15, C16)**

| Nội dung | Điểm TB (1-5) | Số người trả lời |
| --- | --- | --- |
| C15 Được báo thời gian chờ | 2,5 | 30 |
| C15 Khai thông tin một lần | 2,6 | 30 |
| C15 Biển chỉ dẫn, di chuyển | 3,4 | 30 |
| C15 Hướng dẫn sang CLS | 3,6 | 22 |
| C15 Biết chi phí trước | 2,7 | 30 |
| C15 Hiểu thuốc, tái khám | 4,1 | 30 |
| C16 Đặt lịch / đăng ký | 3,4 | 30 |
| C16 Thời gian chờ | 2,4 | 30 |
| C16 Thái độ nhân viên | 4,0 | 30 |
| C16 Thanh toán | 3,0 | 30 |
| C16 Nhận thuốc | 3,7 | 23 |
| C16 Hài lòng chung về tổng thời gian | 2,1 | 30 |

**Chờ ở quầy thanh toán theo hình thức chi trả (C5 × C10)**

| Hình thức | Số người | Chờ trên 20 phút | Tỷ lệ chờ trên 20 phút |
| --- | --- | --- | --- |
| Tự thanh toán | 11 | 1 | 9% |
| Bảo hiểm y tế (BHYT) | 5 | 4 | 80% |
| Bảo hiểm có bảo lãnh trực tiếp | 11 | 7 | 64% |
| Bảo hiểm, thanh toán trước rồi yêu cầu hoàn | 3 | 1 | 33% |

**Tổng thời gian có mặt (C12)**

| Khoảng | Số người | Tỷ lệ |
| --- | --- | --- |
| Dưới 1 giờ | 5 | 17% |
| Từ 1 đến dưới 2 giờ | 5 | 17% |
| Từ 2 đến dưới 3 giờ | 19 | 63% |
| Từ 3 đến 4 giờ | 1 | 3% |
| Trên 4 giờ | 0 | 0% |

**Số người theo nhánh as-is (kịch bản TH17-TH23)**

| Nhánh | Mô tả | Số người |
| --- | --- | --- |
| TH17 | Không cận lâm sàng | 8 |
| TH18 | Có cận lâm sàng | 22 |
| TH19 | Bảo hiểm tư nhân có bảo lãnh | 11 |
| TH20 | BHYT | 5 |
| TH23 | Không lấy thuốc tại Vinmec | 7 |

