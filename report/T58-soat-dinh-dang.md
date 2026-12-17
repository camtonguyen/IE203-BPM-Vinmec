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

## 5. Kết quả soát đợt 2 trên `report.docx`

- **Ngày soát:** 16/12/2026, trên `report/report.docx` của `main` sau khi gộp PR #130 (commit `b315bac`).
- **Cách soát:** một script đọc `word/document.xml` của file Word, kiểm tra theo từng dòng của Bảng 4; những chỗ script
  báo được đọc lại bằng mắt. Chưa mở file bằng Word nên chưa kiểm tra số trang của mục lục, và chưa đọc chính tả từng câu.

Bảng 5. Kết quả soát bản Word theo danh sách ở Bảng 4

| Việc | Kết quả |
|---|---|
| Tên bảng trên, tên hình dưới; mọi bảng, hình có tên | Đạt: 46 bảng, 13 hình trong chương 1–5, không có bảng hay hình thiếu tên hoặc đặt sai chỗ |
| Số bảng, hình liên tục theo chương, không trùng | Đạt; mọi câu nhắc "Bảng x.y", "Hình x.y" đều trỏ tới tên có thật |
| Mục lục hình, mục lục bảng | Đạt: 59 dòng, khớp 59 tên bảng và hình. Số trang cần mở Word, bấm F9 |
| Tài liệu tham khảo | Đạt: 92 mục, không trùng; mọi số [n] trong bài đều có trong danh mục và mọi mục đều được trích |
| Bảng viết tắt | **Thiếu** KPI (dùng 14 lần), JCI (4 lần), BHXH (2 lần) |
| Không còn `⚠`, "Người viết", "đánh lại" | Đạt; còn một `⚠` ở mục 4.1 nhưng là câu giải thích ký hiệu trong Hình 4.1, giữ lại |
| Một kiểu chính tả | **Chưa thống nhất:** 13 chỗ "tỉ lệ", 5 chỗ "tỷ lệ" (`00-tom-tat-mo-dau.md`, `05-ket-luan.md`, `04-1-diem-nghen-nguyen-nhan-goc.md`, `04-de-xuat-cai-tien.md`). "hủy", "kỹ", "lý do", "quy trình" đã thống nhất |
| Bảo mật người bệnh | Đạt: không thấy tên người bệnh; "chẩn đoán" chỉ xuất hiện trong "chẩn đoán hình ảnh" và mô tả bước quy trình |
| Lỗi ở Bảng 2 (đợt 1) | Đã sửa hết, trừ "tỉ lệ"/"tỷ lệ" như trên |

Phụ lục A dùng lại bảng của bộ câu hỏi phỏng vấn nên tên bảng vẫn là "Bảng 1", "Bảng 2", "Bảng 3", không theo số chương
và không có trong mục lục bảng. Đề xuất đổi thành "Bảng A.1", "Bảng A.2", "Bảng A.3".

### Đọc chính tả từng câu (17/12/2026)

Đọc hết 20 file trong `report/sections/` (bỏ `04-phan-tich-quy-trinh.md` vì không được ghép), kèm script dò từ lặp,
khoảng trắng quanh dấu câu và ngoặc chưa đóng. Không có lỗi sai dấu, sai hỏi/ngã hay gõ nhầm. Còn các câu thiếu chữ và
chỗ viết chưa thống nhất ở Bảng 6.

Bảng 6. Câu cần sửa sau khi đọc chính tả

| File:dòng | Hiện tại | Đề xuất |
|---|---|---|
| `03-mo-hinh-hoa-bpmn-va-phan-tich.md:9` | "Dược sĩ tiếp nhận rà soát chỉ định" | "Dược sĩ tiếp nhận đơn và rà soát chỉ định" |
| `03-mo-hinh-hoa-bpmn-va-phan-tich.md:13` | "dược sĩ phát thuốc đối chiếu thuốc, hàm lượng" | "dược sĩ phát thuốc sẽ đối chiếu thuốc, hàm lượng" |
| `02-phuong-phap-thuc-hien.md:19` | "được hỏi chấp thuận trước khi hỏi" | "được hỏi ý kiến chấp thuận trước khi phỏng vấn" |
| `03-4-can-lam-sang.md:96` | "ở mục 4.2" | "ở Mục 4.2" (các chỗ khác viết hoa) |
| `05-ket-luan.md:1` | "Chương 5. KẾT LUẬN" | "CHƯƠNG 5. KẾT LUẬN" (cho giống "CHƯƠNG 4") |
| Tài liệu tham khảo cuối `04-2-*`, `04-3-*` | "...BN-03* `interviews/notes/`" | thêm dấu phẩy trước đường dẫn như các mục khác |

**Việc còn lại:** thêm KPI, JCI, BHXH vào bảng viết tắt (khung `report/khung.docx`); đổi 5 chỗ "tỷ lệ" thành "tỉ lệ";
đánh lại số bảng ở Phụ lục A; sửa các câu ở Bảng 6; dựng lại `report.docx` bằng `python report/build_report.py`,
mở Word bấm F9 và xem lại trình bày.
