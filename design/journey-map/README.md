# Customer journey map của người bệnh (T28)

Hai bản journey map cho khám ngoại trú tại Vinmec Central Park: **P1** (đặt hẹn, dùng bảo hiểm tư nhân) và **P2** (khám lần đầu, đến trực tiếp).
P1 và P2 là **hai persona riêng**, không phải hai phần nối tiếp của một hành trình.

> **Số liệu trên hình là DỮ LIỆU MÔ PHỎNG** (30 dòng do Qua Tú Phương tạo, xem `interviews/survey/Data_simulated.md`).
> Phỏng vấn thật và khảo sát thật chỉ dùng để đối chiếu (mục 5). Hình có nhãn "DỮ LIỆU MÔ PHỎNG" ở tiêu đề.

## 1. File

| File | Nội dung |
|---|---|
| `journey-map-P1.png` | Journey map P1 |
| `journey-map-P2.png` | Journey map P2 |

File nguồn Figma (UI KIT): P1 https://www.figma.com/design/i35luYp5ZJGVZLoKBPu6kj/UI-KIT?node-id=4567-1025 ; P2 https://www.figma.com/design/i35luYp5ZJGVZLoKBPu6kj/UI-KIT?node-id=4563-818

## 2. Persona

Bảng 1. Hai persona (số người tính trên dữ liệu mô phỏng)

| Mã | Persona | Dòng mô phỏng | Tình huống / mục tiêu |
|---|---|---|---|
| P1 | Nhân viên văn phòng 30–40 tuổi, đặt lịch qua app hoặc web (7/9; 2/9 chỉ qua tổng đài), dùng bảo hiểm tư nhân (9 người) | MP-01…MP-09 | Tái khám theo lịch đã đặt; muốn khám gọn, thanh toán một lần, biết bảo lãnh đã duyệt chưa |
| P2 | Khách vãng lai khám lần đầu, đến thẳng, chủ yếu tự thanh toán (5/6; 1/6 bảo hiểm thanh toán trước) (6 người) | MP-10…MP-15 | Chưa quen quy trình; muốn biết bắt đầu từ đâu, chờ bao lâu, tốn bao nhiêu |

Tuổi và nghề của P1 là giả định: form khảo sát không hỏi.

Chỉ vẽ P1 và P2 (15/30 dòng mô phỏng) vì hai persona này đối lập nhau về cách đến (đặt hẹn / đến trực tiếp), thanh toán (bảo hiểm tư nhân / chủ yếu tự trả) và mức quen quy trình (tái khám / lần đầu), đồng thời mỗi persona có một phỏng vấn thật gần giống để đối chiếu (BN-01, BN-02). 15 dòng còn lại (MP-16…MP-30: người nhà đi cùng, người dùng BHYT, khách quen không làm cận lâm sàng) chưa vẽ journey map.

![Hình 1](journey-map-P1.png)

Hình 1. Journey map P1 (dữ liệu mô phỏng)

![Hình 2](journey-map-P2.png)

Hình 2. Journey map P2 (dữ liệu mô phỏng)

## 3. Quy tắc chấm đường cảm xúc

Đường cảm xúc là **ước lượng** từ dữ liệu mô phỏng, không phải điểm do người bệnh chấm. Mỗi giai đoạn xét theo thứ tự trong bảng, lấy mức đầu tiên thỏa điều kiện. "Tỷ lệ C17" là phần người trong persona chọn bước đó là tốn thời gian hoặc công sức nhất; "tỷ lệ C18" là phần người có khó khăn thuộc giai đoạn đó.

Bảng 2. Quy tắc chấm

| Mức | Điều kiện | P1 (giai đoạn: số liệu) | P2 (giai đoạn: số liệu) |
|---|---|---|---|
| Bực bội | Tỷ lệ C17 từ 3/4 trở lên | 7: C17 8/9 | 4: C17 6/6 |
| Khó chịu | Tỷ lệ C17 hoặc C18 từ 1/3 trở lên | 2: C18 4/9; 5: C17 6/9 | 2: C17 3/6; 6: C17 2/6 |
| Ổn | Giai đoạn gặp bác sĩ, không đạt hai mức trên | 4: C17 0/9; 6: C17 1/9 | 5, 7: C17 0/6 |
| Bình thường | Các giai đoạn còn lại | 1, 3, 8 | 1, 3, 8 |

- **P1 giai đoạn 3 là "Bình thường"** vì chỉ 2/9 chọn "Đo sinh hiệu, chờ vào phòng khám". Điểm hài lòng về thời gian chờ 1,9/5 (C16.2) hỏi chung cho cả lượt khám nên không dùng để chấm riêng một giai đoạn.
- Ở P2, lựa chọn C17 "Đo sinh hiệu, chờ vào phòng khám" gộp giai đoạn 3 và 4; tính cho giai đoạn 4 (chờ khám).

## 4. Nguồn của từng điểm đau

Bảng 3. Nguồn điểm đau của P1

| Giai đoạn | Điểm đau trên hình | Nguồn |
|---|---|---|
| 1. Đặt lịch | Chờ tổng đài gọi xác nhận | MP-05 (cột C18); chưa có phỏng vấn thật |
| 2. Check-in, tạm ứng | Đóng tạm ứng tại quầy (lần 1 trong 2 lần ra quầy); có người phải khai lại thông tin đã nhập trên app | Hai lần ra quầy: MP-01, 06 (C18) và BN-01 (tạm ứng, thanh toán cuối). Khai lại thông tin: MP-03, 08 (C18); BN-01 nói ngược lại (hồ sơ có sẵn) |
| 5. Cận lâm sàng | 6/9 chọn là bước tốn thời gian; BN-01 chờ hơn 60 phút | C17 của MP-01…09; BN-01 |
| 6. Đọc kết quả, kê đơn | 1/9 chọn chờ bác sĩ đọc kết quả; kết quả lên app trễ | C17 của MP-01…09; BN-01 (kết quả lên app sau vài giờ) |
| 7. Bảo lãnh, thanh toán | 8/9 chọn là bước tốn thời gian; không rõ trạng thái bảo lãnh; BN-01 chờ khoảng 25 phút | MP-02, 04, 07, 09 (C18); BN-01 chờ gửi hồ sơ bảo hiểm khoảng 25 phút. Cơ hội "báo trước chi phí từng hạng mục": BN-01 |

Bảng 4. Nguồn điểm đau của P2

| Giai đoạn | Điểm đau trên hình | Nguồn |
|---|---|---|
| 2. Điền phiếu, mở hồ sơ | Đăng ký lâu | MP-10, 15 (C18) |
| 4. Chờ khám | Chờ lâu, không biết bao lâu | MP-12, 14 (C18); BN-02 chờ hơn 1 giờ để gặp bác sĩ |
| 6. Cận lâm sàng | Không biết trước chi phí | MP-13 (C18) |
| 8. Thanh toán | Không biết quầy thanh toán | MP-11 (C18) |

Thông tin tạm ứng ở P1 (tạm ứng trước khi gặp bác sĩ, hoàn lại sau khi bảo lãnh được duyệt; có giấy bảo lãnh trước thì các mục trong giấy không phải thanh toán trước) lấy từ nhân viên bệnh viện khi nhóm gọi hỏi (ngày gọi: 26/11/2026; người trả lời: nhân viên tổng đài Vinmec Central Park), và khớp với BN-01.

## 5. Đối chiếu với phỏng vấn thật và khảo sát thật

Bảng 5. Các biên bản phỏng vấn

| Biên bản | Loại | Gần persona | Dùng để |
|---|---|---|---|
| BN-01 | Thật | P1 (bảo hiểm tư nhân có bảo lãnh, đặt app) | Xác nhận tạm ứng và hoàn, chờ kết quả hơn 60 phút, chờ bảo lãnh 25–30 phút |
| BN-02 | Thật | P2 (lần đầu, đến thẳng, tự trả) | Xác nhận chờ gặp bác sĩ hơn 1 giờ, chờ qua giờ nghỉ trưa khoảng 90 phút |
| BN-03 | Thật | Không thuộc P1, P2 (BHYT, tái khám) | Chưa dùng; ghi nhận chờ kết quả máu 90 phút, không biết trước phần tự trả |
| BN-04 | Mô phỏng | Không dùng | Không dùng làm bằng chứng |

Bảng 6. So sánh dữ liệu mô phỏng và khảo sát thật (11 phản hồi, `interviews/survey/Data_real.md`)

| Chỉ số | Mô phỏng (30 dòng) | Thật (11 phản hồi) |
|---|---|---|
| Chờ thanh toán trên 20 phút | 13/30 (43%) | 2/11 (18%) |
| Có mặt từ 2 giờ trở lên | 20/30 (67%) | 4/11 (36%) |

Dữ liệu mô phỏng cho thời gian chờ **dài hơn** khảo sát thật. Khảo sát thật mới có 11 phản hồi nên chưa đủ để kết luận; cần cập nhật hình khi có thêm phản hồi thật.

## 6. Điểm cần xác nhận

- **Thứ tự thanh toán phí khám (P2):** hình theo mô tả C1 và [sơ đồ quy trình khám chữa bệnh của Vinmec](https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi) (truy cập ngày 01/12/2026) theo yêu cầu người review (phân loại, đo sinh hiệu, rồi khám; trả phí khám cho ca không làm cận lâm sàng ở giai đoạn 8). BN-02 (thật) lại kể: đăng ký, chờ khám, thanh toán phí khám, rồi đo sinh hiệu. Ghi lại để đối chiếu khi có thêm phỏng vấn.
- **Khai lại thông tin (P1):** điểm đau lấy từ dữ liệu mô phỏng, trong khi BN-01 nói bệnh viện đã có thông tin nên chỉ xác nhận lịch hẹn.
- **Chờ tổng đài xác nhận lịch (P1):** chưa có phỏng vấn thật xác nhận.

## 7. Thứ tự merge

PR #88 (T26) merge trước, vì số liệu và đường dẫn `interviews/survey/` lấy từ PR đó.
