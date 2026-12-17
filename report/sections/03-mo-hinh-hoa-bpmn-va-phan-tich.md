# CHƯƠNG 3. MÔ HÌNH HÓA BPMN VÀ PHÂN TÍCH QUY TRÌNH

## 3.6. Nhận thuốc, kết quả và hẹn tái khám

### 3.6.1. Mô tả quy trình

**Trả kết quả và hẹn tái khám (C1).** Với lượt có chỉ định cận lâm sàng, khi có kết quả, người bệnh quay lại phòng khám để bác sĩ đọc và giải thích. Tài liệu C1 ghi nhận kết quả có thể được cập nhật trên hệ thống hoặc được người bệnh mang lại cho bác sĩ. Với ca cần hội chẩn hoặc chẩn đoán chuyên sâu, C1 ghi nhận từ phỏng vấn khả năng người bệnh về trước và được bác sĩ báo kết quả sau [25]. Trong mô hình C1 của nhóm, khi có chỉ định tái khám, người bệnh nhận lịch hẹn trước khi ra về. Cách chuyển thông tin đặt lịch cho lượt sau sang C4 là giả định của nhóm [25].

**Cấp phát thuốc ngoại trú (S1).** Khi có đơn thuốc, mô hình S1 bắt đầu từ lúc nhà thuốc nhận đơn điện tử qua hệ thống thông tin bệnh viện (HIS). Dược sĩ tiếp nhận rà soát chỉ định, liều dùng và nguy cơ dị ứng hoặc tương tác. Nếu có cảnh báo, dược sĩ trao đổi với bác sĩ kê đơn, sau đó cập nhật đơn đã sửa hoặc ghi nhận giải trình khi bác sĩ giữ nguyên chỉ định. Dược sĩ kiểm tra tồn kho và hạn dùng. Nếu thiếu thuốc, mô hình xét khả năng điều chuyển hoặc đổi thuốc theo ý kiến bác sĩ. Khi không có nguồn thay thế, người bệnh được thông báo và nhận đơn để mua ngoài [23], [24].

Theo mô hình hiện trạng, người bệnh tự chi trả bằng tiền mặt hoặc thẻ tại quầy. Với bảo lãnh tư nhân, bộ phận phụ trách gửi yêu cầu bảo lãnh thuốc và hoàn tất chứng từ nếu đơn được bảo lãnh toàn phần. Nếu bảo lãnh một phần hoặc bị từ chối, người bệnh xác nhận có tự chi trả khoản ngoài bảo lãnh hay hủy nhận thuốc. Mô hình cũng có nhánh kiểm tra và quyết toán bảo hiểm y tế (BHYT) khi áp dụng. Nhóm chưa xác minh phạm vi áp dụng BHYT tại nhà thuốc Central Park [23], [24].

Sau khi xác nhận thanh toán hoặc bảo lãnh, dược sĩ kho lẻ lấy thuốc, kiểm tra hạn dùng và dán nhãn phụ song song với việc HIS trừ tồn kho và lập hóa đơn điện tử. Khi khay thuốc và chứng từ đều sẵn sàng, dược sĩ phát thuốc đối chiếu thuốc, hàm lượng, số lượng, nhãn và hạn dùng với đơn. Nếu phát hiện sai lệch, khay được hiệu chỉnh rồi kiểm tra lại. Sau khi kiểm tra đạt yêu cầu, dược sĩ gọi số, đối chiếu họ tên và ngày sinh của người bệnh với hồ sơ, kể cả khi thân nhân nhận thay. Dược sĩ hướng dẫn liều dùng, thời điểm dùng và các lưu ý. Người nhận ký xác nhận và nhận thuốc kèm hóa đơn [23], [24].

![Sơ đồ BPMN hiện trạng cấp phát thuốc ngoại trú S1](../../bpmn/png/S1-cap-phat-thuoc.png)

**Hình 3.x. Sơ đồ BPMN hiện trạng cấp phát thuốc ngoại trú (S1) [24].**

### 3.6.2. Phân tích quy trình

C1 kết nối việc trả kết quả và theo dõi điều trị với S1 thông qua đơn thuốc khi có chỉ định [23], [25]. Vinmec hướng dẫn dùng ít nhất hai thông tin để định danh người bệnh trước khi khám hoặc can thiệp y tế [19]. Vinmec cũng nêu điều kiện bảo lãnh viện phí là công ty bảo hiểm đã ký thỏa thuận bảo lãnh trực tiếp với Vinmec [16]. Trong S1, việc HIS tự chuyển đơn tới nhà thuốc, cách tổ chức soạn thuốc song song với trừ kho và lập hóa đơn, cũng như việc bố trí dược sĩ kiểm tra chéo độc lập là giả định của nhóm về vận hành nội bộ [23], [24].

### 3.6.3. Phân tích định tính

#### 3.6.3.1. Phân tích giá trị gia tăng

Theo phân tích VA/BVA/NVA của nhóm [26], đọc và giải thích kết quả, hẹn tái khám và cấp phát thuốc theo đơn là các hoạt động tạo giá trị trực tiếp (VA). Ở mức chi tiết của S1, nhóm áp dụng cùng tiêu chí để xếp bàn giao và tư vấn sử dụng thuốc vào VA. Rà soát đơn, kiểm tra tồn kho, xác nhận thanh toán hoặc bảo lãnh, lập chứng từ, kiểm tra chéo và định danh phục vụ kiểm soát an toàn hoặc vận hành nên thuộc nhóm hoạt động hỗ trợ cần thiết (BVA). Chờ và làm lại khi có sai lệch thuộc nhóm không tạo giá trị (NVA) [23], [24], [26].

#### 3.6.3.2. Phân tích lãng phí

- **Hold (chờ đợi, tồn đọng).** Trong C1, người bệnh chờ kết quả cận lâm sàng hoặc chờ bác sĩ đọc khi đã có kết quả [26]. Trong S1, người bệnh có thể phải chờ phản hồi bảo lãnh hoặc chờ xử lý khi thiếu thuốc [23], [24].
- **Overdo (làm lại).** Trong S1, dược sĩ phải hiệu chỉnh khay thuốc khi phát hiện khay đã soạn không khớp với đơn [23], [24].

Kiểm tra chéo khay thuốc là bước kiểm soát an toàn cần thiết và được loại khỏi phần lãng phí [23], [24].

### 3.6.4. Phân tích định lượng

#### 3.6.4.1. Thời gian

Theo phân tích event log mô phỏng của nhóm [27], hoạt động *Chờ kết quả* trong C1 trung bình **58,7 phút**, còn *Khám lần 2 – đọc kết quả* trung bình **10,1 phút**. Mỗi hoạt động có 18 lần xuất hiện trong nhật ký. Hoạt động *Lĩnh thuốc* xuất hiện 21 lần và kéo dài trung bình **11,8 phút**, gồm cả thời gian chờ tại nhà thuốc. Nhật ký chưa tách thời gian xử lý từng bước, thời gian chờ riêng của S1 hoặc thời gian hẹn tái khám [27], [29].

#### 3.6.4.2. Chi phí

Phân tích chi phí của nhóm [29] áp dụng đơn giá tham khảo [28] lấy từ tin tuyển dụng của các cơ sở khác vào thời lượng mô phỏng. Chi phí nhân công ước tính cho *Khám lần 2 – đọc kết quả* thuộc C1 là **28.206 đồng/lần**. Phân tích này ghi **13.663 đồng/lần** cho hoạt động *Lĩnh thuốc* trong C1. Con số này có xu hướng cao vì cách tính gộp thời gian người bệnh chờ tại nhà thuốc vào thời gian làm việc của dược sĩ. Dữ liệu chưa đủ để xác định chi phí nhân công riêng của S1 hoặc của bước hẹn tái khám [28], [29].

## Tài liệu tham khảo

[16] Vinmec, “Thủ tục thanh toán bảo hiểm tại Vinmec,” cập nhật ngày 9 tháng 5 năm 2026. Truy cập ngày 13/12/2026. [Trực tuyến]. Địa chỉ: [Vinmec](https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi).

[19] Vinmec, “Quy trình khám chữa bệnh tại Vinmec,” cập nhật ngày 19 tháng 10 năm 2026. Truy cập ngày 13/12/2026. [Trực tuyến]. Địa chỉ: [Vinmec](https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi).

[23] Đ. H. Phát, “S1 – Quy trình cấp phát thuốc ngoại trú tại nhà thuốc bệnh viện,” đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [Mô tả S1](../../docs/processes/S1-cap-phat-thuoc.md).

[24] Đ. H. Phát, “S1 – Quy trình cấp phát thuốc ngoại trú (as-is),” mô hình BPMN, T37, đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [BPMN S1](../../bpmn/as-is/S1-cap-phat-thuoc.bpmn).

[25] Nhóm đồ án IE203, “C1 – Quy trình khám ngoại trú,” 2026. [Trực tuyến]. Địa chỉ: [Mô tả C1](../../docs/processes/C1-kham-ngoai-tru.md) và [BPMN C1 hiện trạng](../../bpmn/as-is/C1-kham-ngoai-tru.bpmn).

[26] N. Q. Hòa và N. T. C. Tố, “Phân tích VA/BVA/NVA và lãng phí C1, C3,” T42, đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [Phân tích định tính](../../analysis/qualitative.md).

[27] N. Q. Hòa, “Phân tích định lượng thời gian và chất lượng quy trình C1,” T44, đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [Báo cáo T44](../../analysis/T44-dinh-luong.md) và [CSV theo hoạt động](../../analysis/output/t44-theo-hoat-dong.csv).

[28] Nhóm đồ án IE203, “Đơn giá nhân công tham khảo từ tin tuyển dụng,” T31, 2026. [Trực tuyến]. Địa chỉ: [Bảng đơn giá](../../data/cost_rates.csv).

[29] N. Q. Hòa, “Định lượng chi phí mỗi lượt khám,” T48, đồ án IE203, 2026. [Trực tuyến]. Địa chỉ: [Báo cáo T48](../../analysis/T48-chi-phi.md) và [CSV chi phí theo hoạt động](../../analysis/output/t48-theo-hoat-dong.csv).
