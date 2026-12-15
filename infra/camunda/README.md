# Hướng dẫn deploy và kiểm thử C1 to-be trên Camunda 8 (T50)

Tài liệu này phục vụ task **T50** (`#50`): deploy trực tiếp mô hình BPMN C1 to-be gốc tại [C1-kham-ngoai-tru.bpmn](../../bpmn/to-be/C1-kham-ngoai-tru.bpmn) (`processDefinitionId="Process_C1_ToBe"`, `isExecutable="true"`) lên **Camunda 8.9.30** qua Docker Compose và kiểm thử rẽ nhánh hai ca giả lập.

> **Lưu ý nguồn dữ liệu:** Hai bộ biến trong [ca-a.json](test-cases/ca-a.json) và [ca-b.json](test-cases/ca-b.json) hoàn toàn là **dữ liệu giả lập** nhằm xác minh điều kiện rẽ nhánh của biến `chuyenSau`, không phản ánh dữ liệu người bệnh thực tế và không dùng để đo thời gian chờ thực tế.

---

## 1. Điều kiện tiên quyết và khởi động Camunda

Từ thư mục gốc repo, khởi động Camunda theo [Quickstart](../README.md#quickstart).
Sau khi dịch vụ `camunda` healthy, có thể kiểm tra topology ngay từ thư mục gốc:

```bash
curl --fail-with-body http://localhost:8080/v2/topology
```

Trên Windows PowerShell, thay `curl` bằng `curl.exe` để tránh alias `Invoke-WebRequest`.

---

## 2. Chạy lại bằng script kiểm thử (khuyến nghị)

Từ thư mục gốc repo, chạy script [run_c1_test.py](run_c1_test.py). Script sử dụng thư viện chuẩn Python (xác định đường dẫn theo vị trí file, báo lỗi HTTP rõ ràng và **không tự xóa** deployment/instance sau khi chạy):

```bash
python infra/camunda/run_c1_test.py
```

Nếu muốn tự claim và complete các user task trên giao diện Web **Tasklist** (`http://localhost:8080/tasklist`, tài khoản `demo` / `demo`), dùng lệnh sau thay cho lệnh trên. Runner chỉ tạo instance sau khi deploy và để các user task chờ xử lý:

```bash
python infra/camunda/run_c1_test.py --no-complete
```

---

## 3. Chạy thủ công từng bước qua REST API v2 và Web UI

### Bước 3.1. Deploy BPMN gốc (không sao chép sang `infra/camunda/`)

Từ thư mục gốc repo:

```bash
curl --fail-with-body -F "resources=@bpmn/to-be/C1-kham-ngoai-tru.bpmn" http://localhost:8080/v2/deployments
```

Ghi lại giá trị chuỗi `processDefinitionKey` và `processDefinitionVersion` trả về trực tiếp từ phản hồi JSON ở trên (không tự lấy phiên bản mới nhất còn sót từ volume cũ).

### Bước 3.2. Khởi tạo Ca A (`chuyenSau: false`) và Ca B (`chuyenSau: true`)

Không truyền `awaitCompletion` vì quy trình có user task. Truyền `processDefinitionKey` dưới dạng **chuỗi** lấy từ Bước 3.1.

- **Ca A** (`variables` trong [ca-a.json](test-cases/ca-a.json)): kỳ vọng đi qua `T_DocKQ` ("Đọc kết quả, ưu tiên lượt quay lại") -> `T_KetLuan` ("Kết luận lượt khám") -> kết thúc tại `End_RaVe`.
- **Ca B** (`variables` trong [ca-b.json](test-cases/ca-b.json)): giữ nguyên bộ biến, chỉ đổi `"chuyenSau": true`, kỳ vọng đi qua `T_VeChoKQ` ("Cho người bệnh về chờ kết quả") -> `T_ThongBaoKQ` ("Thông báo kết quả chuyên sâu") -> kết thúc tại `End_KQSau`.

Ví dụ từ thư mục gốc repo với `<PROCESS_DEFINITION_KEY>` thu được từ Bước 3.1 (Linux/macOS hoặc Git Bash):

```bash
curl --fail-with-body -X POST http://localhost:8080/v2/process-instances \
  -H "Content-Type: application/json" \
  -d "{\"processDefinitionKey\":\"<PROCESS_DEFINITION_KEY>\",\"variables\":$(cat infra/camunda/test-cases/ca-a.json)}"
```

Lưu riêng `processInstanceKey` của Ca A và Ca B để theo dõi.

### Bước 3.3. Xử lý User Task và xác minh kết quả

- **Trên Web UI:** mở Tasklist tại `http://localhost:8080/tasklist` (`demo` / `demo`) để claim và complete từng task đúng theo `processInstanceKey` của Ca A và Ca B, sau đó kiểm tra trạng thái `Completed`, end event và `0` incident trên Operate (`http://localhost:8080/operate`).
- **Hoặc qua REST API v2:** lọc `POST /v2/user-tasks/search` theo `processInstanceKey` của từng ca (`state: "CREATED"`), gọi `POST /v2/user-tasks/{userTaskKey}/assignment` với `{"assignee":"demo"}` và `POST /v2/user-tasks/{userTaskKey}/completion` với `{}`, rồi xác minh qua:
  - `GET /v2/process-instances/{processInstanceKey}` (`state == "COMPLETED"`, `hasIncident == false`)
  - `POST /v2/element-instances/search` (có `END_EVENT` tương ứng `End_RaVe` hoặc `End_KQSau`)
  - `POST /v2/incidents/search` (`totalItems == 0`)

---

## 4. Kết quả kiểm thử đã xác minh (Camunda 8.9.30)

### Lượt kiểm thử ban đầu qua REST v2 (09/12/2026)

- **Môi trường:** Docker Engine `29.9.3`, image `camunda/camunda:8.9.30`, container `infra-camunda-1` trạng thái `Up (healthy)`, `GET /v2/topology` trả về broker `0` (`leader`, `healthy`, `gatewayVersion: "8.9.30"`).
- **Deploy:** `processDefinitionId="Process_C1_ToBe"`, `processDefinitionVersion=1`, `deploymentKey="2251799813685352"`, `processDefinitionKey="2251799813685353"`.
- **Phương thức xử lý & kiểm tra:** Complete toàn bộ 11 user task của mỗi ca qua Camunda 8 REST API v2 (`POST /v2/user-tasks/{userTaskKey}/assignment` + `completion`, lọc chặt theo `processInstanceKey`) và xác minh kết thúc qua API `/v2/process-instances/{key}`, `/v2/element-instances/search`, `/v2/incidents/search`.
- **Kết quả hai ca:**
  - **Ca A** (`processInstanceKey="2251799813685354"`): hoàn thành các user task `T_TraHoSo` -> ... -> `T_XNRieng` -> `T_DocKQ` -> `T_KetLuan`, đạt `state="COMPLETED"` lúc `2026-12-09T15:29:06.976Z`, `END_EVENT="End_RaVe"`, `0` incident.
  - **Ca B** (`processInstanceKey="2251799813685380"`): hoàn thành các user task `T_TraHoSo` -> ... -> `T_XNRieng` -> `T_VeChoKQ` -> `T_ThongBaoKQ`, đạt `state="COMPLETED"` lúc `2026-12-09T15:30:47.576Z`, `END_EVENT="End_KQSau"`, `0` incident.

### Chạy lại sau review PR #113 (10/12/2026)

**Xác minh qua REST v2.** Hai lượt chạy trên hai project Docker Compose riêng,
`vinmec-t50-review-1` và `vinmec-t50-review-2`, dùng image
`camunda/camunda:8.9.30`, volume riêng và cổng loopback lần lượt là `18081`
và `18082`. Cả hai phản hồi topology đều có `gatewayVersion=8.9.30`.

```bash
python infra/camunda/run_c1_test.py --base-url http://127.0.0.1:18081
python infra/camunda/run_c1_test.py --base-url http://127.0.0.1:18082
```

| Cổng | Ca A (`chuyenSau=false`) | Ca B (`chuyenSau=true`) | Incident |
| --- | --- | --- | --- |
| `18081` | `2251799813685320` · `COMPLETED` · `End_RaVe` | `2251799813685346` · `COMPLETED` · `End_KQSau` | 0 mỗi ca |
| `18082` | `2251799813685320` · `COMPLETED` · `End_RaVe` | `2251799813685346` · `COMPLETED` · `End_KQSau` | 0 mỗi ca |

Hai cluster cấp cùng giá trị key trong dữ liệu riêng của từng cluster. Cả hai
lượt hoàn tất 11 user task cho mỗi ca và trả `hasIncident=false` cho cả hai instance.

**Bằng chứng trên Operate.** Hai ảnh chụp từ lượt cổng `18081` cho thấy trạng
thái `Completed` và end event được tô xanh trong sơ đồ luồng thực thi.

- [Ảnh Operate Ca A](../../evidence/t50-camunda-operate-ca-a.png) · instance `2251799813685320` · `End_RaVe` (Ra về, điều trị ngoại trú).
- [Ảnh Operate Ca B](../../evidence/t50-camunda-operate-ca-b.png) · instance `2251799813685346` · `End_KQSau` (Đã thông báo kết quả sau).
