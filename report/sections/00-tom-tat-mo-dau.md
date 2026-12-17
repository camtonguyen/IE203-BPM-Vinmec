# TÓM TẮT ĐỒ ÁN

Khám chữa bệnh ngoại trú là mảng dịch vụ có lượng người bệnh lớn và tần suất tiếp xúc cao nhất của một bệnh viện đa khoa. Thời gian chờ, mức độ rõ ràng của các bước thủ tục và sự phối hợp giữa các bộ phận quyết định trải nghiệm của người bệnh và hiệu quả vận hành. Đồ án phân tích, mô hình hóa và đề xuất cải tiến quy trình khám ngoại trú tại Bệnh viện Đa khoa Quốc tế Vinmec Central Park, TP. Hồ Chí Minh, từ đặt lịch hẹn, tiếp đón, khám lâm sàng, cận lâm sàng, thanh toán và bảo lãnh bảo hiểm đến nhận thuốc và hẹn tái khám.

Nhóm thu thập dữ liệu từ tài liệu công khai của Vinmec, 5 buổi phỏng vấn (người bệnh, bác sĩ, điều dưỡng) và 11 phản hồi khảo sát người bệnh. Bệnh viện từ chối phỏng vấn nhân viên tiếp đón, thu ngân và bảo hiểm, nên phần thanh toán chủ yếu dựa trên lời kể của người bệnh và giả định của nhóm. Nhóm chưa đo được thời gian thực tế của lượt khám nào, nên số liệu thời gian và chi phí lấy từ bản mô phỏng 30 lượt và chỉ minh họa phương pháp.

Các quy trình được mô hình hóa bằng BPMN 2.0, rồi phân tích định tính (giá trị gia tăng VA/BVA/NVA, các dạng lãng phí, xương cá, Pareto) và định lượng (thời gian chu kỳ, thời gian chờ, chi phí nhân công). Trên bản mô phỏng, một lượt khám trung bình kéo dài 164 phút, trong đó khoảng 49,8% là chờ; khoảng chờ dài nhất là chờ kết quả cận lâm sàng (trung bình 58,7 phút). Khảo sát và phỏng vấn cùng chỉ ra hai điểm chờ chính là chờ kết quả cận lâm sàng và chờ vào khám.

Nhóm đề xuất 12 giải pháp (TB-01 đến TB-12) về quy trình, công nghệ và nguồn lực, như báo người bệnh khi có kết quả, check-in bằng mã QR, thanh toán qua ứng dụng, gửi hồ sơ bảo lãnh tự động và soạn thuốc song song với bảo lãnh. Mô phỏng SimPy (giả định khác với event log nên as-is của nó là 205,5 phút, không phải 164 phút) với cùng 6 bác sĩ cho thấy thời gian chu kỳ trung bình giảm xuống 178,1 phút (13,3%) và tỷ lệ hoàn tất trong 480 phút tăng từ 60,0% lên 67,4%, nhưng thời gian chờ khám lần đầu lại tăng. Quy trình sau cải tiến được chạy thử trên Camunda 8 và có dashboard KPI để theo dõi.

Kết quả là cơ sở tham khảo để Vinmec và các cơ sở y tế khác cân nhắc cải tiến quy trình khám ngoại trú; các con số cần được kiểm chứng bằng số đo thực tế trước khi áp dụng.

# MỞ ĐẦU

Quy trình khám ngoại trú có nhiều bên tham gia (tiếp đón, bác sĩ, điều dưỡng, cận lâm sàng, thu ngân, bảo hiểm, nhà thuốc), người bệnh đi qua nhiều điểm chạm nên dễ phát sinh thời gian chờ và lãng phí. Bộ tiêu chí chất lượng bệnh viện Việt Nam cũng yêu cầu cải tiến quy trình khám và công khai thời gian chờ. Vinmec là bệnh viện đạt chuẩn quốc tế, có nhiều thông tin công khai về quy trình, nên nhóm chọn đây làm đối tượng để áp dụng các phương pháp của môn học.

Mục tiêu của đồ án là mô tả 10 quy trình nghiệp vụ của Vinmec theo kiến trúc ba tầng, mô hình hóa bằng BPMN các quy trình chính ở hiện trạng, phân tích định tính và định lượng, đề xuất quy trình cải tiến rồi chạy thử trên Camunda và dựng dashboard theo dõi KPI.

Phạm vi là khám chữa bệnh ngoại trú tại Vinmec Central Park, trọng tâm là quy trình khám ngoại trú (C1) và thanh toán, bảo lãnh bảo hiểm (C3). Nội trú, cấp cứu và phẫu thuật nằm ngoài phạm vi. Nhóm không truy cập được dữ liệu nội bộ của bệnh viện, nên số liệu thời gian là dữ liệu mô phỏng (xem Mục 2.2.2).

Báo cáo gồm năm chương: Chương 1 giới thiệu Vinmec; Chương 2 trình bày hệ thống quy trình, phạm vi khảo sát và phương pháp thu thập dữ liệu; Chương 3 mô hình hóa và phân tích sáu quy trình con của khám ngoại trú; Chương 4 đề xuất cải tiến, đánh giá và chạy thử; Chương 5 kết luận.
