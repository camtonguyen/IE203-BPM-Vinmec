# Camunda 8 cho demo IE203 – Vinmec

Docker Compose chạy Orchestration Cluster **8.9.30** (Zeebe, Operate, Tasklist
và Admin) với H2 lưu trên volume. Cấu hình dùng phần Orchestration Cluster
của [bản Docker Compose nhẹ chính thức của Camunda 8.9](https://docs.camunda.io/docs/8.9/self-managed/quickstart/developer-quickstart/docker-compose/).

## Quickstart

Từ một checkout sạch, chạy tất cả lệnh Quickstart ở **thư mục gốc repo**
(`IE203-BPM-Vinmec`). Cần Docker đang chạy, Docker Compose v2.24 trở lên,
Python 3 và hai cổng local `8080` và `26500` còn trống. Runner dùng thư viện
chuẩn Python nên không cần cài `requirements.txt` cho demo này.

### 1. Khởi động Camunda

```bash
docker compose -f infra/docker-compose.yml up -d --wait
docker compose -f infra/docker-compose.yml ps
```

Lệnh `up` chỉ khởi động Camunda, không tự chạy quy trình C1 hay khởi động React.
Lệnh `ps` phải hiển thị dịch vụ `camunda` ở trạng thái `healthy`.

### 2. Deploy BPMN và chạy hai ca

```bash
python infra/camunda/run_c1_test.py
```

Nếu máy không có lệnh `python`, dùng `py -3` trên Windows hoặc `python3` trên
macOS/Linux, với cùng đường dẫn script và tham số.

Runner deploy [BPMN C1 to-be](../bpmn/to-be/C1-kham-ngoai-tru.bpmn), tạo hai ca
giả lập và tự hoàn tất các user task. Nếu muốn tự xử lý từng ca, dùng lệnh sau
**thay cho** lệnh tự động ở trên:

```bash
python infra/camunda/run_c1_test.py --no-complete
```

Sau khi deploy, `--no-complete` chỉ tạo hai instance và để các user task chờ
xử lý. Mở [Tasklist](http://localhost:8080/tasklist), đăng nhập bằng tài khoản
demo local `demo` / `demo`, rồi nhận và hoàn tất các task của từng ca theo hai
`processInstanceKey` vừa in ra.

### 3. Kiểm tra trên Operate

Mở [Operate](http://localhost:8080/operate), đăng nhập `demo` / `demo` và tìm
theo hai `processInstanceKey` **mới** mà runner in ra. Dùng key của chính lượt
chạy này khi tra cứu. Hai ảnh T50 minh họa kết quả mong đợi:

| Ca | Trạng thái | End event | Incident | Ví dụ từ T50 |
| --- | --- | --- | --- | --- |
| A | `COMPLETED` | `End_RaVe` | 0 | [Ảnh Operate Ca A](../evidence/t50-camunda-operate-ca-a.png) |
| B | `COMPLETED` | `End_KQSau` | 0 | [Ảnh Operate Ca B](../evidence/t50-camunda-operate-ca-b.png) |

### Xử lý lỗi và dừng demo

- Nếu cổng `8080` hoặc `26500` đang bận, kiểm tra dịch vụ đang giữ cổng. Giải
  phóng cổng nếu có thể, hoặc đổi cổng host trong cấu hình Compose dùng riêng
  cho lượt chạy. Nếu đổi cổng HTTP, cập nhật URL trên trình duyệt và truyền
  `--base-url http://localhost:<cổng-host>` cho runner. `--base-url` chỉ đổi
  địa chỉ runner gọi, không đổi cổng do Compose ánh xạ.
- Nếu `up --wait` báo lỗi hoặc `camunda` chưa `healthy`, kiểm tra Docker đang
  chạy, xem `docker compose -f infra/docker-compose.yml ps -a` và
  `docker compose -f infra/docker-compose.yml logs camunda-data-init camunda`
  trước khi chạy runner. Khi Camunda đã sẵn sàng, có thể kiểm tra REST bằng
  `curl --fail-with-body http://localhost:8080/v2/topology` (dùng `curl.exe`
  trong Windows PowerShell).

Dừng demo và giữ dữ liệu trong volume bằng lệnh sau, không thêm `-v`:

```bash
docker compose -f infra/docker-compose.yml down
```

## Deploy BPMN

Compose cung cấp REST tại `http://localhost:8080/v2` và gRPC tại
`localhost:26500`, cả hai trên loopback. Giao diện
[Admin](http://localhost:8080/admin) dùng cùng tài khoản demo local.

Mở hoặc tạo sơ đồ trên **Camunda 8** trong Camunda Desktop Modeler. Sơ đồ phải
có process thực thi được (`isExecutable="true"`) và tương thích Camunda 8.
Trong hộp thoại **Deploy**, chọn **Camunda 8 Self-Managed**, nhập Cluster URL
`http://localhost:8080/v2` và chọn **None** cho xác thực API local.

Có thể deploy trực tiếp qua REST. Từ thư mục gốc repo, trỏ thẳng tới file BPMN C1 to-be gốc:

```bash
curl --fail-with-body -F "resources=@bpmn/to-be/C1-kham-ngoai-tru.bpmn" http://localhost:8080/v2/deployments
```

Xem hướng dẫn deploy, tạo instance và bộ dữ liệu kiểm thử hai ca giả lập của T50 tại [camunda/README.md](camunda/README.md).
