# Nhật ký đóng góp – Đinh Hoàng Phát (26410086)

- **Họ và tên:** Đinh Hoàng Phát
- **MSSV:** 26410086
- **Email GitHub:** `hoangphat310304@gmail.com`
- **Vai trò trong nhóm:** Phụ trách Quy trình Hỗ trợ (S1–S3), Hạ tầng CI/CD & Camunda Engine, Mô phỏng Hiệu năng SimPy.
- **Thời gian thực hiện:** 16/11/2026 – 14/12/2026.

---

## 1. Bảng Tổng hợp Nhiệm vụ Tuần 1

| Tuần | Mã Task | Tên Nhiệm vụ | Sản phẩm & File bàn giao | Trạng thái |
|:---:|:---:|---|---|:---:|
| **1** | **T01** | Hỗ trợ cấu trúc repository & tài liệu README | [README.md](../README.md), [members/26410086-hoang-phat.md](26410086-hoang-phat.md) | **Hoàn thành** |
| **1** | **T04** | Thiết lập CI GitHub Actions & Docker Camunda | [.github/workflows/check.yml](../.github/workflows/check.yml), [infra/docker-compose.yml](../infra/docker-compose.yml), [scripts/check_bpmn.py](../scripts/check_bpmn.py), [scripts/check_links.py](../scripts/check_links.py) | **Hoàn thành** |
| **1** | **T07** | Biên soạn Glossary và Bảng từ viết tắt | [docs/glossary.md](../docs/glossary.md) | **Hoàn thành** |
| **1** | **T16** | Mô tả chi tiết quy trình hỗ trợ S1, S2, S3 | [docs/processes/S1-cap-phat-thuoc.md](../docs/processes/S1-cap-phat-thuoc.md)<br>[docs/processes/S2-tuyen-dung-dao-tao.md](../docs/processes/S2-tuyen-dung-dao-tao.md)<br>[docs/processes/S3-khieu-nai.md](../docs/processes/S3-khieu-nai.md) | **Hoàn thành** |
| **2** | **T30** | Dựng Camunda 8 local, môi trường Python (PM4Py, SimPy), notebook mẫu | [requirements.txt](../requirements.txt), [scripts/test_env.py](../scripts/test_env.py), [analysis/test_environment.ipynb](../analysis/test_environment.ipynb), [infra/docker-compose.yml](../infra/docker-compose.yml) | **Hoàn thành** |
| **3** | **T37** | Xây dựng mô hình BPMN 2.0 cho S1 Cấp phát thuốc và S3 Khiếu nại | [bpmn/as-is/S1-cap-phat-thuoc.bpmn](../bpmn/as-is/S1-cap-phat-thuoc.bpmn)<br>[bpmn/png/S1-cap-phat-thuoc.png](../bpmn/png/S1-cap-phat-thuoc.png)<br>[bpmn/as-is/S3-khieu-nai.bpmn](../bpmn/as-is/S3-khieu-nai.bpmn)<br>[bpmn/png/S3-khieu-nai.png](../bpmn/png/S3-khieu-nai.png) | **Hoàn thành** |
| **4** | **T49** | Mô phỏng SimPy quy trình khám ngoại trú C1 (As-Is vs To-Be) | [simulation/simulate_outpatient.py](../simulation/simulate_outpatient.py)<br>[simulation/README.md](../simulation/README.md)<br>[simulation/figures/t49-so-sanh-as-is-to-be.png](../simulation/figures/t49-so-sanh-as-is-to-be.png)<br>[simulation/output/t49-tong-hop-as-is-vs-to-be.csv](../simulation/output/t49-tong-hop-as-is-vs-to-be.csv) | **Hoàn thành** |

---

## 2. Chi tiết Đóng góp Tuần 1 (16/11/2026 – 22/11/2026)

### Khởi tạo Nền tảng, CI/CD, Thuật ngữ và Mô tả Quy trình
- **Task T04 (CI GitHub Actions + Docker Camunda):**
  + Tối ưu hóa workflow [.github/workflows/check.yml](../.github/workflows/check.yml) chạy tự động trên push/pull request. Tích hợp các jobs: Kiểm tra chuẩn BPMN XML và rubric chấm điểm; Kiểm tra bảo mật và quyền riêng tư thông tin y tế (chặn commit file ghi âm thô `.m4a`, `.mp3`); Kiểm tra liên kết tài liệu Markdown ([scripts/check_links.py](../scripts/check_links.py)); Kiểm tra cú pháp công cụ Python.
  + Nâng cấp công cụ kiểm tra [scripts/check_bpmn.py](../scripts/check_bpmn.py) tự động quét cổng rẽ nhánh, cổng song song split/join, cảnh báo thiếu nhãn điều kiện và chấm điểm rubric tự động.
  + Bổ sung công cụ kiểm tra liên kết [scripts/check_links.py](../scripts/check_links.py) tự động quét toàn bộ liên kết nội bộ trong các file Markdown, đảm bảo tính nhất quán tài liệu đồ án.
  + Thiết lập Docker Compose ban đầu cho Camunda. Cấu hình hiện tại chuyển sang Camunda 8 trong T30.
- **Task T07 (Glossary và Viết tắt):**
  + Biên soạn hoàn thiện [docs/glossary.md](../docs/glossary.md) bao gồm 5 nhóm thuật ngữ chuẩn hóa: BPMN 2.0, Khai phá & Mô phỏng quy trình (PM4Py, SimPy), Chỉ số hiệu năng vận hành (Cycle Time, Waiting Time, Throughput, Little's Law), Công nghệ triển khai (Docker, Camunda), và Nghiệp vụ y tế chuẩn JCI (BHYT, BHTN, HIS, LIS, RIS/PACS, EMR, RCA).
- **Task T16 (Mô tả quy trình S1, S2, S3):**
  + Biên soạn 3 tài liệu quy trình hỗ trợ hoàn chỉnh:
    * `S1-cap-phat-thuoc.md`: Cấp phát thuốc ngoại trú, đối chiếu 5 đúng theo JCI, liên kết bảo lãnh BHTN và trừ kho HIS.
    * `S2-tuyen-dung-dao-tao.md`: Tuyển dụng & đào tạo nhân sự y tế, thẩm tra văn bằng gốc (PSV - JCI), đào tạo an toàn IPSG/BLS.
    * `S3-khieu-nai.md`: Tiếp nhận & xử lý phản ánh người bệnh, phân tích nguyên nhân gốc rễ (RCA) và hành động khắc phục (CAPA).
  + Đảm bảo phân định rõ ràng giữa căn cứ bằng chứng pháp lý (Luật KCB 2023, Thông tư Bộ Y tế, Tiêu chuẩn JCI) và giả định nghiệp vụ khảo sát.
- **Task T01 (Hỗ trợ cấu trúc repository & README):**
  + Đóng góp rà soát cấu trúc thư mục, chuẩn hóa tài liệu và cập nhật nhật ký thành viên.

### Tuần 2 (23/11/2026 – 29/11/2026): Thiết lập Môi trường Phân tích & Mô phỏng
- **Task T30 (Camunda local + Python Environment + Notebook mẫu):**
  + Chuẩn hóa [requirements.txt](../requirements.txt) với các thư viện phân tích, mô phỏng và `ipykernel` để chạy notebook.
  + Cập nhật [scripts/test_env.py](../scripts/test_env.py) để tìm event log, BPMN và đường dẫn xuất biểu đồ từ thư mục gốc của repo, đồng thời kiểm tra Camunda local qua `http://localhost:8080/v2/topology`.
  + Xây dựng notebook mẫu [analysis/test_environment.ipynb](../analysis/test_environment.ipynb) kiểm thử đầy đủ SimPy, PM4Py (Event Log + BPMN), Matplotlib và Camunda REST API.
  + Chuyển [infra/docker-compose.yml](../infra/docker-compose.yml) sang Camunda 8.9.30 với H2 và deploy BPMN qua REST API v2 hoặc Desktop Modeler theo [hướng dẫn demo](../infra/README.md#deploy-bpmn).

### Tuần 3 (30/11/2026 – 06/12/2026): Mô hình hóa BPMN 2.0 S1 và S3
- **Task T37 (BPMN S1 Cấp phát thuốc và S3 Khiếu nại):**
  + Xây dựng mô hình BPMN 2.0 chuẩn cho quy trình S1 ([bpmn/as-is/S1-cap-phat-thuoc.bpmn](../bpmn/as-is/S1-cap-phat-thuoc.bpmn)) gồm Pool chính với 5 Lanes, 2 Black-box Pools (Bác sĩ kê đơn/EMR, Bảo hiểm BHTN/BHXH), 6 Message Flows, 10 cổng rẽ nhánh có điều kiện (> 7 cổng), 1 cặp Parallel Split/Join và 3 End Events (cấp phát an toàn, hết thuốc, hủy nhận thuốc).
  + Xây dựng mô hình BPMN 2.0 chuẩn cho quy trình S3 ([bpmn/as-is/S3-khieu-nai.bpmn](../bpmn/as-is/S3-khieu-nai.bpmn)) gồm Pool chính với 5 Lanes, 2 Black-box Pools (Người bệnh/Thân nhân, Hội đồng hòa giải), 7 Message Flows, 10 cổng rẽ nhánh có điều kiện (> 7 cổng), 1 cặp Parallel Split/Join và 2 End Events (đóng hồ sơ CRM, chuyển đối thoại cấp cao/hòa giải).
  + Kiểm tra tự động qua `scripts/check_bpmn.py`: cả hai sơ đồ đạt **1.00/1.0 điểm Rubric**, 0 lỗi, 0 cảnh báo.

### Tuần 4 (07/12/2026 – 14/12/2026): Mô phỏng SimPy, Triển khai Camunda & Đóng gói Demo
- **Task T49 (Mô phỏng SimPy As-Is vs To-Be):**
  + Xây dựng mô hình mô phỏng sự kiện rời rạc [simulation/simulate_outpatient.py](../simulation/simulate_outpatient.py) bằng SimPy (30 ngày lặp, Common Random Numbers trên 2.546 lượt đến), kế thừa tham số từ [scripts/sinh_event_log_mau.py](../scripts/sinh_event_log_mau.py) và kiểm chứng đủ 8 cải tiến `TB-01..TB-08` trong [analysis/to-be-changes.md](../analysis/to-be-changes.md).
  + Kết quả mô phỏng (giả định): với 6 bác sĩ, To-Be giảm chu kỳ TB `205,47 → 178,05` phút (`-13,3%`), tăng tỉ lệ xong trong 480 phút (`60,0% → 67,4%`), giảm số lần trả tại quầy (`-60,8%`), nhưng chờ khám M2 tăng (`50,08 → 66,67` phút) do `TB-05` ưu tiên Khám 2 và `TB-06` tăng thời gian kê đơn. Khi so cùng 7 bác sĩ (`As-Is 7 BS` vs `To-Be 7 BS`), To-Be giảm chu kỳ thêm `13,2%` (`172,13 → 149,49` phút) nhưng chờ khám M2 vẫn cao hơn `31,4%` (`28,80 → 37,84` phút). Bảng tách cờ xác nhận `TB-05` giảm `22,26` phút, `TB-08` giảm `7,74` phút và `TB-07` giảm `7,52` phút chờ bảo lãnh.
  + Xuất đầy đủ 6 bảng CSV tại `simulation/output/`, 3 biểu đồ tại `simulation/figures/` và báo cáo chi tiết tại [simulation/README.md](../simulation/README.md).
