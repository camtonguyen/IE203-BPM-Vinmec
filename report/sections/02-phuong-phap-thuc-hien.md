# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ PHƯƠNG PHÁP THỰC HIỆN

> Người viết: Nguyễn Thị Tường Vy (26410158), task T55. **Bản nháp ngày 13/12/2026**, tổng hợp từ tài liệu của nhóm trong
> kho mã nguồn: `report/KE-HOACH.md`, `docs/`, `interviews/`, `data/`, `bpmn/`, `analysis/`, `simulation/`, `infra/`,
> `design/` và `scripts/`, đối chiếu với repo ngày 13/12/2026 (đến PR #116). Số thứ tự tài liệu tham khảo [n] ở cuối chương,
> khi ghép vào `report.docx` sẽ đánh lại theo danh mục chung. Tên bảng đặt trên bảng, tên hình đặt dưới hình.

Chương này trình bày cơ sở lý thuyết và cách nhóm thực hiện đề tài, từ xác định quy trình, thu thập dữ liệu, mô hình hóa, phân tích đến thiết kế quy trình cải tiến. Vì nhóm không truy cập được dữ liệu nội bộ của bệnh viện, chương cũng nêu rõ từng nguồn dữ liệu là dữ liệu thật, dữ liệu mô phỏng hay giả định, và cách nhóm tránh diễn giải vượt quá bằng chứng đang có.

## 2.1. Cách tiếp cận chung

### 2.1.1. Vòng đời quản trị quy trình nghiệp vụ

Nhóm thực hiện đề tài theo vòng đời quản trị quy trình nghiệp vụ (BPM) của Dumas và cộng sự [1], gồm các giai đoạn: xác định quy trình, khám phá và mô hình hóa hiện trạng, phân tích, thiết kế lại, triển khai và giám sát. Bảng 2.1 cho thấy từng giai đoạn tương ứng với việc nhóm đã làm và nơi trình bày kết quả; Hình 2.1 tóm tắt luồng thực hiện.

**Bảng 2.1. Các giai đoạn vòng đời BPM và công việc tương ứng của nhóm**

| **Giai đoạn**                    | **Việc nhóm thực hiện**                                                              | **Kỹ thuật, công cụ**                                      | **Trình bày ở** |
|--------------|------------------------|--------------------|--------------|
| Xác định quy trình               | Liệt kê và mô tả 10 quy trình của khu khám ngoại trú; chọn C1 và C3 để phân tích sâu | Kiến trúc quy trình 3 tầng; mẫu mô tả quy trình            | Chương 3        |
| Khám phá, mô hình hóa hiện trạng | Dựng sơ đồ as-is cho 6 quy trình (C1, C3, M1, M3, S1, S3)                            | BPMN 2.0; Camunda Modeler; kiểm tra tự động và review chéo | Chương 4        |
| Phân tích                        | Phân tích giá trị gia tăng, lãng phí, nguyên nhân, thời gian, chất lượng, chi phí    | VA/BVA/NVA; fishbone; Pareto; PM4Py; journey map           | Chương 5        |
| Thiết kế lại                     | Đề xuất to-be cho C1 và C3 từ các điểm đau có bằng chứng                             | Heuristic thiết kế lại quy trình; mô phỏng SimPy           | Chương 6        |
| Triển khai                       | Chạy thử mô hình to-be trên bộ máy quy trình                                         | Camunda 8 (Docker)                                         | Chương 7        |
| Giám sát                         | Thiết kế dashboard theo dõi KPI của khu khám ngoại trú                               | Wireframe; React                                           | Chương 8        |

*Nguồn: nhóm tổng hợp, theo vòng đời BPM trong [1].*

![Quy trình thực hiện đề tài](../assets/hinh-2-1-quy-trinh-thuc-hien.png)

Hình 2.1. Quy trình thực hiện đề tài

*Nguồn: nhóm xây dựng.*

### 2.1.2. Nguyên tắc làm việc với dữ liệu

Ba nguyên tắc dưới đây áp dụng cho mọi bước của đề tài:

-   **Truy được nguồn.** Mỗi thông tin lấy từ bên ngoài đều ghi đường dẫn, ngày cập nhật của trang và ngày truy cập. Mọi con số trong báo cáo truy ngược được về thư mục data/, analysis/ hoặc simulation/ của kho mã nguồn; khi cần sửa thì sửa ở nguồn, không sửa tay trong chương.

-   **Tách dữ liệu thật, mô phỏng và giả định.** Dữ liệu mô phỏng và giả định được lưu ở tệp riêng, gắn nhãn rõ và không dùng làm bằng chứng về điểm nghẽn tại Vinmec. Khi có kết quả tính từ dữ liệu mô phỏng, báo cáo luôn ghi là kết quả mô phỏng.

-   **Ẩn danh.** Nhóm không thu thập tên, chẩn đoán, hồ sơ bệnh án hay giấy tờ của người bệnh (mục 2.7).

### 2.1.3. Thời gian và tổ chức thực hiện

Đề tài thực hiện trong 4 tuần, từ 16/11/2026 đến 14/12/2026, do 6 thành viên đảm nhiệm với tổng khối lượng kế hoạch khoảng 190 giờ. Bảng 2.2 tóm tắt trọng tâm từng tuần.

**Bảng 2.2. Kế hoạch thực hiện theo tuần**

| **Tuần** | **Thời gian**      | **Trọng tâm**                                                                                                                                                    |
|--------|----------------|------------------------------------------------|
| 1        | 16/11 – 22/11/2026 | Dựng kho mã nguồn và kiểm tra tự động; thu thập bằng chứng công khai; mô tả 10 quy trình; bộ câu hỏi phỏng vấn và biểu mẫu khảo sát; mẫu báo cáo                 |
| 2        | 23/11 – 29/11/2026 | Phỏng vấn; phát khảo sát; ghi thời gian thực tế (chưa thực hiện được, mục 2.2.6); customer journey map; sơ đồ BPMN C1 và M3; chuẩn bị môi trường Camunda, Python |
| 3        | 30/11 – 06/12/2026 | BPMN C3, M1, S1, S3; review ký hiệu; phân tích VA/BVA/NVA, fishbone, Pareto; định lượng bằng PM4Py; thiết kế to-be                                               |
| 4        | 07/12 – 13/12/2026 | Mô phỏng as-is và to-be; triển khai Camunda; dashboard; chi phí; viết các chương, ghép báo cáo, slide                                                            |

*Nguồn: kế hoạch tổng của nhóm (report/KE-HOACH.md).*

Nhóm quản lý công việc trên GitHub: mỗi công việc là một issue, mỗi người làm trên nhánh riêng và gửi pull request vào nhánh chính, mỗi pull request cần ít nhất một người review. Hệ thống kiểm tra tự động (CI) chạy ở mỗi lần gửi mã, gồm kiểm tra tính hợp lệ của tệp BPMN và số cổng điều kiện, kiểm tra liên kết trong tài liệu, kiểm tra định dạng event log ẩn danh và chặn mọi tệp ghi âm.

## 2.2. Phạm vi khảo sát và phương pháp thu thập dữ liệu

Mục này nêu phạm vi khảo sát và cách nhóm thu thập dữ liệu. Bộ câu hỏi phỏng vấn (T18) và phiếu khảo sát (T19) được chuẩn bị trong tuần 1; phỏng vấn và phát khảo sát (T24, T25, T26) diễn ra trong tuần 2 và đầu tuần 3; các biên bản được chuẩn hóa và tổng hợp ở T29.

### 2.2.1. Phạm vi khảo sát

Phạm vi khảo sát cụ thể hóa phạm vi đề tài ở mục 1.5 thành những gì nhóm thực sự đi thu thập dữ liệu, gồm bốn điểm.

**Địa điểm và loại hình.** Khu khám ngoại trú của Bệnh viện Đa khoa Quốc tế Vinmec Central Park, TP. Hồ Chí Minh. Câu hỏi bám theo lượt khám ngoại trú từ đặt lịch đến nhận thuốc (quy trình C1) và phần thanh toán, bảo lãnh bảo hiểm (C3); các câu về hội chẩn và chuyển viện chỉ hỏi nhân viên y tế ở mức mô tả cách làm chung. Nhóm không khảo sát nội trú, cấp cứu, phẫu thuật, tiêm chủng hay các cơ sở khác của hệ thống; thông tin chung của hệ thống chỉ dùng làm tài liệu tham khảo.

**Đối tượng.** Người bệnh và người nhà đi cùng đã khám ngoại trú tại Vinmec (phỏng vấn và khảo sát), cùng nhân viên y tế của khu khám (bác sĩ, điều dưỡng). Bộ câu hỏi còn có phần cho nhân viên tiếp đón, thu ngân, bảo hiểm, kỹ thuật viên, dược sĩ và quản lý, nhưng các nhóm này chưa phỏng vấn được (Bảng 2.3). Nhóm không chọn mẫu ngẫu nhiên: người tham gia là những người nhóm tiếp cận được, nên kết quả chỉ mô tả trải nghiệm của họ, không đại diện cho toàn bộ người bệnh của Vinmec.

**Thời gian.** Bộ câu hỏi và phiếu khảo sát hoàn thành đến 22/11/2026. Các buổi phỏng vấn diễn ra từ 27/11 đến 03/12/2026; 11 phản hồi khảo sát đều được gửi ngày 30/11/2026 và được đọc ngày 01/12/2026; biên bản giả định về thu ngân, bảo hiểm lập ngày 08/12/2026 sau khi bệnh viện từ chối phỏng vấn.

**Quy mô và điều kiện tham gia.** Bảng 2.3 so sánh kế hoạch với thực tế. Số buổi thực tế thấp hơn kế hoạch và chưa đủ để kết luận đã bão hòa thông tin; phần thanh toán, bảo lãnh chưa có người trong cuộc nào trả lời, nên nhận định về C3 chủ yếu dựa vào lời kể của người bệnh và giả định của nhóm. Người tham gia được hỏi chấp thuận trước khi hỏi; khảo sát chỉ đề nghị điền sau khi người bệnh khám xong; nhóm không thu tên, số điện thoại, mã bệnh nhân hay thông tin bệnh án (mục 2.7).

**Bảng 2.3. Phạm vi và quy mô thu thập: kế hoạch và thực tế**

| **Đối tượng** | **Hình thức** | **Kế hoạch** | **Thực tế** | **Ghi chú** |
|---|---|---|---|---|
| Người bệnh, người nhà | Phỏng vấn | 15–20 | 3 | PV-BN-01 đến PV-BN-03; không tính PV-BN-04 (mô phỏng) |
| Người bệnh, người nhà | Khảo sát Google Form | tối thiểu 30 | 11 | 4 người bệnh, 7 người nhà; dữ liệu đọc ngày 01/12/2026 |
| Bác sĩ | Phỏng vấn | 2–3 | 1 | PV-BS-01 |
| Điều dưỡng | Phỏng vấn | 3–4 | 1 | PV-ĐD-01 |
| Tiếp đón, thu ngân | Phỏng vấn | 3–4 | 0 | Bệnh viện từ chối qua email |
| Bảo hiểm | Phỏng vấn | 1–2 | 0 | Bệnh viện từ chối; PV-TN-01 chỉ là giả định của nhóm |
| Kỹ thuật viên xét nghiệm, chẩn đoán hình ảnh | Phỏng vấn | 2–3 | 0 | Chưa có buổi nào |
| Dược sĩ | Phỏng vấn | 2 | 0 | Chưa có buổi nào |
| Quản lý | Phỏng vấn | 2–3 | 0 | Chưa có buổi nào |

*Nguồn: interviews/summary.md (Bảng 2) và interviews/survey/Data_real.md.*

### 2.2.2. Tổng quan các nguồn dữ liệu

Do không có quyền truy cập hệ thống thông tin của bệnh viện (HIS) và hồ sơ bệnh án, nhóm kết hợp nhiều nguồn ngoài và đối chiếu chúng với nhau. Bảng 2.4 liệt kê từng nguồn, quy mô thực hiện được và độ tin cậy.

**Bảng 2.4. Các nguồn dữ liệu của đề tài**

| **Nguồn**                                                                           | **Mục đích**                                      | **Quy mô thực hiện**                                      | **Tính chất, độ tin cậy**                                                        |
|---------------|----------------|----------------------|---------------------|
| Bằng chứng công khai (trang của Vinmec, văn bản pháp luật, bảng giá, sơ đồ tổ chức) | Dựng mô tả, BPMN as-is; lấy tham số cho mô phỏng  | Mỗi nguồn ghi URL, ngày cập nhật, ngày truy cập           | Dữ liệu thật. Cao với trang chính thức; thấp với bài của bên thứ ba              |
| Phỏng vấn người bệnh (BN-01 đến BN-03)                                              | Thứ tự các bước, điểm đau, thời gian ước lượng    | 3 buổi, qua điện thoại, 20 đến 30 phút                    | Dữ liệu thật. Thấp đến trung bình (nhớ lại)                                      |
| Phỏng vấn nhân viên y tế (BS-01, ĐD-01)                                             | Cách làm việc, số liệu ước lượng                  | 2 buổi ngày 03/12/2026: 1 bác sĩ, 1 điều dưỡng            | Dữ liệu thật. Thấp đến trung bình (mỗi vai trò một người)                        |
| Biên bản thu ngân, bảo hiểm, tổng đài (PV-TN-01)                                    | Giả định thống nhất cho C3                        | Không phỏng vấn được; bệnh viện từ chối                   | Giả định của nhóm, không phải lời của nhân viên Vinmec                           |
| Khảo sát người bệnh (Google Form)                                                   | Thời gian chờ theo khoảng, mức hài lòng, điểm đau | 11 phản hồi tính đến 01/12/2026 (mục tiêu: 30)            | Dữ liệu thật. Mẫu nhỏ, không ngẫu nhiên                                          |
| Dữ liệu dựng thử: 30 dòng khảo sát (MP-01 đến MP-30), biên bản BN-04                | Thử cách tổng hợp, vẽ journey map                 | 30 dòng và 1 biên bản                                     | Mô phỏng, không dùng làm bằng chứng                                              |
| Event log thời gian khám                                                            | Tính thời gian chu kỳ, tỉ lệ chờ, chi phí         | 33 lượt (L01 đến L33), 338 dòng; phân tích 30 lượt Vinmec | Mô phỏng, chỉ minh họa phương pháp                                               |
| Đơn giá nhân công và giá dịch vụ                                                    | Tính chi phí nhân công mỗi lượt                   | 8 vai trò nhân công, 8 dịch vụ                            | Lấy từ tin tuyển dụng và bảng giá niêm yết, không phải lương, chi phí của Vinmec |

*Nguồn: nhóm tổng hợp từ thư mục interviews/, data/ và evidence/ của kho mã nguồn.*

### 2.2.3. Bằng chứng công khai

Nhóm thu thập thông tin công khai về quy trình khám, đặt lịch qua tổng đài, website và ứng dụng MyVinmec, thủ tục bảo hiểm, giờ làm việc, bảng giá dịch vụ và sơ đồ tổ chức. Nguồn chính thức của Vinmec được ưu tiên; bài viết của bên thứ ba chỉ dùng khi không có nguồn chính thức và được đánh dấu là nguồn yếu. Khi hai nguồn mâu thuẫn, nhóm chốt theo nguồn chính thức mới nhất và ghi lại lý do (ví dụ giờ khám ngoại trú theo trang giờ làm việc của Vinmec cập nhật 19/10/2026 thay vì bảng giờ trên trang trung gian).

### 2.2.4. Phỏng vấn

**Thiết kế bộ câu hỏi (T18).** Bộ câu hỏi gồm 42 câu: 10 câu định tính (QL01–QL10) và 10 câu định lượng (QN01–QN10), mỗi loại gồm 5 câu có cấu trúc (đáp án chọn sẵn) và 5 câu không cấu trúc (trả lời mở); 2 câu dự phòng (DP01–DP02); và 20 câu về hội chẩn, chuyển viện (QLHC01–QLHC10, QNHC01–QNHC10) cũng chia theo cùng cách. Mỗi câu gắn thẻ đối tượng phù hợp trong 8 nhóm: người bệnh, nhân viên tiếp đón và thu ngân, nhân viên bảo hiểm, điều dưỡng, bác sĩ, kỹ thuật viên cận lâm sàng, dược sĩ và quản lý. Câu hỏi bám theo quy trình tham chiếu tám bước từ đặt lịch đến nhận thuốc, dựng từ hướng dẫn quy trình khám bệnh của Bộ Y tế [8] và trang quy trình của Vinmec [11]; bảng này được ghi rõ là giả định, cần xác nhận khi phỏng vấn.

**Kịch bản và nguyên tắc hỏi.** Mỗi buổi chọn 8 đến 12 câu phù hợp với đối tượng, riêng người bệnh chỉ hỏi 5 đến 7 câu. Buổi phỏng vấn đi theo trình tự: mở đầu và xin chấp thuận, khởi động, mô tả quy trình bằng câu định tính, thu số liệu bằng câu định lượng, đào sâu bằng câu hỏi dò, tổng kết để xác nhận lại. Nhóm hỏi câu mở trước, câu đóng sau; không gợi ý đáp án, không phê bình cách làm hiện tại; yêu cầu người trả lời kể một lần khám gần nhất cụ thể thay vì nói chung chung [2]. Với câu định lượng, nếu người trả lời không nhớ chính xác thì ghi khoảng giá trị (thấp nhất, thường gặp, cao nhất) và đánh dấu là ước lượng. Kế hoạch là mỗi buổi có một người hỏi và một người ghi biên bản; thực tế mỗi buổi do một thành viên vừa hỏi vừa ghi.

**Ghi biên bản (T29).** Biên bản theo mẫu thống nhất, đặt mã buổi theo cú pháp PV-[đối tượng]-[số thứ tự] (ví dụ PV-BN-01), ghi mã câu hỏi, trả lời tóm tắt, ví dụ cụ thể và phát hiện ban đầu; hoàn thiện trong 24 giờ. Biên bản chỉ ghi vai trò của người được hỏi, không ghi tên. Việc chuẩn hóa và tổng hợp các biên bản được nêu ở mục 2.2.8. Chỉ ghi âm khi người được hỏi đồng ý, và tệp ghi âm không được đưa vào kho mã nguồn.

**Thực tế thực hiện (T24, T25, T26).** Kế hoạch ban đầu gợi ý 15 đến 20 người bệnh và nhiều nhân viên thuộc từng bộ phận. Thực tế nhóm phỏng vấn được 5 buổi với người thật, đều qua điện thoại: 3 người bệnh ngày 27 và 28/11/2026, 1 bác sĩ và 1 điều dưỡng ngày 03/12/2026 (Bảng 2.5). Nhóm gửi email xin phỏng vấn thu ngân, bộ phận bảo hiểm và tổng đài của Vinmec Central Park; bệnh viện trả lời chưa thể cung cấp vì thuộc phạm vi bảo mật và vận hành nội bộ. Vì vậy nhóm lập biên bản PV-TN-01 gồm các giả định, mỗi giả định ghi mức căn cứ: **nguồn** (trang chính thức của Vinmec nói đúng ý đó), **lời kể** (suy từ phỏng vấn hoặc khảo sát, độ tin cậy thấp) hoặc **giả định của nhóm** (chưa có nguồn nào nói). Biên bản này dùng để thống nhất tham số giữa các sơ đồ, không phải bằng chứng thực nghiệm.

**Bảng 2.5. Các buổi phỏng vấn và biên bản**

| **Mã** | **Đối tượng**                           | **Ngày**   | **Hình thức, thời lượng** | **Người hỏi** | **Tính chất** |
|---------|-------------------|-----------|--------------|----------|-----------|
| BN-01  | Người bệnh                              | 27/11/2026 | Điện thoại, 26 phút       | Tú Phương     | Thật          |
| BN-02  | Người bệnh                              | 28/11/2026 | Điện thoại, 30 phút       | Tú Phương     | Thật          |
| BN-03  | Người bệnh, có người nhà trả lời cùng   | 28/11/2026 | Điện thoại, 20 phút       | Tú Phương     | Thật          |
| BN-04  | Người bệnh nước ngoài (tình huống dựng) | –          | Không có buổi phỏng vấn   | Tú Phương     | Mô phỏng      |
| BS-01  | Bác sĩ khám ngoại trú                   | 03/12/2026 | Điện thoại, 10 phút       | Tường Vy      | Thật          |
| ĐD-01  | Điều dưỡng khoa khám bệnh               | 03/12/2026 | Điện thoại, 35 phút       | Tường Vy      | Thật          |
| TN-01  | Thu ngân, bảo hiểm, tổng đài            | 08/12/2026 | Không thực hiện được      | Duy Phúc      | Giả định      |

*Nguồn: interviews/notes/ của kho mã nguồn. Tên người hỏi viết tắt theo tên thành viên nhóm. Mã đầy đủ của biên bản có tiền tố PV- (ví dụ PV-BN-01).*

### 2.2.5. Khảo sát người bệnh

Nhóm dựng phiếu khảo sát trên Google Form (T19), ẩn danh, thời gian trả lời khoảng 8 phút, chỉ đề nghị điền sau khi người bệnh hoàn tất khám để không ảnh hưởng việc khám chữa bệnh. Phiếu có câu chấp thuận tham gia và 21 câu chia thành bốn phần (Bảng 2.6). Câu hỏi về mức đồng ý và mức hài lòng dùng thang 5 mức kèm lựa chọn "Không áp dụng"; thời gian chờ từng bước dùng các khoảng chọn sẵn để người trả lời không phải nhớ chính xác từng phút; câu 20 hỏi khả năng giới thiệu theo thang 0 đến 10 theo tinh thần chỉ số NPS [6]. Phiếu tham khảo hướng dẫn khảo sát hài lòng người bệnh của Bộ Y tế [10] và thang đo chất lượng dịch vụ SERVQUAL [5], và được đối chiếu với các câu phỏng vấn nhóm người bệnh (ví dụ câu 3–4 với QL01, câu 12–13 với QN10, câu 17–18 với QL07).

**Bảng 2.6. Cấu trúc phiếu khảo sát người bệnh**

| **Phần**                     | **Câu** | **Nội dung**                                                                                                  | **Thang đo**                    |
|----------------|---------|------------------------------|-----------------|
| 1\. Thông tin chung          | 1–6     | Vai trò, số lần khám, hình thức đến, kênh đặt lịch, hình thức thanh toán, dịch vụ đã dùng                     | Lựa chọn một hoặc nhiều đáp án  |
| 2\. Thời gian chờ            | 7–14    | Thời gian chờ từng bước, tổng thời gian có mặt, số lần xếp hàng, các điểm phải chờ                            | Khoảng thời gian chọn sẵn       |
| 3\. Trải nghiệm và thông tin | 15–16   | Mức đồng ý với 6 nhận định; mức hài lòng với 6 nội dung                                                       | Thang 5 mức, có "Không áp dụng" |
| 4\. Ý kiến                   | 17–21   | Bước tốn thời gian nhất (chọn tối đa 2), khó khăn, điều muốn thay đổi, khả năng giới thiệu, khả năng quay lại | Lựa chọn, câu mở, thang 0–10    |

*Nguồn: interviews/survey/questions.md.*

Mục tiêu của nhóm là tối thiểu 30 phản hồi (T26). Tại thời điểm đọc dữ liệu ngày 01/12/2026 mới có 11 phản hồi, gồm 4 người bệnh và 7 người nhà đi cùng, tất cả được gửi trong ngày 30/11/2026, thu qua mạng, không chọn ngẫu nhiên và được gán mã KS-01 đến KS-11. Phiếu không hỏi cơ sở khám, nên không loại trừ được phản hồi về cơ sở khác của hệ thống Vinmec. Nhóm cũng dựng thử 30 dòng khảo sát mô phỏng (tiền tố MP-) để kiểm tra cách tổng hợp và vẽ journey map khi chưa có đủ phản hồi thật. Hai bộ dữ liệu được lưu ở hai tệp riêng và không bao giờ gộp với nhau; chỉ dữ liệu thật được dùng làm bằng chứng.

### 2.2.6. Ghi nhận thời gian và event log

Để đo thời gian từng bước, nhóm thiết kế event log theo định dạng quen thuộc trong khai phá quy trình: mỗi dòng là một hoạt động của một lượt khám, gồm mã lượt ẩn danh (L01, L02, ...), tên hoạt động lấy từ một danh mục thống nhất, thời điểm bắt đầu và kết thúc chính xác đến phút, vai trò thực hiện và ghi chú bối cảnh. Hướng dẫn ghi có các quy tắc chính: ghi theo giờ đồng hồ tại chỗ; ghi thời gian chờ thành hoạt động riêng vì đây là dữ liệu quan trọng nhất để tìm lãng phí; ghi hai dòng cho hoạt động lặp lại như hai lần thanh toán; ghi các hoạt động song song bằng các dòng chồng giờ; không ghi tên người, hồ sơ hay chẩn đoán.

Kế hoạch yêu cầu quan sát và ghi ít nhất ba lượt khám thực tế, nhưng **mục tiêu này chưa đạt**: nhóm không quan sát trực tiếp được lượt khám nào tại Vinmec. Ngày 08/12/2026, nhóm hỏi qua mạng xã hội để xin ghi thời gian ba lượt khám tại Vinmec, nhưng người được hỏi không đồng ý đưa thông tin vào đề tài nên nhóm không sử dụng. Do đó event_log.csv là **dữ liệu mô phỏng** gồm hai phần:

-   **L01–L30:** giả lập theo các thông tin Vinmec công bố (giờ khám 07:30–12:00 và 13:00–16:30; mỗi lượt khám trung bình khoảng 30 phút; xét nghiệm đơn giản chờ 1 đến 2 giờ; bảo lãnh bảo hiểm 15 đến 45 phút), các khoảng thời gian còn lại là giả định của nhóm; tệp được sinh bằng một script có thể chạy lại.

-   **L31–L33:** dựng từ vài mốc giờ in trên chứng từ của ba lượt khám ngoài Vinmec (hai bệnh viện công, một phòng khám tư) với sự đồng ý của người đứng tên; chỉ giờ trong ngày là lấy từ chứng từ, thứ tự các bước và các giờ còn lại là giả định. Nhóm không lưu ảnh chứng từ, tên, tên cơ sở, chẩn đoán hay hình thức chi trả. Khi phân tích Vinmec, ba lượt này bị loại, chỉ còn 30 lượt.

Hệ quả là kết quả tính từ event log chỉ minh họa cách đo và cách phân tích; chúng không chứng minh Vinmec Central Park có điểm nghẽn đó. Nhóm đối chiếu các khoảng thời gian trong log với ba lời kể của người bệnh nhưng không dùng lời kể để chỉnh log, vì lời kể là ký ức và độ tin cậy thấp.

### 2.2.7. Đơn giá nhân công và giá dịch vụ

Để tính chi phí, nhóm lấy mức lương của 8 vai trò từ tin tuyển dụng (truy cập 04/12/2026), mỗi vai trò dùng một tin có ghi mức lương; đơn giá theo giờ bằng trung bình của mức thấp nhất và cao nhất chia cho 208 giờ mỗi tháng (48 giờ mỗi tuần nhân 52 tuần chia 12 tháng, là giả định của nhóm). Đây không phải lương của Vinmec, vì tin tuyển dụng của Vinmec chỉ ghi "thỏa thuận" hoặc "cạnh tranh", và chưa tính bảo hiểm, thưởng hay chi phí gián tiếp, nên kết quả là cận dưới. Giá dịch vụ lấy từ bảng giá niêm yết của Vinmec Central Park áp dụng từ 14/10/2025; đó là số tiền người bệnh trả chứ không phải chi phí của bệnh viện nên không cộng vào chi phí nguồn lực.

### 2.2.8. Chuẩn hóa và đối chiếu dữ liệu thu thập

Biên bản của 7 buổi (5 phỏng vấn thật, 1 mô phỏng, 1 giả định) được chuẩn hóa theo cùng một mẫu và tổng hợp trong một tệp chung (T29). Việc chuẩn hóa có bốn quy tắc:

-   **Mỗi ý gắn mã buổi.** Mọi ý và số liệu trong bản tổng hợp ghi kèm mã buổi (PV-BN-01...) để truy ngược về biên bản gốc.
-   **Tách thật, mô phỏng, giả định.** Biên bản PV-BN-04 mang nhãn dữ liệu mô phỏng và PV-TN-01 là giả định của nhóm; hai biên bản này không tính vào bất kỳ số đếm hay số liệu phỏng vấn nào, và nội dung PV-TN-01 chỉ nằm ở một mục riêng.
-   **Ghi mức tin cậy của số liệu.** Số liệu định lượng đều do người trả lời nhớ lại, nên ghi theo ba mốc (nhỏ nhất, thường gặp, lớn nhất) kèm mức tin cậy thấp hoặc trung bình. Điểm nghẽn được xếp theo số buổi thật nêu ra; ý do người ghi tự rút ra từ câu trả lời được đánh dấu riêng.
-   **Giữ các điểm chưa thống nhất.** Khi các buổi nói khác nhau, nhóm không chọn một phía mà ghi thành việc cần xác minh. Ví dụ điều dưỡng cho biết kết quả xét nghiệm máu có sau vài giờ đến khoảng 24 giờ, trong khi người bệnh kể 60 đến 90 phút.

Bản tổng hợp gồm chín bảng: danh sách buổi, so sánh kế hoạch với thực tế, tổng hợp định tính theo câu hỏi, tổng hợp định lượng, quy trình as-is hợp nhất theo tám bước, điểm nghẽn, đề xuất của người được phỏng vấn, các điểm cần xác minh và danh mục kiểm tra. Các bảng này là đầu vào của phân tích định tính (mục 2.5.1) và của việc đối chiếu sơ đồ as-is với lời kể.

*Nguồn: interviews/summary.md, interviews/notes/.*

## 2.3. Xác định và mô tả quy trình

Nhóm lập kiến trúc quy trình ba tầng theo bức tranh quy trình (process landscape) của Dumas và cộng sự [1]: tầng quản lý (M1–M3), tầng cốt lõi (C1–C4) và tầng hỗ trợ (S1–S3), tổng cộng 10 quy trình. Mỗi quy trình được mô tả theo một mẫu chung gồm loại quy trình, nguồn bằng chứng, các bên tham gia, khách hàng của quy trình, các bước, các kết quả có thể xảy ra và các cổng điều kiện dự kiến.

Nguồn dựng mô tả gồm ba nhóm. Thứ nhất là các trang hướng dẫn công khai của Vinmec về quy trình khám chữa bệnh, đặt lịch, thủ tục bảo hiểm và giờ làm việc, trong đó trang quy trình khám chữa bệnh [11] là nguồn chính. Thứ hai là văn bản pháp luật và quy định của Bộ Y tế, như hướng dẫn quy trình khám bệnh tại khoa khám bệnh [8] và bộ tiêu chí chất lượng bệnh viện [9]. Thứ ba là sơ đồ tổ chức của Vinmec Central Park do nhóm dựng lại từ tài liệu công bố và tin tuyển dụng. Các mô tả được review chéo theo rubric trước khi dùng để vẽ sơ đồ.

Nhóm chọn **C1 Khám ngoại trú** làm quy trình trọng tâm vì đây là quy trình cốt lõi có nhiều bên tham gia và nhiều điểm chờ, và chọn **C3 Thanh toán, bảo lãnh bảo hiểm** vì đây là nơi người bệnh phải đến quầy nhiều lần và chờ kết quả bảo lãnh. Các quy trình còn lại được mô tả, và một số được mô hình hóa ở mức as-is (mục 2.4).

## 2.4. Mô hình hóa quy trình bằng BPMN 2.0

### 2.4.1. Ký hiệu, công cụ và quy ước

Nhóm dùng BPMN 2.0 [3], chuẩn của Object Management Group, vì ký hiệu này được dùng rộng rãi để mô tả quy trình và các mô hình có thể thực thi trên bộ máy quy trình như Camunda. Sơ đồ được vẽ và chỉnh bằng Camunda Modeler; sơ đồ kiến trúc ba tầng vẽ bằng draw.io; ảnh PNG xuất ra cho từng sơ đồ và lưu cùng tệp .bpmn. Các quy ước chung của nhóm gồm:

-   Bên ngoài tổ chức (người bệnh, công ty bảo hiểm) là pool; vai trò nội bộ (lễ tân, điều dưỡng, bác sĩ, thu ngân, kỹ thuật viên, nhà thuốc) là lane.

-   Công việc đặt tên theo dạng động từ cộng đối tượng; sự kiện đặt tên theo trạng thái hoặc sự kiện; cổng tách có tên dạng câu hỏi kết thúc bằng dấu hỏi, các nhánh ra đều có nhãn.

-   Mỗi sơ đồ có nhiều hơn 7 cổng điều kiện và có cặp cổng song song tách và gộp; khoảng chờ không vẽ thành công việc: chờ phản hồi từ bên ngoài (như kết quả bảo lãnh) vẽ bằng sự kiện bắt (catch event), các khoảng chờ khác được đo trong event log.

Sơ đồ as-is được dựng từ mô tả quy trình đã review, các lời kể của người bệnh và nhân viên, và các giả định của PV-TN-01. Bảng 2.7 liệt kê các sơ đồ đã dựng.

**Bảng 2.7. Các sơ đồ BPMN của đề tài**

| **Quy trình**                      | **Loại** | **Số công việc** | **Số cổng XOR/OR/sự kiện** | **Cổng song song (tách/gộp)** |
|-----------------------|---------|-----------|-----------|-------------------|
| C1 Khám ngoại trú                  | As-is    | 31               | 27                         | 1 / 1                         |
| C3 Thanh toán, bảo lãnh bảo hiểm   | As-is    | 23               | 26                         | 1 / 1                         |
| M1 Lập lịch bác sĩ                 | As-is    | 19               | 15                         | 1 / 1                         |
| M3 Quản lý sự cố y khoa            | As-is    | 27               | 16                         | 2 / 2                         |
| S1 Cấp phát thuốc ngoại trú        | As-is    | 22               | 17                         | 1 / 1                         |
| S3 Tiếp nhận, giải quyết khiếu nại | As-is    | 25               | 19                         | 1 / 1                         |
| C1 Khám ngoại trú                  | To-be    | 36               | 31                         | 2 / 2                         |
| C3 Thanh toán, bảo lãnh bảo hiểm   | To-be    | 22               | 29                         | 2 / 2                         |

*Nguồn: kết quả chạy scripts/check_bpmn.py trên thư mục bpmn/ của kho mã nguồn.*

### 2.4.2. Kiểm tra chất lượng sơ đồ

Vì sơ đồ sai ký hiệu bị trừ điểm, nhóm kiểm tra theo ba lớp. Lớp thứ nhất là script check_bpmn.py chạy trong CI, kiểm tra tệp XML hợp lệ, đếm cổng và tìm cặp tách, gộp. Lớp thứ hai là script lint_bpmn_ky_hieu.py soát 13 lỗi cấu trúc (K1–K13), như cổng vừa tách vừa gộp, công việc có nhiều luồng vào hoặc ra mà không qua cổng, phần tử cụt hoặc không tới được điểm kết thúc, tách song song nhưng gộp loại trừ, thiếu tên hay nhãn nhánh, phần tử chồng nhau. Lớp thứ ba là review thủ công theo 8 tiêu chí (N1–N8) về cách đặt tên, quy ước pool và lane, nhãn thông điệp và đồng bộ kiểu dáng, kèm review chéo giữa các thành viên (đọc tệp XML và đối chiếu với mô tả quy trình). Ở lần soát gần nhất trên nhánh chính, script không báo điểm nào cần xem lại ở tám sơ đồ trong Bảng 2.7.

## 2.5. Phương pháp phân tích

### 2.5.1. Phân tích định tính

**Giá trị gia tăng.** Mỗi bước được xếp vào một trong ba loại theo cách nhìn của người bệnh [1]. Bước **VA** (tạo giá trị) là bước người bệnh sẵn lòng trả tiền và đưa họ tới kết quả cần, như khám, cận lâm sàng, đọc kết quả, kê đơn. Bước **BVA** (cần cho bệnh viện) là bước nếu bỏ thì bệnh viện mất doanh thu, vi phạm quy định hoặc tăng rủi ro, như định danh, thu tiền, kiểm tra thẻ bảo hiểm, ký phiếu. Bước **NVA** (không tạo giá trị) là phần còn lại: chờ, chuyển giao, làm lại, kiểm tra thừa. Các khoảng chờ không vẽ thành công việc trong BPMN được lấy từ event log và lời kể để tính vào NVA.

**Lãng phí.** Lãng phí được phân theo bảy loại của Lean [4] và gom thành ba nhóm theo Dumas và cộng sự [1]: Move (di chuyển, thao tác thừa), Hold (tồn đọng, chờ đợi) và Overdo (lỗi và làm lại, xử lý thừa, làm thừa so với nhu cầu). Mỗi lãng phí được ghi kèm bằng chứng (phỏng vấn, khảo sát hoặc mô tả quy trình) để có thể kiểm tra.

**Nguyên nhân gốc.** Nhóm dùng sơ đồ xương cá (fishbone) để liệt kê nguyên nhân khiến tổng thời gian một lượt khám dài, và biểu đồ Pareto theo hai cách: theo tần suất người bệnh nêu điểm phải chờ (câu 14 của khảo sát), và theo thời gian chờ tối thiểu từng bước, lấy cận dưới của khoảng được chọn ở câu 7–11. Pareto theo thời gian cho thứ tự ưu tiên cải tiến, vì một bước có thể được nhắc nhiều nhưng chờ ngắn. Nhóm kiểm tra độ nhạy của thứ hạng khi tính theo cận trên của khoảng và khi bỏ phản hồi chọn mức cao ở mọi bước.

**Tổng hợp phỏng vấn và journey map.** Các biên bản được đọc lại và nhóm theo chủ đề (điểm đau, bước tốn thời gian, đề xuất thay đổi) [7]. Customer journey map thể hiện hành trình của hai nhóm người bệnh đối lập (đặt lịch, có bảo hiểm tư nhân và khám lần đầu, đến trực tiếp) nhằm hình dung điểm đau theo từng điểm chạm. Vì số liệu trên journey map lấy từ dữ liệu khảo sát mô phỏng, hình được gắn nhãn dữ liệu mô phỏng và chỉ đối chiếu với phỏng vấn thật.

### 2.5.2. Phân tích định lượng thời gian và chất lượng

Nhóm dùng PM4Py [12] và pandas trên event log để chuẩn hóa dữ liệu, đếm biến thể quy trình, vẽ đồ thị dòng chảy trực tiếp (DFG) và tính các chỉ số trong Bảng 2.8. Mỗi chỉ số được tính theo từng lượt rồi tổng hợp bằng trung bình, trung vị, phân vị 90, nhỏ nhất và lớn nhất.

**Bảng 2.8. Các chỉ số định lượng**

| **Chỉ số**               | **Cách tính**                                                                | **Ghi chú**                                                       |
|------------------|--------------------------------|----------------------|
| Thời gian chu kỳ         | Từ thời điểm bắt đầu đầu tiên đến thời điểm kết thúc cuối cùng của lượt khám | Không cộng dồn thời lượng các dòng vì có dòng chồng giờ           |
| Chờ khám theo KPI của M2 | Từ khi xong tiếp đón, mở hồ sơ đến khi bắt đầu khám lần 1                    | Theo định nghĩa KPI trong mô tả M2                                |
| Hiệu suất dòng chảy      | Số phút có hoạt động VA chia cho thời gian chu kỳ                            | Mỗi phút tính một lần, ưu tiên VA, rồi BVA, rồi NVA khi chồng giờ |
| Tỉ lệ thời gian chờ      | Số phút NVA (chờ, di chuyển) chia cho thời gian chu kỳ                       |                                                                   |
| Số lần thanh toán        | Số dòng thanh toán trong một lượt                                            | Chỉ số chất lượng: số lần người bệnh phải quay lại quầy           |

*Nguồn: analysis/T44-dinh-luong.md.*

Về chất lượng, nhóm đếm số lượt chờ khám trên 30 phút, số lượt có thời gian chu kỳ trên 180 phút và số lượt phải thanh toán ba lần, và đối chiếu với các ước lượng của điều dưỡng về tỉ lệ không đến khám, số phản hồi và khiếu nại. Các mốc 30 và 180 phút do nhóm chọn để đếm, không phải chuẩn của Vinmec hay Bộ Y tế.

### 2.5.3. Phân tích chi phí

Chi phí nhân công của một lượt khám bằng tổng số phút nhân viên làm việc trực tiếp với người bệnh nhân đơn giá theo giờ của từng vai trò (quy đổi theo số phút) (mục 2.2.7). Cách tính chưa gồm bảo hiểm, thưởng, mặt bằng, thiết bị và vật tư, nên là cận dưới; phần nhân viên bảo lãnh dựa trên giả định thời gian xử lý của nhóm. Kết quả dùng để so sánh tương đối giữa các bước và giữa as-is với to-be, không phải để ước tính chi phí thực của bệnh viện.

### 2.5.4. Mô phỏng as-is và to-be

Để kiểm chứng định lượng các giả thuyết cải tiến, nhóm xây dựng mô hình mô phỏng sự kiện rời rạc bằng SimPy [13] cho quy trình C1 ở hai phương án as-is và to-be. Mỗi người bệnh là một lượt đi qua các nguồn lực có hàng đợi (lễ tân, điều dưỡng, bác sĩ, kỹ thuật viên xét nghiệm và chẩn đoán hình ảnh, thu ngân, dược sĩ). Mô hình chạy 30 ngày làm việc độc lập, mỗi ngày nhận người bệnh trong 420 phút và quan sát hoàn tất ca trong 480 phút, với tỉ lệ các nhánh (đặt hẹn, bảo hiểm tư nhân, cận lâm sàng, đơn thuốc) và số nguồn lực giữ như nhau ở hai phương án. Nhóm dùng cùng một dãy số ngẫu nhiên cho as-is và to-be (Common Random Numbers) để chênh lệch giữa hai phương án do thay đổi quy trình chứ không do may rủi. Mô phỏng có thể chạy lại bằng một lệnh với hạt giống ngẫu nhiên cố định.

Tham số được chia làm hai loại: tham số có nguồn công khai (giờ khám, thời gian khám trung bình, thời gian có kết quả xét nghiệm, thời gian bảo lãnh) và tham số là giả định của nhóm (năng lực nguồn lực, tốc độ người bệnh đến, tỉ lệ dùng mã QR hay ứng dụng ở to-be, thời gian các thao tác mới). Cả hai được ghi trong một bảng có đánh dấu giả định. Mô hình as-is cho thời gian chu kỳ cao hơn baseline tính từ event log vì mô phỏng có hàng đợi cạnh tranh nguồn lực giữa các lượt, còn event log sinh từng lượt độc lập; chênh lệch này được báo cáo ở chương Thiết kế quy trình tương lai.

### 2.5.5. Nguyên tắc tránh diễn giải quá mức

Vì dữ liệu thời gian là mô phỏng và mẫu khảo sát nhỏ, nhóm áp dụng các nguyên tắc sau khi viết kết luận. Một, kết quả tính từ dữ liệu mô phỏng luôn ghi là mô phỏng và chỉ dùng để minh họa phương pháp. Hai, khi cần bằng chứng về điểm nghẽn, nhóm trích từ nguồn gốc (phỏng vấn, khảo sát thật, trang công bố của Vinmec) chứ không trích từ tệp mô phỏng, tránh lặp lại giả định đầu vào như một phát hiện. Ba, mỗi bằng chứng ghi kèm mức tin cậy; lời kể nhớ lại và mẫu nhỏ chỉ cho thấy có vấn đề, không đủ để kết luận mức độ phổ biến. Bốn, các con số cải thiện của to-be là giả thuyết cho đến khi được mô phỏng kiểm tra, và chỉ khẳng định được khi có số đo thực tế.

## 2.6. Thiết kế quy trình cải tiến và triển khai thử

**Thiết kế to-be.** Nhóm đi từ điểm đau có bằng chứng sang thay đổi cụ thể theo trình tự: điểm đau và bằng chứng, loại lãng phí, heuristic thiết kế lại áp dụng, thay đổi trong sơ đồ, chỉ số kỳ vọng, và đánh đổi hoặc giả định cần kiểm chứng. Các heuristic lấy từ nội dung thiết kế lại quy trình trong tài liệu môn học và Dumas và cộng sự [1], như loại bỏ bước thừa, sắp xếp lại thứ tự bước, tối ưu nguồn lực, tối ưu giao tiếp với khách hàng và tự động hóa; mỗi thay đổi được ghi tác động lên thời gian, chi phí, chất lượng và tính linh hoạt. Mỗi thay đổi có mã riêng (TB-01 đến TB-12) để theo dõi từ bảng thay đổi, sơ đồ, đến kết quả mô phỏng. Nhóm đã thiết kế to-be cho C1 (TB-01 đến TB-08) và C3 (dùng lại TB-03, TB-07, TB-08 và thêm các thay đổi riêng TB-09 đến TB-12). Chỉ C1 to-be được mô phỏng bằng SimPy và chạy thử trên Camunda; C3 to-be mới dừng ở sơ đồ và bảng thay đổi, chưa kiểm chứng định lượng.

**Triển khai thử trên bộ máy quy trình.** Nhóm dùng Camunda 8 Self-Managed chạy cục bộ bằng Docker Compose (Zeebe, Operate, Tasklist) [14]. Sơ đồ to-be được chuyển thành mô hình thực thi được và triển khai bằng Camunda Desktop Modeler hoặc giao diện REST, để chạy thử các lượt mẫu và quan sát trên Operate, Tasklist. Môi trường được dựng ngày 27/11/2026 và có thể dựng lại bằng một lệnh theo hướng dẫn trong kho mã nguồn. Sơ đồ C1 to-be chạy thử ngày 01/12/2026 trên Camunda 8.9.30: 8 lượt chạy đi qua đủ 74/74 phần tử và đến cả 5 kết thúc, không có sự cố (incident); ngày 08/12/2026, sau khi thêm nhánh chờ kết quả chuyên sâu, 9 lượt chạy đều hoàn tất, không có incident. Nhóm chưa thử biểu mẫu nhập liệu, giao diện Tasklist và phân quyền theo nhóm.

**Dashboard giám sát.** KPI của dashboard lấy từ mô tả quy trình đánh giá KPI (M2): tổng thời gian một lượt, chờ khám, chờ kết quả cận lâm sàng, chờ duyệt bảo lãnh và tỉ lệ thời gian chờ. Nhóm thiết kế wireframe trên Figma kèm đặc tả cách tính từng ô, làm đầu vào để xây dựng ứng dụng React đọc dữ liệu từ event log hoặc từ API của Camunda. Số liệu hiển thị trên dashboard là số mô phỏng và được gắn nhãn tương ứng.

## 2.7. Bảo mật thông tin và đạo đức nghiên cứu

Đề tài làm việc với thông tin liên quan đến sức khỏe nên nhóm áp dụng các biện pháp sau, phù hợp với Luật Bảo vệ dữ liệu cá nhân và nghị định hướng dẫn thi hành [15][16]:

-   Không thu thập thông tin bệnh án hay thông tin y tế cá nhân. Câu hỏi về hội chẩn, chuyển viện chỉ hỏi theo tình huống chung hoặc ca gần nhất đã ẩn danh.

-   Người tham gia được giới thiệu mục đích học tập, được hỏi chấp thuận tham gia và chấp thuận ghi âm riêng, có quyền bỏ qua câu hỏi hoặc dừng bất cứ lúc nào. Khảo sát có câu chấp thuận và nhắc không ghi tên, số điện thoại hay mã bệnh nhân.

-   Phỏng vấn người bệnh chỉ thực hiện sau khi họ khám xong, để không làm chậm hay cản trở việc khám chữa bệnh.

-   Dữ liệu lưu ở dạng ẩn danh: biên bản chỉ ghi vai trò; event log chỉ dùng mã lượt; phản hồi khảo sát dùng mã KS-xx. Ghi âm không đưa lên kho mã nguồn và hệ thống CI chặn các tệp âm thanh.

-   Với ba lượt khám ngoài Vinmec dựng từ chứng từ, nhóm chỉ lấy giờ trong ngày với sự đồng ý của người đứng tên, không lưu ảnh, tên, tên cơ sở hay chẩn đoán.

## 2.8. Giới hạn của phương pháp

Các giới hạn dưới đây ảnh hưởng đến độ tin cậy của kết quả ở các chương sau; nhóm nêu ở đây để người đọc cân nhắc khi sử dụng.

**Bảng 2.9. Các giới hạn của phương pháp và cách nhóm xử lý**

| **Giới hạn**                                                                                | **Ảnh hưởng**                                                            | **Cách xử lý**                                                                             |
|------------------------|-------------------------|------------------------|
| Không truy cập dữ liệu nội bộ; bệnh viện từ chối phỏng vấn thu ngân, bảo hiểm, tổng đài     | C3 thiếu lời kể của người trong cuộc; không có tỉ lệ bảo lãnh bị từ chối | Lập biên bản giả định có phân mức căn cứ; ghi rõ là giả định khi dùng                      |
| Mẫu nhỏ: 3 người bệnh, 1 bác sĩ, 1 điều dưỡng; khảo sát 11 phản hồi (mục tiêu 30)           | Chỉ cho thấy có vấn đề, không kết luận được mức độ phổ biến              | Dùng để đối chiếu nhiều nguồn với nhau; không suy rộng ra toàn bệnh viện                   |
| Event log là dữ liệu mô phỏng; chưa đo thực tế được lượt khám nào tại Vinmec                | Số phút và tỉ trọng chờ không chứng minh điểm nghẽn tại Vinmec           | Ghi nhãn mô phỏng ở mọi nơi dùng; thay toàn bộ tệp và chạy lại script khi có số đo thật    |
| Lời kể nhớ lại và ước lượng của một người cho mỗi vai trò                                   | Độ tin cậy thấp đến trung bình                                           | Không dùng để chỉnh khoảng thời gian trong log; dùng để đối chiếu và gợi ý hướng phân tích |
| Sơ đồ as-is dựng từ thông tin công khai, chưa được bệnh viện xác nhận                       | Sơ đồ có thể khác thực tế ở các bước nội bộ                              | Kiểm chứng qua phỏng vấn trong phạm vi có thể; ghi nguồn từng bước                         |
| Đơn giá nhân công lấy từ tin tuyển dụng, không phải lương của Vinmec                        | Chi phí chỉ là cận dưới, mang tính so sánh                               | Ghi rõ nguồn, ngày truy cập và giả định 208 giờ mỗi tháng                                  |
| Mô phỏng dùng nhiều tham số giả định; as-is mô phỏng lệch so với baseline tính từ event log | Mức cải thiện của to-be là ước tính, không phải số đo                    | Phân biệt tham số có nguồn và giả định; dùng chung dãy số ngẫu nhiên; báo cáo độ lệch      |
| Chỉ khảo sát một cơ sở (Vinmec Central Park) và quy trình ngoại trú                         | Kết quả không áp dụng trực tiếp cho cơ sở khác của hệ thống              | Nêu rõ phạm vi ở mục 1.5                                                                   |

*Nguồn: nhóm tổng hợp từ README của thư mục data/, interviews/ và simulation/.*

## 2.9. Tóm tắt chương

Đề tài đi theo vòng đời BPM: xác định 10 quy trình theo ba tầng, thu thập dữ liệu từ bằng chứng công khai, 5 buổi phỏng vấn thật, 11 phản hồi khảo sát thật cùng các dữ liệu mô phỏng và giả định được tách riêng, mô hình hóa as-is bằng BPMN 2.0 với kiểm tra ba lớp, phân tích định tính và định lượng, rồi thiết kế to-be cho C1 và C3, kiểm chứng C1 bằng mô phỏng SimPy và chạy thử trên Camunda, và thiết kế dashboard KPI. Do không có dữ liệu nội bộ, nhóm giới hạn vai trò của dữ liệu mô phỏng ở việc minh họa phương pháp, ghi rõ mức tin cậy của từng bằng chứng, và nêu các giới hạn để các chương sau được đọc đúng mức.

## Tài liệu tham khảo (Chương 2)

⚠ Ngày truy cập các trang web [11], [13], [14] cần ghi khi chốt danh mục.

1. M. Dumas, M. La Rosa, J. Mendling, and H. A. Reijers, *Fundamentals of Business Process Management*, 2nd ed. Berlin, Germany: Springer, 2018, doi: 10.1007/978-3-662-56509-4.
2. S. Kvale and S. Brinkmann, *InterViews: Learning the Craft of Qualitative Research Interviewing*, 2nd ed. Los Angeles, CA, USA: SAGE Publications, 2009.
3. Object Management Group, *Business Process Model and Notation (BPMN)*, Version 2.0, formal/2011-01-03, 2011.
4. J. P. Womack and D. T. Jones, *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*, rev. ed. New York, NY, USA: Free Press, 2003.
5. A. Parasuraman, V. A. Zeithaml, and L. L. Berry, "SERVQUAL: A multiple-item scale for measuring consumer perceptions of service quality," *Journal of Retailing*, vol. 64, no. 1, pp. 12–40, 1988.
6. F. F. Reichheld, "The one number you need to grow," *Harvard Business Review*, vol. 81, no. 12, pp. 46–54, Dec. 2003.
7. V. Braun and V. Clarke, "Using thematic analysis in psychology," *Qualitative Research in Psychology*, vol. 3, no. 2, pp. 77–101, 2006, doi: 10.1191/1478088706qp063oa.
8. Bộ Y tế, "Quyết định số 1313/QĐ-BYT ngày 22/4/2013 về việc ban hành Hướng dẫn quy trình khám bệnh tại Khoa Khám bệnh của bệnh viện," Hà Nội, 2013.
9. Bộ Y tế, "Quyết định số 6858/QĐ-BYT ngày 18/11/2016 về việc ban hành Bộ tiêu chí chất lượng bệnh viện Việt Nam," Hà Nội, 2016.
10. Bộ Y tế, "Quyết định số 3869/QĐ-BYT ngày 28/08/2019 ban hành các mẫu phiếu và hướng dẫn khảo sát hài lòng người bệnh và nhân viên y tế," Hà Nội, 2019.
11. Vinmec, "Quy trình khám chữa bệnh tại Vinmec" (cập nhật 19/10/2026). https://www.vinmec.com/vie/bai-viet/quy-trinh-kham-chua-benh-tai-vinmec-vi
12. A. Berti, S. J. van Zelst, and W. van der Aalst, "Process Mining for Python (PM4Py): Bridging the gap between process- and data science," *arXiv*:1905.06169, 2019.
13. SimPy Team, *SimPy: Discrete event simulation for Python*, documentation. https://simpy.readthedocs.io
14. Camunda, "Developer quickstart with Docker Compose," Camunda 8.9 Self-Managed documentation. https://docs.camunda.io/docs/8.9/self-managed/quickstart/developer-quickstart/docker-compose/
15. Quốc hội nước Cộng hòa xã hội chủ nghĩa Việt Nam, "Luật Bảo vệ dữ liệu cá nhân, Luật số 91/2025/QH15," Hà Nội, 26/6/2025.
16. Chính phủ nước Cộng hòa xã hội chủ nghĩa Việt Nam, "Nghị định số 356/2025/NĐ-CP ngày 31/12/2025 quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ dữ liệu cá nhân," Hà Nội, 2025.
