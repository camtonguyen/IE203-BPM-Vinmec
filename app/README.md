# Dashboard KPI và form task demo (T53)

App React (Vite, TypeScript) gồm hai màn hình:

- **Dashboard KPI**: dựng theo wireframe T46 ([design/dashboard](../design/dashboard/README.md)), tính số liệu từ
  `data/event_log.csv`.
- **Form task demo**: form cho các user task của quy trình C1 to-be chạy trên Camunda 8
  ([infra/camunda](../infra/camunda/README.md), T50).

> **Số liệu trên dashboard là DỮ LIỆU MÔ PHỎNG.** `data/event_log.csv` (T27) là bản mô phỏng, không phải số đo
> thật tại Vinmec (xem [data/README.md](../data/README.md)). Lượt khám trên màn hình form là lượt giả lập tạo trên
> Camunda local. App không ghi tên, chẩn đoán hay thông tin cá nhân của người bệnh.

## 1. Chạy app

Cần Node.js 20.19 trở lên hoặc 22.12 trở lên (yêu cầu của Vite 8).

```bash
cd app
npm install
npm run dev
```

Mở `http://localhost:5173`. Dashboard chạy được ngay. Form task demo cần Camunda 8 local, khởi động từ thư mục gốc repo:

```bash
docker compose -f infra/docker-compose.yml up -d --wait
```

Sau đó vào tab **Form task demo**, bấm **Deploy C1 to-be** rồi **Bắt đầu lượt khám**. Nút deploy gửi đúng file
`bpmn/to-be/C1-kham-ngoai-tru.bpmn` của repo.

Bảng 1. Các lệnh trong thư mục `app/`

| Lệnh | Tác dụng |
|---|---|
| `npm run dev` | Chạy app ở `http://localhost:5173` |
| `npm test` | 30 test: cách tính KPI so với giá trị mong đợi của T46, form so với sơ đồ BPMN |
| `npm run lint` | Soát code bằng oxlint |
| `npm run build` | Kiểm tra kiểu rồi đóng gói vào `app/dist/` |
| `npm run preview` | Chạy bản đã đóng gói ở `http://localhost:4173` |

App đọc thẳng `data/event_log.csv` và `bpmn/to-be/C1-kham-ngoai-tru.bpmn` ở thư mục gốc, không giữ bản sao trong
`app/`. Trình duyệt gọi Camunda qua đường dẫn `/camunda` của Vite, mặc định chuyển tiếp tới `http://localhost:8080`;
đổi địa chỉ bằng biến môi trường `CAMUNDA_URL`.

## 2. Dashboard KPI

![Dashboard KPI khám ngoại trú](screenshots/dashboard-kpi.png)

Hình 1. Màn hình Dashboard KPI (dữ liệu mô phỏng)

Cách tính từng ô theo khung "Spec cho dev – cách tính dashboard" trong file Figma của T46 và Bảng 2 của
[design/dashboard/README.md](../design/dashboard/README.md); danh mục KPI theo Bảng 1 của
[M2](../docs/processes/M2-danh-gia-kpi.md). Code tính nằm ở `src/lib/eventLog.ts` và `src/lib/kpi.ts`.

Dashboard tính trên **30 lượt L01–L30**. Ba lượt L31–L33 dựng từ chứng từ ngoài Vinmec bị loại ngay khi đọc log
(`src/data.ts`), giống T44 ([analysis/T44-dinh-luong.md](../analysis/T44-dinh-luong.md)), để số trên dashboard khớp
báo cáo.

Bảng 2. Giá trị dashboard tính ra từ `data/event_log.csv` (30 lượt)

| Khối | Giá trị | So với T44 |
|---|---|---|
| Tổng thời gian một lượt | 164 phút, n = 30 | Khớp (thời gian chu kỳ 164,0) |
| Chờ khám TB (theo M2) | 41,1 phút, n = 30 | Khớp |
| Chờ kết quả cận lâm sàng | 58,7 phút, n = 18 | Khớp |
| Chờ duyệt bảo lãnh | 26,3 phút, tối đa 37, n = 9 | |
| Tỉ lệ thời gian chờ | 54% (53,7% trước khi làm tròn) | Khác cách tính, xem dưới bảng |
| Chờ trung bình theo bước | 9,3 · 25,3 · 15,2 · 58,7 · 26,3 phút | |
| Tổng thời gian theo nhóm | Có hẹn 153 · trực tiếp 175 · có CLS 204 · không CLS 104 · tự chi trả 158 · BH tư nhân 179 | |
| 5 hồ sơ bảo lãnh chờ lâu nhất | L26, L04, L06, L20, L05 |
| 5 lượt khám gần đây | L30, L29, L28, L27, L26 |

`npm test` so từng giá trị ở Bảng 2 với kết quả tính. Các số này chỉ đúng với bản mô phỏng hiện tại: khi
`data/event_log.csv` được thay bằng số đo thật thì phải sửa lại `src/lib/kpi.test.ts`.

Các điểm cần biết khi đọc dashboard:

- **Tỉ lệ thời gian chờ** theo spec T46: tổng phút của các hoạt động Chờ (đã gộp chồng giờ) chia tổng thời gian mọi
  lượt, ra 53,7%. T44 tính tỉ lệ của từng lượt rồi lấy trung bình, và đếm cả phút di chuyển, ra 49,8%. Hai số khác
  nhau vì khác cách tính, không phải sai số liệu.
- **Làm tròn nửa về số chẵn**, theo cách của Python và pandas mà T44 dùng, để số lẻ ,x5 ra cùng con số với T44.
- **Bộ lọc.** Thời gian chọn theo các ngày có trong log và lọc theo ngày bắt đầu của lượt. Chọn *Có hẹn* hoặc *Đến trực
  tiếp* thì mỗi nhóm có 15 lượt. Mọi khối tính lại trên các
  lượt đã lọc và luôn ghi n; n dưới 5 có nhãn "mẫu nhỏ", n = 0 hiện "—".
- **No-show** luôn ghi "Chưa có dữ liệu": event log chỉ ghi người đã đến khám.
- **Ô to-be để "—".** T49 đã có số mô phỏng as-is và to-be, nhưng as-is của T49 (thời gian chu kỳ trung bình 205,5
  phút, `simulation/output/t49-tong-hop-as-is-vs-to-be.csv`) khác as-is tính từ event log (164 phút), nên app chưa ghép
  hai nguồn vào cùng một thẻ.
- **Nhãn "DỮ LIỆU MÔ PHỎNG"** hiện khi cột `note` của log có dòng bắt đầu bằng "mô phỏng".
- Wireframe có logo Vinmec; app không hiện logo vì repo không có file logo.

## 3. Form task demo

![Form task demo](screenshots/form-task-demo.png)

Hình 2. Màn hình Form task demo: form "Chỉ định cận lâm sàng" của bác sĩ và đường đi của lượt khám

Cách dùng:

1. **Tạo lượt khám mới**: trả lời hai câu của hai cổng đầu quy trình rồi bấm *Bắt đầu lượt khám*.
2. **Chọn vai trò** ở ô *Vai trò* để xem task đang chờ của vai trò đó; mỗi lựa chọn ghi số việc đang chờ.
3. **Mở task**, chọn câu trả lời, tick xác nhận rồi bấm *Hoàn tất bước này*. Form của bước kế tiếp trong cùng lượt tự mở.
4. **Đường đi của lượt** ghi các bước đã qua và nhánh đã đi ở từng cổng; có link mở lượt đó trên Operate.

App gọi REST API v2 của Camunda, cùng các lời gọi với `infra/camunda/run_c1_test.py`: `GET /v2/topology`,
`POST /v2/deployments`, `/v2/process-definitions/search`, `/v2/process-instances`, `/v2/process-instances/search`,
`/v2/user-tasks/search`, `/v2/user-tasks/{key}/assignment`, `/v2/user-tasks/{key}/completion` và
`/v2/element-instances/search`.

Bảng 3. Biến điều khiển cổng và form ghi biến đó

| Biến | Câu hỏi (tên cổng) | Hỏi ở form | Vai trò | Mặc định |
|---|---|---|---|---|
| `daKhaiHoSo` | Đã khai hồ sơ trên app? | Tạo lượt khám mới | – | Không |
| `khachMoi` | Khách mới hay khách cũ? | Tạo lượt khám mới | – | Cũ |
| `hinhThucChiTra` | Hình thức chi trả? | Định danh người bệnh | Lễ tân | Tự chi trả |
| `coBaoLanh` | Có bảo lãnh trực tiếp? | Kiểm tra bảo lãnh trực tiếp | Lễ tân | Không |
| `dungBaoLanh` | Dùng bảo lãnh trực tiếp? | Kiểm tra bảo lãnh trực tiếp (cùng câu trả lời với `coBaoLanh`) | Lễ tân | Không |
| `capCuu` | Có dấu hiệu cấp cứu? | Đo sinh hiệu | Điều dưỡng | Không |
| `canCLS` | Cần cận lâm sàng? | Khám, tư vấn lần 1 | Bác sĩ | Không |
| `loaiCLS` | Chỉ định loại nào? | Chỉ định cận lâm sàng | Bác sĩ | Cả hai |
| `chuyenSau` | Cần chờ kết quả chuyên sâu? | Chỉ định cận lâm sàng | Bác sĩ | Không |
| `dongYChiDinh` | Người bệnh đồng ý thực hiện chỉ định? | Xác nhận chỉ định và chi phí dự kiến | Người bệnh | Đồng ý |
| `chiDinhBoSung` | Cần chỉ định bổ sung? | Đọc kết quả, ưu tiên lượt quay lại | Bác sĩ | Không |
| `canHoiChan` | Cần hội chẩn chuyên khoa? | Đọc kết quả, ưu tiên lượt quay lại | Bác sĩ | Không |
| `ketLuan` | Kết luận là gì? | Kết luận lượt khám | Bác sĩ | Ra về |
| `canKeDon` | Cần kê đơn thuốc? | Kết luận lượt khám | Bác sĩ | Không |
| `taiKham` | Có hẹn tái khám? | Kết luận lượt khám | Bác sĩ | Không |
| `doiThuoc` | Cần điều chỉnh đơn thuốc? | Xác nhận chi phí đơn thuốc | Người bệnh | Không |
| `layThuoc` | Lĩnh thuốc tại bệnh viện?; Có thuốc đã soạn cần nhận? | Xác nhận chi phí đơn thuốc | Người bệnh | Không |
| `conKhoan` | Còn khoản chưa thanh toán? | Xác nhận kết quả bảo lãnh | Thu ngân | Có |

Tên biến, giá trị và nhánh mặc định lấy theo Bảng 2 của [analysis/to-be-changes.md](../analysis/to-be-changes.md).
Phần còn lại là thiết kế của bản demo, chưa đối chiếu với form thật của Vinmec ⚠:

- Sơ đồ không quy định biến nào nhập ở bước nào. Cột "Hỏi ở form" do người làm T53 chọn: mỗi biến được hỏi ở một
  user task đứng trước cổng dùng nó.
- `dungBaoLanh` nhận cùng giá trị với `coBaoLanh`: giả định người bệnh có bảo lãnh trực tiếp thì dùng bảo lãnh đó khi
  thanh toán.
- `conKhoan` chỉ được hỏi ở nhánh có bảo lãnh. Lượt không dùng bảo lãnh giữ giá trị mặc định "Có", nên luôn đi qua
  *Thanh toán viện phí qua app hoặc QR*.
- Câu hỏi phụ thuộc chỉ hiện khi cần: `khachMoi` khi chưa khai hồ sơ trên app; `canHoiChan` khi không chỉ định bổ sung;
  `canKeDon` và `taiKham` khi kết luận là ra về; `layThuoc` khi không điều chỉnh đơn. Câu không hiện thì ghi giá trị
  mặc định.
- 23 user task còn lại không có câu hỏi, chỉ cần tick xác nhận đã làm xong.
- Form không có ô nhập chữ, nên không ghi được tên hay chẩn đoán vào Camunda.
- Vai trò chỉ là bộ lọc theo `candidateGroups`. API của bản Camunda local để mở, app không đăng nhập và gán mọi task cho
  tài khoản `demo` trước khi hoàn tất, nên đây chưa phải phân quyền thật.

## 4. Kiểm thử

**Tự động** (`npm test`, 30 test):

- `src/lib/kpi.test.ts`: các giá trị ở Bảng 2 và bốn bộ lọc.
- `src/lib/format.test.ts`: làm tròn, định dạng số, đọc CSV, gộp các dòng chờ chồng giờ.
- `src/tasks/forms.test.ts`: đọc file BPMN gốc và kiểm tra form khớp sơ đồ: form nào cũng gắn với một user task có
  thật, vai trò trùng `candidateGroups`, mỗi biến của cổng được đúng một câu hỏi ghi, giá trị nào sơ đồ kiểm tra thì
  form chọn được. Test này báo lỗi khi sơ đồ đổi mà form chưa sửa theo.

**Chạy thử trên Camunda 8.9.30** (`infra/docker-compose.yml`, ngày 10/12/2026). Bảy lượt được đi từ đầu đến cuối bằng
form của app; thao tác bấm do script điều khiển trình duyệt Chrome thực hiện, không gọi thẳng REST API.

Bảng 4. Bảy lượt chạy thử qua form

| Lượt | Lựa chọn trên form | Số user task | Kết thúc |
|---|---|---|---|
| 1 | Đã khai hồ sơ trên app; tự chi trả; có dấu hiệu cấp cứu | 5 | Đã chuyển cấp cứu |
| 2 | Khách cũ; BHYT; không cận lâm sàng; nhập viện | 7 | Chuyển nội trú |
| 3 | Khách mới; tự chi trả; chỉ xét nghiệm, chờ kết quả chuyên sâu | 11 | Đã thông báo kết quả sau |
| 4 | Khách cũ; bảo hiểm tư nhân, không bảo lãnh trực tiếp; từ chối chỉ định; chuyển viện | 10 | Đã chuyển viện |
| 5 | Khách cũ; tự chi trả; chẩn đoán hình ảnh rồi chỉ định bổ sung xét nghiệm; kê đơn, điều chỉnh đơn một lần, không lĩnh thuốc tại viện | 21 | Ra về, điều trị ngoại trú |
| 6 | Khách cũ; bảo hiểm tư nhân, có bảo lãnh trực tiếp; xét nghiệm và chẩn đoán hình ảnh; hội chẩn; kê đơn, lĩnh thuốc; hẹn tái khám | 21 | Ra về, có hẹn tái khám |
| 7 | Khách cũ; bảo hiểm tư nhân, có bảo lãnh trực tiếp; không cận lâm sàng; không kê đơn; bảo lãnh trả hết | 8 | Ra về, điều trị ngoại trú |

Bảy lượt đi qua đủ 33/33 user task, 78/78 phần tử (sự kiện, task, cổng), 41/41 nhánh ra của các cổng điều kiện và
6/6 kết thúc; cả bảy đều `COMPLETED`, không có incident (đọc lại bằng `/v2/element-instances/search` và
`/v2/incidents/search`).

Chưa thử: dùng app trong lúc trình duyệt đang đăng nhập Operate hoặc Tasklist. Proxy của Vite đã bỏ cookie trước khi
chuyển tiếp, nên lời gọi từ app không mang theo phiên đăng nhập đó.

## 5. Cấu trúc thư mục

```
app/
├── index.html
├── vite.config.ts          Proxy /camunda, cho phép đọc data/ và bpmn/ ở thư mục gốc
├── screenshots/            Hình 1, Hình 2
└── src/
    ├── App.tsx             Khung app (sidebar, thanh tiêu đề), chuyển giữa #dashboard và #tasks
    ├── data.ts             Đọc data/event_log.csv
    ├── styles.css          Token màu, font và style của mọi thành phần
    ├── ui/                 Ô chọn dùng chung cho bộ lọc
    ├── lib/                Đọc CSV, dựng lượt khám, tính KPI, định dạng số
    ├── dashboard/          Bộ lọc, ô số liệu, biểu đồ thanh, bảng
    └── tasks/              Gọi Camunda, định nghĩa form, màn hình form
```

Giao diện: CSS thuần, font Inter (`@fontsource/inter`), icon `lucide-react`. Màu nhấn duy nhất là xanh navy
`#1e3a64` lấy từ wireframe T46, khai một lần ở đầu `src/styles.css` (khối `:root` và khối `.force-dark` của sidebar).
Từ 640 px trở xuống, hai bảng của dashboard chuyển thành danh sách từng dòng; từ 640 đến 1279 px bảng "Lượt khám gần
đây" ẩn ba cột phụ (đặt lịch, thanh toán, cận lâm sàng).

## 6. Giới hạn

- Dashboard chỉ đọc `data/event_log.csv`; chưa lấy số từ các lượt chạy trên Camunda.
- Thời gian từng bước ở "Đường đi của lượt" là thời gian bấm form lúc demo, không phải thời gian khám.
- Form task demo cần proxy của Vite (`npm run dev` hoặc `npm run preview`). Đặt `app/dist/` lên một máy chủ tĩnh khác
  thì màn hình form báo chưa kết nối được Camunda.
