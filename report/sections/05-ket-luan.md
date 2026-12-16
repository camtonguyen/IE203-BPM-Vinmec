# Chương 5. KẾT LUẬN

## 5.1. Kết quả đạt được

Đồ án đã đi hết chuỗi từ mô tả đến cải tiến cho quy trình khám ngoại trú tại Vinmec Central Park:

- Liệt kê 10 quy trình nghiệp vụ theo kiến trúc ba tầng (quản lý, cốt lõi, hỗ trợ) và chọn khám ngoại trú (C1) cùng thanh toán, bảo lãnh bảo hiểm (C3) làm trọng tâm.
- Mô hình hóa bằng BPMN 2.0 sáu quy trình hiện trạng (C1, C3, M1, M3, S1, S3) và hai quy trình sau cải tiến (C1, C3); các sơ đồ qua kiểm tra cấu trúc và ký hiệu tự động.
- Thu thập dữ liệu từ tài liệu công khai, 5 buổi phỏng vấn và 11 phản hồi khảo sát, kèm event log mô phỏng 30 lượt cho phần thời gian và chi phí.
- Phân tích sáu quy trình con của C1 và C3 theo giá trị gia tăng, lãng phí, thời gian và chi phí nhân công.
- Xác định điểm nghẽn bằng xương cá và Pareto: chờ kết quả cận lâm sàng là khoảng chờ lâu nhất, tiếp theo là chờ vào khám.
- Đề xuất 12 giải pháp (TB-01 đến TB-12), mô hình hóa quy trình sau cải tiến, mô phỏng so sánh và chạy thử C1 to-be trên Camunda 8, kèm dashboard KPI.

Về số liệu, trong bản mô phỏng 30 lượt, một lượt khám trung bình 164 phút, khoảng 49,8% là chờ, và chờ kết quả cận lâm sàng trung bình 58,7 phút. Mô phỏng SimPy so sánh với cùng 6 bác sĩ cho thấy thời gian chu kỳ trung bình giảm từ 205,5 xuống 178,1 phút (13,3%), tỷ lệ hoàn tất trong 480 phút tăng từ 60,0% lên 67,4%, và thời gian chờ khám lần hai giảm từ 39,2 xuống 4,2 phút. Đổi lại, thời gian chờ khám lần đầu tăng từ 36,0 lên 53,4 phút, vì lượt quay lại đọc kết quả được ưu tiên. Nhóm coi đây là một đánh đổi cần cân nhắc, không phải kết quả thuần lợi.

## 5.2. Hạn chế và hướng phát triển

**Hạn chế.**

- Nhóm không có số đo thời gian thực tế của lượt khám nào tại Vinmec. Event log và mô phỏng dựa trên thông tin công khai và giả định của nhóm, nên mọi con số thời gian và chi phí chỉ minh họa phương pháp, chưa chứng minh điểm nghẽn tại Vinmec.
- Hai nguồn mô phỏng dùng giả định khác nhau (chu kỳ as-is 164 phút theo event log, 205,5 phút theo SimPy), nên chưa đặt số as-is và to-be vào cùng một bảng.
- Mẫu nhỏ: 5 buổi phỏng vấn và 11 phản hồi khảo sát, thấp hơn nhiều so với kế hoạch (15 đến 20 người bệnh, tối thiểu 30 phản hồi). Phỏng vấn và khảo sát có chỗ nói khác nhau (ví dụ việc được báo thời gian chờ), chưa kết luận được.
- Bệnh viện từ chối phỏng vấn nhân viên tiếp đón, thu ngân và bảo hiểm, nên mô hình và giải pháp cho C3 (đặc biệt TB-09 đến TB-12) dựa nhiều vào lời kể người bệnh và giả định của nhóm.
- Mô phỏng chưa ước tính chi phí nhân công cho to-be; khoản tiết kiệm duy nhất có số (gộp các lần thanh toán, khoảng 3.900 đồng mỗi lượt) là ước tính riêng của phần chi phí.
- Bản chạy thử Camunda và dashboard chỉ chạy cục bộ, chưa phân quyền, chưa kết nối HIS hay hệ thống bảo hiểm.

**Hướng phát triển.**

- Đo thời gian thực tế tại bệnh viện (ghi mốc giờ từng bước của một mẫu lượt khám) để thay event log mô phỏng, rồi chạy lại phân tích và mô phỏng.
- Phỏng vấn đủ các nhóm còn thiếu, nhất là thu ngân, bảo hiểm và dược sĩ, để kiểm chứng các giả định của C3.
- Thử nghiệm nhỏ từng giải pháp có lợi ích rõ và rủi ro thấp trước, ví dụ báo người bệnh khi có kết quả (TB-05), và đo lại cả thời gian chờ khám lần đầu để kiểm soát đánh đổi đã nêu.
- Nối dashboard với dữ liệu thật và nhật ký của Camunda, bổ sung nguồn cho các KPI hiện chưa tính được như tỉ lệ no-show.
