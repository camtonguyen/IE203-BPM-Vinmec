# Kịch bản demo Camunda và dashboard (T57)

Kịch bản cho phần demo trong buổi thuyết trình: dashboard KPI (T53) và quy trình C1 to-be chạy trên Camunda 8 (T50),
thao tác qua form task demo của app. Tổng thời gian khoảng **6 phút**; thời lượng thật của phần demo sẽ chốt ở buổi tập
T60.

> **Mọi số liệu trong demo là dữ liệu mô phỏng.** Dashboard đọc `data/event_log.csv` (T27), tính trên 30 lượt mô phỏng
> L01–L30 (loại ba lượt ngoài Vinmec L31–L33 như T44); lượt khám
> trên Camunda là lượt giả lập tạo lúc demo. Nói rõ điều này ở câu đầu tiên của phần demo.

## 1. Chuẩn bị trước buổi thuyết trình (làm trước ít nhất 30 phút)

Cần Docker và Node.js 20.19 trở lên (hoặc 22.12 trở lên). Máy demo nên còn từ 4 GB RAM trống: Camunda chạy một container
Java, máy thiếu bộ nhớ thì container tự khởi động lại giữa chừng.

Từ thư mục gốc repo:

```bash
docker compose -f infra/docker-compose.yml up -d --wait
curl --fail-with-body http://localhost:8080/v2/topology
cd app
npm install
npm run dev
```

Trên Windows PowerShell dùng `curl.exe`. Rồi mở sẵn ba tab trình duyệt:

| Tab | Địa chỉ | Việc làm trước |
|---|---|---|
| Dashboard | http://localhost:5173/#dashboard | Kiểm tra nhãn "Dữ liệu mô phỏng", 5 ô số liệu hiện 164 · 41,1 · 58,7 · 26,3 · 54% |
| Form task demo | http://localhost:5173/#tasks | Thấy "Camunda 8.9.30"; nếu ghi "chưa deploy C1 to-be" thì bấm **Deploy C1 to-be** |
| Operate | http://localhost:8080/operate | Đăng nhập `demo` / `demo` |

Chạy thử một lượt theo mục 3 để chắc mọi thứ chạy, rồi để nguyên. Lượt thử vẫn nằm trong danh sách "Lượt khám demo",
không ảnh hưởng gì.

## 2. Dashboard KPI (khoảng 2 phút)

| Bước | Thao tác | Nói |
|---|---|---|
| 2.1 | Mở tab Dashboard | "Dashboard theo bộ KPI của quy trình M2, wireframe T46. Số liệu là event log mô phỏng 30 lượt, giống phần phân tích T44." |
| 2.2 | Chỉ hàng 5 ô số liệu | "Một lượt khám trung bình 164 phút, 54% thời gian là chờ. Chờ khám tính theo M2: từ hết tiếp đón đến lúc vào khám." |
| 2.3 | Chỉ biểu đồ *Thời gian chờ trung bình theo bước* | "Chờ kết quả cận lâm sàng lâu nhất, 58,7 phút; đây là điểm nghẽn mà to-be xử lý bằng TB-05." |
| 2.4 | Chọn bộ lọc **Bảo lãnh: Có** | "Lọc 9 lượt có bảo lãnh: mọi ô tính lại, chờ duyệt bảo lãnh trung bình 26,3 phút." Rồi bấm **Bỏ lọc** |
| 2.5 | Chỉ ô *Tỉ lệ no-show* | "No-show không tính được từ event log vì log chỉ ghi người đã đến; nguồn đúng là hệ thống đặt lịch C4, nhóm không dùng số giả." |
| 2.6 | Chỉ bảng *Lượt khám gần đây* | "Lượt quá 3 giờ được gắn cảnh báo; mã lượt ẩn danh, không có tên hay chẩn đoán." |

## 3. C1 to-be trên Camunda (khoảng 3 phút)

Đi một lượt ngắn, **8 user task**, qua hai thay đổi của to-be: đóng tạm ứng qua app (TB-03) và gửi hồ sơ bảo lãnh tự
động (TB-07). Lượt này không kê đơn, nên tới cổng song song của TB-08 (soạn thuốc ∥ bảo lãnh) thì nhánh soạn thuốc bỏ
qua, chỉ còn nhánh bảo lãnh. Lượt này đã chạy thử ngày 10/12/2026, kết thúc ở *Ra về, điều trị ngoại trú*
(`app/README.md`, Bảng 4, lượt 7).

| Bước | Thao tác trên tab Form task demo | Nói |
|---|---|---|
| 3.1 | Ở *Tạo lượt khám mới* để **Không** (chưa khai hồ sơ trên app), **Cũ**; bấm **Bắt đầu lượt khám** | "Mỗi lượt là một instance của quy trình C1 to-be đã deploy lên Camunda 8." |
| 3.2 | *Tra cứu hồ sơ có sẵn*: tick **Đã làm xong**, **Hoàn tất bước** | "Form chỉ hỏi lựa chọn rẽ nhánh, không có ô nhập chữ nên không ghi được thông tin người bệnh." |
| 3.3 | *Định danh người bệnh*: chọn **Bảo hiểm tư nhân**, hoàn tất | |
| 3.4 | *Kiểm tra bảo lãnh trực tiếp*: chọn **Có**, hoàn tất | |
| 3.5 | *Đóng tạm ứng qua app hoặc QR*: hoàn tất | "TB-03: người bệnh tự trả trên app, không xếp hàng ở thu ngân." |
| 3.6 | *Đo sinh hiệu*: để **Không** (không cấp cứu), hoàn tất | |
| 3.7 | *Khám, tư vấn lần 1*: để **Không** (không cận lâm sàng), hoàn tất | |
| 3.8 | *Kết luận lượt khám*: **Ra về**, **Không** kê đơn, **Không** tái khám; hoàn tất | "Lượt này không kê đơn nên không có bước soạn thuốc; lượt có đơn thì nhà thuốc soạn song song lúc chờ bảo lãnh (TB-08)." |
| 3.9 | *Xác nhận kết quả bảo lãnh* (vai trò Thu ngân): chọn **Không** (không còn khoản phải trả), hoàn tất | "TB-07: hồ sơ bảo lãnh do hệ thống gửi tự động, thu ngân chỉ xác nhận kết quả." |
| 3.10 | Chỉ khung *Đường đi của lượt* | "Mỗi cổng ghi nhánh lượt này đã đi." |
| 3.11 | Bấm **Mở trên Operate**, xem sơ đồ | "Operate tô đường đi trên sơ đồ, instance ở trạng thái Completed, không có incident." |

Nếu người hỏi muốn xem nhánh khác, tạo lượt mới và chọn khác ở bước tương ứng (ví dụ chọn **Có** dấu hiệu cấp cứu ở 3.6
thì lượt kết thúc ngay ở *Đã chuyển cấp cứu*). Muốn thấy TB-08 chạy đủ hai nhánh thì làm theo lượt 6 ở Bảng 4 của
`app/README.md` (bảo hiểm tư nhân có bảo lãnh, kê đơn và lĩnh thuốc, 21 user task); lượt này dài, chỉ làm khi còn thời
gian.

## 4. Kết (khoảng 1 phút)

- Dashboard và form đọc đúng nguồn của nhóm: `data/event_log.csv` và file `bpmn/to-be/C1-kham-ngoai-tru.bpmn`; 30 test tự
  động kiểm tra số liệu (cách tính theo spec T46, số khớp T44) và form so với sơ đồ.
- Giới hạn: số liệu là mô phỏng; Camunda chạy cục bộ, chưa phân quyền theo vai trò; ba bước tự động (gửi số thứ tự, báo
  kết quả, gửi hồ sơ bảo lãnh) chưa gọi hệ thống thật.

## 5. Khi có sự cố

| Sự cố | Cách xử lý |
|---|---|
| Form task demo báo "Camunda chưa chạy" | Chờ khoảng một phút (container đang khởi động lại); vẫn không được thì `docker compose -f infra/docker-compose.yml up -d --wait` |
| "Chưa deploy C1 to-be" | Bấm **Deploy C1 to-be** ở thanh trạng thái Camunda |
| Không mở được app | Chạy lại `npm run dev` trong `app/`; không được thì chiếu ảnh `app/screenshots/dashboard-kpi.png` và `form-task-demo.png` |
| Không chạy được Camunda | Chiếu ảnh Operate của T50: `evidence/t50-camunda-operate-ca-a.png`, `evidence/t50-camunda-operate-ca-b.png` |

## Nguồn

- App và cách chạy: `app/README.md` (T53).
- Camunda 8 local, deploy và kiểm thử C1 to-be: `infra/README.md`, `infra/camunda/README.md` (T50).
- KPI và cách tính: `docs/processes/M2-danh-gia-kpi.md`, `design/dashboard/README.md` (T46).
- Thay đổi to-be TB-01 đến TB-08: `analysis/to-be-changes.md` (T45).
