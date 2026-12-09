# T43 – Fishbone và Pareto cho C1 (khám ngoại trú): kết luận

![Hình T43-1. Fishbone C1](figures/fishbone-c1.png)

Hình T43-1. Biểu đồ xương cá nguyên nhân khiến tổng thời gian một lượt khám ngoại trú (C1) quá dài.

![Hình T43-2. Pareto theo tần suất](figures/pareto-diem-cho-c14.png)

Hình T43-2. Biểu đồ Pareto các điểm người bệnh phải chờ khi khám ngoại trú (khảo sát thật, C14, n = 11, 29 lượt chọn, đọc ngày 01/12/2026).

Bảng T43-1. Số liệu Pareto theo thời gian chờ tối thiểu từng bước (khảo sát thật, C7–C11, n = 11, đọc ngày 01/12/2026)

| Hạng | Bước (câu hỏi) | n | Tối thiểu (phút) | Tích lũy (phút) | Tỷ lệ | Tỷ lệ tích lũy |
|---|---|---|---|---|---|---|
| 1 | Chờ kết quả cận lâm sàng (C9) | 10 | 229 | 229 | 34,3% | 34,3% |
| 2 | Chờ vào khám (C8) | 11 | 177 | 406 | 26,5% | 60,9% |
| 3 | Đăng ký (C7) | 11 | 93 | 499 | 13,9% | 74,8% |
| 4 | Chờ nhận thuốc (C11) | 9 | 87 | 586 | 13,0% | 87,9% |
| 5 | Chờ thanh toán (C10) | 11 | 81 | 667 | 12,1% | 100,0% |
| | Tổng | | 667 | | 100,0% | |

![Hình T43-3. Pareto theo thời gian](figures/pareto-thoi-gian-cho-c1.png)

Hình T43-3. Biểu đồ Pareto thời gian chờ tối thiểu theo từng bước (khảo sát thật, C7–C11, n = 11, đọc ngày 01/12/2026).

## Kết luận – Fishbone và Pareto C1

1. **Nguyên nhân gốc:** người bệnh đi tuần tự khám, cận lâm sàng, quay lại bác sĩ và không được báo tiến độ trong lúc chờ; chờ kết quả cận lâm sàng là bước chờ lâu nhất (Pareto theo thời gian: 229/667 phút tối thiểu, 34,3%; BN-01 hơn 60 phút, BN-03 90 phút). Thứ hạng này không đổi khi tính theo cận trên của khoảng và khi bỏ KS-07 (người chọn mức cao ở mọi bước, 255/667 phút).
2. Chờ vào khám đứng thứ hai (26,5%); hai bước đầu cộng 60,9% tổng thời gian chờ tối thiểu. Nguyên nhân liên quan: buổi sáng 8:00–10:00 đông (ĐD-01) và không được báo thời gian chờ (BN-01, BN-02).
3. Pareto theo tần suất (C14) xếp "Đặt lịch / đăng ký" đầu (7/29 lượt chọn) nhưng chờ ở bước này ngắn (C7: chỉ 1/11 người chờ từ 31 phút), nên ưu tiên cải tiến theo thời gian, không theo số lượt được nhắc đến.
4. **Đề xuất:** báo có kết quả và giờ quay lại qua app hoặc tin nhắn, báo số thứ tự và giờ chờ dự kiến (`analysis/to-be-changes.md`, TB-05 và TB-02); với người có bảo hiểm, gửi hồ sơ bảo lãnh tự động ngay khi bác sĩ kết luận xong và cho soạn thuốc song song với bảo lãnh (TB-07 và TB-08; BN-01 chờ khoảng 25 phút để gửi hồ sơ).
5. **Giới hạn:** n = 11, số phút là cận dưới của khoảng chọn sẵn, số trong phỏng vấn do người trả lời nhớ lại; chỉ cho thấy hướng ưu tiên, chưa kết luận mức độ phổ biến.

Nguồn: interviews/notes/ (BN-01, BN-02, BN-03, ĐD-01), khảo sát thật interviews/survey/Data_real.md (n = 11, đọc ngày 01/12/2026), Hình T43-1 (Fishbone C1), Hình T43-2 (Pareto theo tần suất), Hình T43-3 và Bảng T43-1 (Pareto theo thời gian). Chỉ dùng dữ liệu thật.

File gốc chỉnh sửa được (Figma, "Design Dashboard Vinmec"; số hình và bảng ở đây là số tạm theo T43, T54 sẽ đánh lại khi ghép báo cáo): https://www.figma.com/design/AWLErvDGhcEL2txWJAW66C/Design-Dashboard-Vinmec?node-id=4031-7043
