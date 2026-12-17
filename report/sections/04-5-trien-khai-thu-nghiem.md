## 4.5. Triển khai thử nghiệm và giám sát

Ngoài mô phỏng ở Mục 4.4, nhóm kiểm tra hai việc: sơ đồ C1 to-be có chạy được trên một công cụ điều phối quy trình thật hay không, và các KPI của quy trình M2 có tính ra được từ nhật ký sự kiện hay không. Cả hai đều là bản thử trên máy cục bộ, không kết nối hệ thống của Vinmec [1][2].

### 4.5.1. Triển khai thử nghiệm trên Camunda

Nhóm chạy Camunda 8.9.30 (Zeebe, Operate, Tasklist) bằng Docker Compose và deploy trực tiếp file `bpmn/to-be/C1-kham-ngoai-tru.bpmn`, sơ đồ đặt `isExecutable="true"` và có các công việc của người làm là user task [1]. Mỗi lượt khám là một instance của quy trình; người dùng trả lời các câu hỏi rẽ nhánh qua một form do nhóm viết (xem Mục 4.5.2), form không có ô nhập chữ nên không ghi được thông tin cá nhân của người bệnh.

Nhóm chạy thử 7 lượt đại diện cho các nhánh chính của sơ đồ: cấp cứu, nhập viện, chờ kết quả chuyên sâu, chuyển viện, kê đơn và điều chỉnh đơn, hội chẩn có hẹn tái khám, và bảo lãnh trả hết (Bảng 4.7) [2].

**Bảng 4.7. Bảy lượt chạy thử C1 to-be trên Camunda**

| Lượt | Tình huống | Số user task | Kết thúc |
|---|---|---|---|
| 1 | Đã khai hồ sơ trên app, có dấu hiệu cấp cứu | 5 | Đã chuyển cấp cứu |
| 2 | Khách cũ, BHYT, không cận lâm sàng, nhập viện | 7 | Chuyển nội trú |
| 3 | Khách mới, chỉ xét nghiệm, chờ kết quả chuyên sâu | 11 | Đã thông báo kết quả sau |
| 4 | Bảo hiểm tư nhân, từ chối chỉ định, chuyển viện | 10 | Đã chuyển viện |
| 5 | Chẩn đoán hình ảnh rồi chỉ định bổ sung, kê đơn, điều chỉnh đơn một lần | 21 | Ra về, điều trị ngoại trú |
| 6 | Bảo lãnh trực tiếp, hội chẩn, kê đơn, lĩnh thuốc, hẹn tái khám | 21 | Ra về, có hẹn tái khám |
| 7 | Bảo lãnh trực tiếp, không cận lâm sàng, không kê đơn, bảo lãnh trả hết | 8 | Ra về, điều trị ngoại trú |

Nguồn: `app/README.md`, Bảng 4 [2].

Bảy lượt đi qua đủ 33/33 user task, 78/78 phần tử (sự kiện, task, cổng), 41/41 nhánh ra của các cổng điều kiện và 6/6 kết thúc. Cả bảy đều ở trạng thái hoàn tất, không có incident [2]. Trước đó, T50 đã chạy hai ca giả lập khác nhau ở biến `chuyenSau` để xác nhận cổng *Cần chờ kết quả chuyên sâu?* rẽ đúng nhánh trên Operate [1].

![](../../evidence/t50-camunda-operate-ca-a.png)

Hình 4.7. Camunda Operate tô đường đi của một lượt khám C1 to-be (ca A, không chờ kết quả chuyên sâu)

Kết quả này chỉ cho biết sơ đồ chạy được và các nhánh nối đúng. Nó không đo thời gian: các lượt chạy do người dùng bấm tay, không có thời gian xử lý thật. Ba bước tự động của to-be (gửi số thứ tự, báo có kết quả, gửi hồ sơ bảo lãnh) chưa gọi hệ thống nào, và Camunda chạy cục bộ, chưa phân quyền theo vai trò [1][2].

### 4.5.2. Dashboard theo dõi KPI

Nhóm dựng một dashboard bằng React và TypeScript theo wireframe đã thiết kế và bộ KPI của quy trình M2 (đánh giá KPI). Dashboard đọc `data/event_log.csv` và tính trên 30 lượt mô phỏng L01 đến L30; ba lượt dựng từ chứng từ ngoài Vinmec bị loại, giống phần phân tích định lượng ở Chương 3, để số trên dashboard khớp với báo cáo [2]. Màn hình mang nhãn "DỮ LIỆU MÔ PHỎNG", không hiển thị tên hay thông tin cá nhân.

![](../../app/screenshots/dashboard-kpi.png)

Hình 4.8. Màn hình dashboard KPI khám ngoại trú (dữ liệu mô phỏng)

**Bảng 4.8. Giá trị KPI dashboard tính ra từ nhật ký sự kiện mô phỏng**

| KPI | Giá trị | Ghi chú |
|---|---|---|
| Tổng thời gian một lượt | 164 phút (n = 30) | Khớp thời gian chu kỳ ở phần phân tích định lượng |
| Chờ khám trung bình theo M2 | 41,1 phút (n = 30) | Từ hết tiếp đón đến lúc vào khám |
| Chờ kết quả cận lâm sàng | 58,7 phút (n = 18) | Khoảng chờ lâu nhất |
| Chờ duyệt bảo lãnh | 26,3 phút, tối đa 37 (n = 9) | Chỉ các lượt có bảo lãnh |
| Tỉ lệ thời gian chờ | 54% | Cách tính của wireframe dashboard; phân tích định lượng của nhóm ra 49,8% |
| Tỉ lệ no-show | Chưa có dữ liệu | Nhật ký chỉ ghi người đã đến khám |

Nguồn: `app/README.md`, Bảng 2 [2].

Tỉ lệ thời gian chờ ở đây (tổng phút chờ chia tổng thời gian mọi lượt) khác cách tính ở phần phân tích định lượng (trung bình tỉ lệ của từng lượt, có cộng phút di chuyển), nên dashboard ra 54% (53,7%) còn phần phân tích định lượng ra 49,8%; hai con số không mâu thuẫn. Báo cáo dùng 49,8% khi nói về tỉ lệ thời gian chờ của một lượt khám [2]. Dashboard cũng chưa đặt số to-be cạnh số as-is, vì as-is của mô phỏng SimPy (chu kỳ 205,5 phút) khác as-is tính từ nhật ký (164 phút): hai nguồn mô phỏng dùng giả định khác nhau.

Dashboard có bốn bộ lọc: khoảng thời gian, hình thức đặt lịch (có hẹn hoặc đến trực tiếp), có hay không bảo lãnh và có hay không cận lâm sàng. Mỗi khối ghi rõ n, n dưới 5 có nhãn "mẫu nhỏ". Bộ 30 kiểm thử tự động của app so từng giá trị với cách tính trong spec và so form với sơ đồ BPMN [2]. Khi nhật ký mô phỏng được thay bằng số đo thật, cần cập nhật lại các giá trị mong đợi trong kiểm thử.

## Tài liệu tham khảo (Mục 4.5)

1. Nhóm đồ án. *Camunda 8 cho demo IE203 – Vinmec* và *Hướng dẫn deploy và kiểm thử C1 to-be trên Camunda 8 (T50)* `infra/README.md`, `infra/camunda/README.md`.
2. Nhóm đồ án. *Dashboard KPI và form task demo (T53)* `app/README.md`; *Kịch bản demo Camunda và dashboard (T57)* `docs/demo-script.md`.
