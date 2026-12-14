# MỞ ĐẦU (nguyên liệu)

> Người viết: Nguyễn Quang Hòa (26410042). Phần này tách từ chương 1 cũ (T21) để nhóm trưởng dùng khi viết Mở đầu
> (T54). Số [n] theo danh mục tài liệu tham khảo của `01-gioi-thieu.md`.

## Lý do chọn đề tài

1. **Quy trình khám ngoại trú là quy trình cốt lõi, có nhiều bên tham gia:** tiếp đón, bác sĩ, điều dưỡng, cận lâm sàng,
   thu ngân, bảo hiểm, nhà thuốc. Người bệnh đi qua nhiều điểm chạm, dễ phát sinh thời gian chờ và lãng phí – phù hợp để áp
   dụng các phương pháp mô hình hóa, phân tích và cải tiến quy trình của môn học.
2. **Có yêu cầu đo lường rõ ràng:** Bộ tiêu chí chất lượng bệnh viện Việt Nam yêu cầu cải tiến quy trình khám bệnh, đánh
   giá và công khai thời gian chờ [13]; Vinmec đo hài lòng tại từng điểm chạm [6]. Do đó có sẵn chỉ số để đánh giá as-is
   và to-be.
3. **Có nguồn thông tin công khai tương đối đầy đủ:** Vinmec công bố hướng dẫn quy trình khám, đặt lịch, thanh toán bảo
   hiểm trên website; nhóm có thể kết hợp với phỏng vấn và khảo sát người bệnh.
4. **Bệnh viện đạt chuẩn quốc tế:** phân tích một quy trình đã khá trưởng thành giúp nhóm tập trung vào cải tiến có ý
   nghĩa (giảm chờ, tự động hóa, số hóa) thay vì chỉ chuẩn hóa.

## Mục tiêu đề tài

- Liệt kê và mô tả 10 quy trình nghiệp vụ của Vinmec theo kiến trúc 3 tầng: quản lý (M1–M3), cốt lõi (C1–C4), hỗ trợ (S1–S3).
- Mô hình hóa bằng BPMN 2.0 các quy trình chính ở trạng thái hiện tại (as-is).
- Thu thập dữ liệu bằng bằng chứng công khai, phỏng vấn, khảo sát người bệnh; dữ liệu thời gian dùng bản mô phỏng.
- Phân tích định tính (giá trị gia tăng VA/BVA/NVA, lãng phí, fishbone, Pareto) và định lượng (thời gian, chi phí, chất
  lượng; khai phá quy trình bằng PM4Py; mô phỏng bằng SimPy).
- Đề xuất quy trình cải tiến (to-be), triển khai thử trên Camunda và xây dựng dashboard theo dõi KPI.

## Phạm vi đề tài

**Bảng 1.3. Phạm vi đề tài**

| Khía cạnh | Trong phạm vi | Ngoài phạm vi |
|---|---|---|
| Địa điểm khảo sát | Vinmec Central Park, TP. Hồ Chí Minh | Các bệnh viện, phòng khám khác của hệ thống (chỉ dùng tài liệu chung) |
| Loại hình | Khám chữa bệnh **ngoại trú** cho người lớn và trẻ em (thủ tục qua người giám hộ, theo C1); khám sức khỏe tổng quát theo gói chỉ ở mức mô tả (C2, Case 2) | Nội trú, cấp cứu, phẫu thuật, tiêm chủng; mô hình hóa, phân tích gói khám sức khỏe |
| Quy trình phân tích sâu | C1 Khám ngoại trú (trọng tâm), C3 Thanh toán – bảo lãnh bảo hiểm | – |
| Quy trình mô hình hóa | C1, C3, M1, M3, S1, S3 (as-is); C1, C3 (to-be) | Mô hình hóa chi tiết các quy trình còn lại |
| Quy trình liệt kê, mô tả | 10 quy trình M1–M3, C1–C4, S1–S3 | |
| Nguồn dữ liệu | Thông tin công khai, phỏng vấn, khảo sát, dữ liệu thời gian mô phỏng | Dữ liệu nội bộ, hồ sơ bệnh án, hệ thống HIS |
| Thời gian thực hiện | 16/11/2026 – 14/12/2026 | |

**Giới hạn của đề tài:** nhóm không có quyền truy cập dữ liệu nội bộ của bệnh viện; quy trình nội bộ (lập lịch bác sĩ,
quản lý sự cố, đánh giá KPI) được dựng theo quy định pháp luật và thực hành chung, kiểm chứng qua phỏng vấn. Nhóm chưa đo được thời gian thực tế của lượt
khám nào tại Vinmec; số liệu thời gian là dữ liệu mô phỏng, chỉ minh họa phương pháp. Mọi thông tin người bệnh đều
được ẩn danh.

## Bố cục báo cáo

- **Chương 1** – Giới thiệu Bệnh viện Vinmec: lịch sử, quy mô, thành tựu, cơ cấu tổ chức, hoạt động khám ngoại trú.
- **Chương 2** – Hệ thống quy trình nghiệp vụ tại Vinmec: kiến trúc quy trình 3 tầng, phạm vi khảo sát và phương pháp
  thu thập dữ liệu.
- **Chương 3** – Mô hình hóa BPMN và phân tích 6 quy trình con của lượt khám ngoại trú (định tính, định lượng).
- **Chương 4** – Đề xuất cải tiến: điểm nghẽn, giải pháp, mô hình to-be, đánh giá hiệu quả bằng mô phỏng.
- **Chương 5** – Kết luận: kết quả đạt được, hạn chế và hướng phát triển.
