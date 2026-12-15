# Soát chính tả, định dạng báo cáo (T58)

- **Người soát:** Huỳnh Duy Phúc (26410092)
- **Ngày soát:** 14/12/2026, đợt 1, trên các file chương trong `report/sections/` trước khi ghép `report.docx` (T54).
- **Phạm vi:** file trên `main` (`01-gioi-thieu.md`, `04-phan-tich-quy-trinh.md`) và file của các PR báo cáo đang mở:
  #118 (`6e2287c`), #122 (`ecb2575`), #123 (`29e3dce`), #124 (`57c94d0`), cùng các mục 3.1, 3.5 và phần C3 của 4.2, 4.3
  do người soát viết. Khung `report.docx` (#117) và bản Word ghép chưa soát: cần soát lại đợt 2 khi chị Tố ghép xong.

## 1. Quy tắc dùng để soát

Bảng 1. Quy tắc định dạng áp cho báo cáo

| Quy tắc | Nguồn |
|---|---|
| Tên bảng đặt **trên** bảng, tên hình đặt **dưới** hình; có mục lục hình, bảng, viết tắt, tài liệu tham khảo | Rubric, sheet "Hướng dẫn" của file phân công; `CONTRIBUTING.md` mục 4 |
| Bảng, hình đánh số theo chương (Bảng 3.1, Hình 3.2), liên tục trong chương | Hướng dẫn của chị Tố ở issue #54 |
| Không để lại ký hiệu `⚠` hay chỗ trống trong phần ghép báo cáo; chỗ chưa có nguồn thì nói bằng chữ | Issue #54 |
| Số liệu lấy từ `data/event_log.csv` phải ghi là dữ liệu mô phỏng | Issue #54; `data/README.md` |
| Không ghi tên, chẩn đoán hay ảnh người bệnh | Rubric; `README.md` mục Bảo mật |

Cách soát: một script đọc từng file `.md`, kiểm tra vị trí tên hình so với dòng ảnh, tên bảng so với bảng, bảng không có
tên, số hình và số bảng trùng, ký hiệu `⚠`, dấu cách thừa, cách viết hai kiểu của cùng một từ; sau đó đọc lại bằng mắt
những chỗ script báo. Script không thay được việc đọc chính tả từng câu, nên mục 4 để lại việc soát chính tả trên bản Word.

## 2. Lỗi cần sửa trong từng file

Bảng 2. Lỗi định dạng theo file

| File (PR) | Lỗi | Sửa |
|---|---|---|
| `03-2-tiep-don.md` (#124) | Tên "Hình 3.6" đặt **trên** ảnh BPMN C1 | Chuyển xuống dưới dòng ảnh |
| `04-3-to-be-c1.md` (#124) | Tên "Hình 4.1" đặt **trên** ảnh BPMN C1 to-be | Chuyển xuống dưới dòng ảnh |
| `03-2-tiep-don.md`, `03-3-kham-lam-sang.md` (#124) | Bảng "Bên tham gia" không có tên bảng | Thêm tên ở trên, ví dụ "Bảng 3.x. Các bên tham gia quy trình tiếp đón" |
| `03-2-tiep-don.md`, `03-3-kham-lam-sang.md` (#124) | Hai file cùng dùng Bảng 3.5 và 3.6; câu "(Bảng 3.5)", "(Bảng 3.6)" ở 3.3 trỏ nhầm sang bảng của 3.2 | Đánh số tiếp, hoặc nhắc bảng bằng tên |
| `02-phuong-phap-thuc-hien.md` (#118) | Hình 2.1 trỏ tới `../assets/hinh-2-1-quy-trinh-thuc-hien.png` chưa có trong repo (CI `bpmn` đang fail vì link hỏng) | Thêm file PNG như chị Tố đã nhắc trong PR |
| `04-phan-tich-quy-trinh.md` (`main`); `04-de-xuat-cai-tien.md` (#122); `04-1-diem-nghen-nguyen-nhan-goc.md` (#123) | Viết hai kiểu: "tỉ lệ" (8 chỗ) và "tỷ lệ" (2 chỗ) trong cùng file chương 4; #122, #123 dùng "tỷ lệ". Tính mọi file: 21 chỗ "tỉ lệ", 5 chỗ "tỷ lệ" | Chọn một kiểu cho cả báo cáo; đa số đang là "tỉ lệ" |

## 3. Lỗi chỉ lộ ra khi ghép nhiều file

**Số hình, số bảng trùng giữa các file.** Mỗi người đánh số trong file của mình, nên khi ghép nhiều số bị dùng lại. Khung
`report.docx` (#117) đã dùng trường SEQ, nên số sẽ được đánh lại khi ghép; việc cần làm là **mọi câu nhắc tới một bảng
hay hình trong bài phải sửa theo số mới**, hoặc nhắc bằng tên.

Bảng 3. Số hình, số bảng đang bị nhiều file cùng dùng

| Số | File đang dùng |
|---|---|
| Bảng 2.1, 2.2; Hình 2.1 | `02-phuong-phap-thuc-hien.md` (#118), `02-1-kien-truc-quy-trinh.md` (#123) |
| Bảng 3.1 – 3.4 | `03-1-dat-lich.md`, `03-4-can-lam-sang.md` (#123); 3.3, 3.4 thêm `03-2-tiep-don.md` (#124) |
| Bảng 3.5 – 3.9 | `03-4-can-lam-sang.md` (#123), `03-2-tiep-don.md`, `03-3-kham-lam-sang.md` (#124) |
| Bảng 4.1 – 4.5 | `04-phan-tich-quy-trinh.md` (`main`), `04-1-diem-nghen-nguyen-nhan-goc.md` (#123), `04-2-giai-phap-cai-tien-c1.md`, `04-3-to-be-c1.md` (#124), `04-de-xuat-cai-tien.md` (#122), các file C3 của 4.2, 4.3 |
| Hình 4.1 – 4.3 | `04-phan-tich-quy-trinh.md`, `04-1-diem-nghen-nguyen-nhan-goc.md`, `04-3-to-be-c1.md`, `04-3-to-be-c3.md`, `04-de-xuat-cai-tien.md` |

**Ký hiệu `⚠` còn sót.** Số chỗ đếm được: `04-phan-tich-quy-trinh.md` 9, `03-3-kham-lam-sang.md` 5, `03-2-tiep-don.md` 4,
`04-2-giai-phap-cai-tien-c1.md` 4, `01-gioi-thieu.md` 1, `02-phuong-phap-thuc-hien.md` 1, `04-1-diem-nghen-nguyen-nhan-goc.md`
1, `04-3-to-be-c1.md` 1. Các mục 3.1, 3.5 và phần C3 của 4.2, 4.3 đã đổi hết sang chữ ("chưa có nguồn", "giả định của
nhóm").

**Hai cấu trúc chương.** `04-phan-tich-quy-trinh.md` trên `main` (T51) và `04-de-xuat-cai-tien.md`, `03-mo-hinh-hoa-bpmn-
va-phan-tich.md` (#122) viết theo cấu trúc cả chương, còn khung #117 và các PR #123, #124 chia theo mục 3.1–3.6, 4.1–4.4.
Khi ghép cần chọn một nguồn cho mỗi mục để không có hai đoạn cùng nói một việc, như chị Tố đã ghi ở issue #54.

## 4. Việc soát tiếp trên bản Word (đợt 2)

Bảng 4. Danh sách kiểm tra bản `report.docx`

| Việc | Cách kiểm |
|---|---|
| Cập nhật trường (mục lục, mục lục hình, mục lục bảng) | Ctrl+A, F9; mục lục hình và bảng phải có đủ mọi tên hình, tên bảng |
| Tên bảng trên, tên hình dưới; mọi bảng và hình đều có tên, kể cả bảng nhỏ "Bên tham gia" | Đọc lướt từng trang |
| Câu nhắc tới bảng, hình khớp số mới sau khi ghép | Tìm "Bảng " và "Hình " trong văn bản, đối chiếu với tên |
| Tài liệu tham khảo gộp một danh mục, bỏ trùng, cùng một chuẩn trích dẫn; số [n] trong bài khớp danh mục | Đối chiếu từng [n] |
| Bảng viết tắt đủ các chữ viết tắt dùng trong bài (BPMN, BHYT, CLS, VA, BVA, NVA, KPI, HIS…) | Tìm chữ in hoa trong bài |
| Không còn `⚠`, chỗ trống, ghi chú "Người viết", "đánh lại khi ghép" ở đầu mỗi mục | Tìm "⚠", "Người viết", "đánh lại" |
| Một kiểu chính tả cho từ có hai cách viết ("tỉ lệ" hay "tỷ lệ", "hủy" hay "huỷ") | Tìm cả hai kiểu |
| Số liệu từ event log có ghi "mô phỏng" | Tìm "phút", "đồng/lượt" |
| Không có tên, chẩn đoán, ảnh người bệnh | Đọc lại các trích lời kể BN-01 đến BN-03 |
