# C3 – Thanh toán, bảo lãnh bảo hiểm (khám ngoại trú)

- **Loại:** Cốt lõi
- **Người phụ trách viết:** Huỳnh Duy Phúc (26410092)
- **Phạm vi:** từ lúc người bệnh khai báo hình thức chi trả khi đăng ký khám đến khi hoàn tất thanh toán
  (tự chi trả, bảo hiểm y tế – BHYT, bảo hiểm tư nhân có/không bảo lãnh viện phí) và nhận chứng từ.
  Không gồm thanh toán nội trú.
- **Nguồn bằng chứng** (truy cập 17/11/2026):
  1. Vinmec – *Hướng dẫn thủ tục thanh toán bảo hiểm tại Vinmec* (cập nhật 09/05/2026):
     https://www.vinmec.com/vie/bai-viet/huong-dan-thu-tuc-thanh-toan-bao-hiem-tai-vinmec-vi
  2. Vinmec – *Hướng dẫn dành cho khách hàng có Bảo hiểm Y tế* (cập nhật 17/10/2025):
     https://www.vinmec.com/vie/bai-viet/huong-dan-danh-cho-khach-hang-thanh-toan-khi-co-bao-hiem-y-te-vi
  3. Vinmec – *Các câu hỏi thường gặp về quyền lợi Bảo hiểm y tế tại Vinmec* (cập nhật 28/01/2026):
     https://www.vinmec.com/vi/huong-dan-khach-hang/bao-hiem/cac-cau-hoi-thuong-gap-ve-quyen-loi-bao-hiem-y-te-tai-vinmec
  4. Vinmec – *Quy trình khám chữa bệnh tại Vinmec* (cập nhật 19/10/2026):
     https://www.vinmec.com/huong-dan-khach-hang/quy-trinh-kham-chua-benh-tai-vinmec/
  5. Phỏng vấn thu ngân / bộ phận bảo hiểm (T25): Vinmec Central Park từ chối cung cấp (bảo mật, vận hành nội bộ);
     nhóm dùng giả định ở `interviews/notes/2026-12-08-thu-ngan-bao-hiem-01.md` (PV-TN-01, *không phải phỏng vấn*).
  6. Bộ Y tế – *Thông tư 01/2025/TT-BYT ngày 01/01/2025 quy định chi tiết và hướng dẫn thi hành một số điều của Luật Bảo
     hiểm y tế* (truy cập 20/11/2026):
     https://caselaw.vn/van-ban-phap-luat/413093-thong-tu-so-01-2025-tt-byt-ngay-01-01-2025-cua-bo-truong-bo-y-te-huong-dan-luat-bao-hiem-y-te

> Các nguồn 1–4 là hướng dẫn chung của hệ thống Vinmec, không riêng Vinmec Central Park.
> Mục đánh dấu **⚠** là suy luận hoặc nguồn chưa nói rõ. Phỏng vấn T25 không thực hiện được; giả định thống nhất cho
> từng mục (QL04, QL09, QN04, QN07, câu T25-09 đến T25-23) ở biên bản PV-TN-01.

## Actor

| Actor | Vai trò trong quy trình |
|---|---|
| Người bệnh / người nhà | Xuất trình giấy tờ, đóng tạm ứng hoặc thanh toán, ký chứng từ, nhận hoàn tiền |
| Quầy tiếp đón | Nhận và sao chụp giấy tờ tùy thân, thẻ bảo hiểm khi mở hồ sơ [4] |
| Bác sĩ | Chỉ định dịch vụ, làm căn cứ dự trù chi phí để thu tạm ứng [1] |
| Thu ngân (khoa khám bệnh) | Thu tạm ứng / viện phí, lập bảng kê và biên lai [1][2][4]; hoàn tạm ứng ⚠ ([1] chỉ ghi "bệnh viện" hoàn trả) |
| Quầy bảo hiểm (bộ phận bảo lãnh) | Liên hệ công ty bảo hiểm xin bảo lãnh ⚠ ([1] chỉ ghi "Vinmec" liên hệ); kiểm tra giấy tờ BHYT và chi trả phần BHYT [2] |
| Nhà thuốc bệnh viện | Cấp thuốc theo đơn [2] |
| Công ty bảo hiểm tư nhân *(bên ngoài)* | Xét duyệt bảo lãnh viện phí hoặc hồ sơ bồi thường [1] |
| Cơ quan Bảo hiểm xã hội *(bên ngoài)* | Thanh toán phần chi phí thuộc quỹ BHYT cho bệnh viện ⚠ |

## Khách hàng của quy trình

- **Chính:** người bệnh khám ngoại trú, cần biết rõ số tiền phải trả và được hưởng đúng quyền lợi bảo hiểm.
- **Liên quan:** công ty bảo hiểm tư nhân (nhận hồ sơ, chứng từ đã ký), cơ quan BHXH (nhận dữ liệu thanh toán BHYT),
  bộ phận tài chính Vinmec (doanh thu, công nợ bảo hiểm).

## Các bước (mô tả bằng lời)

**A. Khai báo hình thức chi trả (khi đăng ký khám, xem C1/C4)**

1. Người bệnh xuất trình giấy tờ tùy thân (CCCD/VNeID/hộ chiếu, giấy khai sinh với trẻ em) và thẻ bảo hiểm (nếu có)
   tại Quầy tiếp đón; quầy sao chụp giấy tờ, thẻ vào hồ sơ [1][4].
2. Xác định hình thức chi trả: **tự chi trả**, **BHYT**, hoặc **bảo hiểm tư nhân**. Với bảo hiểm tư nhân, kiểm tra
   công ty bảo hiểm có **ký bảo lãnh trực tiếp với Vinmec** hay không — chỉ khi có mới làm thủ tục bảo lãnh [1].

**B. Nhánh bảo hiểm tư nhân có bảo lãnh trực tiếp**

3. Người bệnh đóng **tạm ứng** theo quy định của bệnh viện; mức tạm ứng dựa trên chi phí dự kiến theo chỉ định ban đầu
   của bác sĩ. Đóng xong có thể sử dụng dịch vụ ngay [1].
4. Người bệnh ký đơn yêu cầu bồi thường theo mẫu của công ty bảo hiểm (nếu công ty yêu cầu) [1].
5. Người bệnh khám, làm cận lâm sàng (C1, C2). Phát sinh chỉ định mới vượt mức đã tạm ứng → đóng thêm tạm ứng lúc thanh
   toán chỉ định (giả định T25-14 ở nguồn 5) ⚠.
6. Khi khám xong và có đủ hồ sơ, kết quả, **Vinmec liên hệ công ty bảo hiểm để bảo lãnh** viện phí; thời gian xử lý
   dự kiến **15–45 phút** tùy công ty [1]. Bộ phận thực hiện (quầy bảo hiểm) nguồn không nêu ⚠.
   Người bệnh chờ xong bảo lãnh rồi mới lấy thuốc (BN-01; giả định T25-22 ở nguồn 5) ⚠.
7. Người bệnh có thể **không chờ bảo lãnh**: khi đó thanh toán toàn bộ và tự nộp hồ sơ bồi thường; công ty bảo hiểm
   thanh toán trực tiếp cho người bệnh nếu được chấp thuận [1].
8. Nhận kết quả bảo lãnh: chấp thuận toàn bộ, chấp thuận một phần, hoặc từ chối ⚠ (nguồn không mô tả cách xử lý khi từ chối).
9. Người bệnh **ký xác nhận trên thư bảo lãnh** và thanh toán các chi phí **ngoài phạm vi bảo lãnh** (nếu có) [1].
10. Bệnh viện **hoàn lại tạm ứng** sau khi trừ các chi phí công ty bảo hiểm không chấp thuận [1] (bộ phận thực hiện ⚠).

**C. Nhánh BHYT**

> ⚠ Nguồn [3] không nói Vinmec Central Park có khám BHYT hay không; trang chỉ khuyên liên hệ trực tiếp
> bệnh viện trước khi đến nếu khám ngoài giờ hành chính, ngày nghỉ, ngày lễ.
> Nhánh này chỉ giữ lại nếu Central Park có hợp đồng khám chữa bệnh BHYT (hỏi ở T25).
> BHYT thường áp dụng trong giờ hành chính (8h–17h, thứ Hai–thứ Sáu); ngoài giờ chỉ được thanh toán nếu bệnh viện có
> tổ chức khám BHYT vào thời gian đó [3].

11. Khách mới điền phiếu đăng ký tại Quầy đăng ký (khách cũ không cần) [2].
12. Người bệnh khám và **thanh toán toàn bộ viện phí phát sinh** tại Quầy thu ngân của khoa khám bệnh; lĩnh thuốc theo
    đơn tại nhà thuốc bệnh viện (nếu có) [2].
13. Người bệnh xuất trình giấy tờ để được thanh toán BHYT [2]:
    - **Đúng tuyến:** thẻ BHYT còn giá trị; giấy tờ tùy thân có ảnh (trẻ em: giấy khai sinh); bảng kê phí dịch vụ và
      đơn thuốc (nếu có); nếu thẻ không đăng ký khám chữa bệnh ban đầu tại Vinmec thì thêm giấy chuyển bệnh theo mẫu
      Thông tư 01/2025/TT-BYT.
    - **Trái tuyến:** như trên, kèm giấy chuyển viện theo mẫu Bộ Y tế; nếu chuyển qua tuyến trung gian thì thêm bản
      photo giấy chuyển viện ban đầu.
14. Tại **Quầy bảo hiểm**, người bệnh **nhận lại** số tiền viện phí theo chế độ BHXH và **thanh toán** phần thuốc ngoài
    phạm vi BHXH (nếu có) [2]. Số tiền BHYT chi trả phụ thuộc mức hưởng 100% / 95% / 80% theo đối tượng; khám ngoại trú
    không đúng tuyến được hưởng theo tỉ lệ tùy cơ sở thuộc cấp cơ bản hay chuyên sâu, có trường hợp 50%, có trường hợp
    vẫn 100% mức hưởng (danh mục Phụ lục 1 Thông tư 01/2025/TT-BYT [6]) [3] (⚠ nguồn không nói
    Vinmec Central Park thuộc tuyến nào). Người bệnh tự chịu phần cùng chi trả, **chênh lệch giữa giá Vinmec và mức
    BHYT thanh toán**, và chi phí ngoài phạm vi quỹ BHYT [3].

**D. Nhánh tự chi trả**

15. Người bệnh thanh toán viện phí tại thu ngân theo các dịch vụ đã sử dụng ⚠ (nguồn không mô tả riêng nhánh này).

**E. Hoàn tất (mọi nhánh)**

16. Người bệnh ký chứng từ thanh toán: **2 bảng kê** và **1 biên lai viện phí**; người dùng bảo hiểm tư nhân ký thêm
    bản **thanh toán bảo hiểm** [4]. (Nguồn [4] còn nêu *cam kết thanh toán* và *phiếu xác nhận bồi thường bảo hiểm*
    ở Bước 7–8, mà sơ đồ [4] ghi là "Tạm ứng nhập viện" và "Thanh toán ra viện", tức nội trú, nên không đưa vào quy
    trình ngoại trú.)
17. Người bệnh nhận chứng từ, hóa đơn ⚠ (hình thức hóa đơn điện tử/giấy chưa rõ) → kết thúc lượt khám (C1).

## Các kết quả có thể

- Tự chi trả: thanh toán đủ, nhận bảng kê và biên lai.
- Bảo lãnh **chấp thuận toàn bộ**: người bệnh chỉ trả phần ngoài phạm vi bảo lãnh, được hoàn tạm ứng [1].
- Bảo lãnh **chấp thuận một phần**: hoàn tạm ứng sau khi trừ phần không được chấp thuận [1].
- Bảo lãnh **bị từ chối** hoặc công ty bảo hiểm **chưa ký bảo lãnh** với Vinmec: người bệnh tự thanh toán và tự nộp
  hồ sơ bồi thường ⚠.
- Người bệnh **không chờ bảo lãnh**: tự thanh toán, tự nộp hồ sơ bồi thường [1].
- BHYT **được chi trả** theo mức hưởng (đúng tuyến hoặc trái tuyến); người bệnh trả phần đồng chi trả và chênh lệch giá.
- BHYT **không được chi trả**: dịch vụ ngoài phạm vi (vd khám sức khỏe định kỳ) [3], khám ngoài giờ bệnh viện không
  tổ chức khám BHYT ⚠, hoặc thiếu giấy tờ ⚠ → người bệnh tự chi trả toàn bộ. Không có giấy chuyển tuyến thì khám không đúng
  tuyến: mức hưởng tùy cấp và loại cơ sở [3], có thể không được chi trả (người bệnh tự trả); cấp của Central Park chưa
  rõ ⚠ (giả định T25-10 ở nguồn 5).

## Cổng điều kiện dự kiến (nếu mô hình hóa)

Dùng cho BPMN C3 (T35). Mục tiêu rubric: > 7 cổng điều kiện và có cặp split/join song song.

1. Người bệnh có bảo hiểm không? → Không (tự chi trả) / BHYT / Bảo hiểm tư nhân
2. (Tư nhân) Công ty bảo hiểm có ký bảo lãnh trực tiếp với Vinmec? → Có / Không
3. (Tư nhân) Công ty có yêu cầu đơn bồi thường theo mẫu? → Có / Không
4. Phát sinh chỉ định vượt mức đã tạm ứng? → Thu thêm tạm ứng / Không ⚠
5. Người bệnh có chờ bảo lãnh? → Chờ / Không chờ (tự thanh toán, tự claim)
6. Kết quả bảo lãnh? → Chấp thuận toàn bộ / Một phần / Từ chối
7. Số tiền đã đóng (tạm ứng hoặc viện phí) so với số người bệnh phải chịu, gồm cả chi phí ngoài phạm vi bảo lãnh
   hoặc ngoài phạm vi BHYT? → Thu thêm phần thiếu / Hoàn lại phần dư / Vừa đủ
8. (BHYT) Khám trong thời gian bệnh viện tổ chức khám BHYT [3]? → Có / Không (tự chi trả ⚠)
9. (BHYT) Thẻ đăng ký khám ban đầu tại Vinmec? → Có / Không (cần giấy chuyển tuyến)
10. (BHYT) Có giấy chuyển tuyến hợp lệ? → Có (hưởng trái tuyến / đúng tuyến) / Không (khám không đúng tuyến: mức hưởng tùy
    cấp và loại cơ sở, có thể không được chi trả [3] ⚠; giả định T25-10)
11. Có đơn thuốc? → Lĩnh thuốc / Không

Thêm khi vẽ BPMN (T35):

12. Người bệnh tự yêu cầu bảo hiểm tư nhân bồi thường? → Có (tự nộp hồ sơ bồi thường, bước 7) / Không. Có khi công ty
    bảo hiểm chưa ký bảo lãnh với Vinmec hoặc người bệnh không chờ bảo lãnh [1], hoặc bảo lãnh bị từ chối ⚠.
13. (BHYT) Khách lần đầu đăng ký khám? → Có (điền phiếu đăng ký, bước 11) / Không [2]
14. Sau khi khám: lượt khám thanh toán theo hình thức nào? → Tự chi trả / Bảo lãnh / BHYT (rẽ lại theo hình thức đã
    khai ở cổng 1)

**Song song (split/join) trên BPMN (T35):** sau khi thu ngân lập bảng kê, biên lai — nhánh 1 *người bệnh ký bảng kê,
biên lai, nhận chứng từ* [4], nhánh 2 *cổng 11 → nhà thuốc cấp thuốc* [2] → join → kết thúc. Nguồn nêu cả hai việc nhưng
không nêu thứ tự, nên cặp song song là giả định ⚠. Không dùng cặp *gửi hồ sơ bảo lãnh ‖ lĩnh thuốc*: phải có kết quả bảo
lãnh mới biết số tiền người bệnh trả, và BN-01 kể lấy thuốc sau khi xong bảo lãnh (giả định T25-22 ở nguồn 5). Với BHYT,
[2] ghi lĩnh thuốc ngay sau khi thanh toán (bước 12); sơ đồ gom việc lĩnh thuốc về cuối cho mọi hình thức (đơn giản hóa).

## Liên kết với quy trình khác

- **C1 Khám ngoại trú:** C3 bắt đầu từ bước đăng ký (khai báo bảo hiểm) và kết thúc lượt khám.
- **C4 Đặt lịch:** thông tin bảo hiểm có thể được hỏi trước khi đến ⚠.
- **M2 Đánh giá KPI:** thời gian chờ duyệt bảo lãnh (QN04), tỉ lệ từ chối bảo lãnh, khiếu nại về chi phí (QN07).
- **S3 Khiếu nại:** tranh chấp bảo lãnh hoặc chi phí (QL09).
