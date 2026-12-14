// Form của các user task trong C1 to-be (bpmn/to-be/C1-kham-ngoai-tru.bpmn).
// Mỗi câu hỏi ghi một biến điều khiển cổng; tên biến, giá trị và nhánh mặc định lấy theo
// analysis/to-be-changes.md, Bảng 2. Sơ đồ không quy định biến nào nhập ở bước nào: cách gán dưới đây là
// thiết kế của bản demo, mỗi biến được hỏi ở một user task đứng trước cổng dùng nó.
// Form không có ô nhập chữ, nên không ghi được tên hay chẩn đoán người bệnh vào Camunda.

export type Value = boolean | string
export type Variables = Record<string, Value>

/** Vai trò = `candidateGroups` của user task, xếp theo thứ tự lane trên sơ đồ. */
export const ROLES = [
  { id: 'nguoi_benh', label: 'Người bệnh' },
  { id: 'le_tan', label: 'Lễ tân' },
  { id: 'dieu_duong', label: 'Điều dưỡng' },
  { id: 'bac_si', label: 'Bác sĩ' },
  { id: 'ky_thuat_vien', label: 'Kỹ thuật viên cận lâm sàng' },
  { id: 'nha_thuoc', label: 'Nhà thuốc' },
  { id: 'thu_ngan', label: 'Thu ngân' },
]

/** Giá trị đưa mỗi cổng đi theo nhánh mặc định. Truyền hết lúc tạo lượt để Operate hiện đủ 18 biến. */
export const DEFAULT_VARIABLES: Variables = {
  daKhaiHoSo: false,
  khachMoi: false,
  hinhThucChiTra: 'tu_chi_tra',
  coBaoLanh: false,
  capCuu: false,
  canCLS: false,
  dongYChiDinh: true,
  loaiCLS: 'ca_hai',
  chuyenSau: false,
  chiDinhBoSung: false,
  canHoiChan: false,
  ketLuan: 'ra_ve',
  canKeDon: false,
  doiThuoc: false,
  layThuoc: false,
  dungBaoLanh: false,
  conKhoan: true,
  taiKham: false,
}

export interface Choice {
  variable: string
  /** Câu hỏi của cổng trên sơ đồ */
  question: string
  options: { value: Value; label: string }[]
  help?: string
  /** Biến thứ hai nhận cùng giá trị */
  alsoSets?: string
  /** Chỉ hỏi khi điều kiện đúng. Không hỏi thì ghi giá trị mặc định, để lần trả lời trước không còn hiệu lực. */
  when?: (answers: Variables) => boolean
}

const YES_NO = [
  { value: true, label: 'Có' },
  { value: false, label: 'Không' },
]

/** Hai cổng đầu quy trình đứng trước mọi user task, nên phải hỏi ngay lúc tạo lượt khám. */
export const START_FORM: Choice[] = [
  { variable: 'daKhaiHoSo', question: 'Đã khai hồ sơ trên app?', options: YES_NO },
  {
    variable: 'khachMoi',
    question: 'Khách mới hay khách cũ?',
    options: [
      { value: true, label: 'Mới' },
      { value: false, label: 'Cũ' },
    ],
    when: (answers) => answers.daKhaiHoSo === false,
  },
]

/** Câu hỏi theo `id` của user task. Task không có ở đây chỉ cần xác nhận đã làm xong. */
export const TASK_FORMS: Record<string, Choice[]> = {
  T_DinhDanh: [
    {
      variable: 'hinhThucChiTra',
      question: 'Hình thức chi trả?',
      options: [
        { value: 'tu_chi_tra', label: 'Tự chi trả' },
        { value: 'bhyt', label: 'BHYT' },
        { value: 'tu_nhan', label: 'Bảo hiểm tư nhân' },
      ],
    },
  ],
  T_KTBaoLanh: [
    {
      variable: 'coBaoLanh',
      question: 'Có bảo lãnh trực tiếp?',
      options: YES_NO,
      help: 'Câu trả lời cũng dùng cho cổng "Dùng bảo lãnh trực tiếp?" sau khi kết luận (biến dungBaoLanh).',
      alsoSets: 'dungBaoLanh',
    },
  ],
  T_DoSinhHieu: [{ variable: 'capCuu', question: 'Có dấu hiệu cấp cứu?', options: YES_NO }],
  T_Kham1: [{ variable: 'canCLS', question: 'Cần cận lâm sàng?', options: YES_NO }],
  T_ChiDinh: [
    {
      variable: 'loaiCLS',
      question: 'Chỉ định loại nào?',
      options: [
        { value: 'xet_nghiem', label: 'Chỉ xét nghiệm' },
        { value: 'cdha', label: 'Chỉ chẩn đoán hình ảnh' },
        { value: 'ca_hai', label: 'Cả hai' },
      ],
    },
    { variable: 'chuyenSau', question: 'Cần chờ kết quả chuyên sâu?', options: YES_NO },
  ],
  T_XacNhanCD: [
    {
      variable: 'dongYChiDinh',
      question: 'Người bệnh đồng ý thực hiện chỉ định?',
      options: [
        { value: true, label: 'Đồng ý' },
        { value: false, label: 'Từ chối' },
      ],
    },
  ],
  T_DocKQ: [
    { variable: 'chiDinhBoSung', question: 'Cần chỉ định bổ sung?', options: YES_NO },
    {
      variable: 'canHoiChan',
      question: 'Cần hội chẩn chuyên khoa?',
      options: YES_NO,
      when: (answers) => answers.chiDinhBoSung === false,
    },
  ],
  T_KetLuan: [
    {
      variable: 'ketLuan',
      question: 'Kết luận là gì?',
      options: [
        { value: 'ra_ve', label: 'Ra về' },
        { value: 'chuyen_vien', label: 'Chuyển viện' },
        { value: 'nhap_vien', label: 'Nhập viện' },
      ],
    },
    {
      variable: 'canKeDon',
      question: 'Cần kê đơn thuốc?',
      options: YES_NO,
      when: (answers) => answers.ketLuan === 'ra_ve',
    },
    {
      variable: 'taiKham',
      question: 'Có hẹn tái khám?',
      options: YES_NO,
      when: (answers) => answers.ketLuan === 'ra_ve',
    },
  ],
  T_XacNhanThuoc: [
    { variable: 'doiThuoc', question: 'Cần điều chỉnh đơn thuốc?', options: YES_NO },
    {
      variable: 'layThuoc',
      question: 'Lĩnh thuốc tại bệnh viện?',
      options: YES_NO,
      when: (answers) => answers.doiThuoc === false,
    },
  ],
  T_XacNhanBL: [{ variable: 'conKhoan', question: 'Còn khoản chưa thanh toán?', options: YES_NO }],
}

/** Câu trả lời ban đầu của một form: nhánh mặc định của từng cổng. */
export function initialAnswers(choices: Choice[]): Variables {
  return Object.fromEntries(choices.map((choice) => [choice.variable, DEFAULT_VARIABLES[choice.variable]]))
}

export function isAsked(choice: Choice, answers: Variables): boolean {
  return !choice.when || choice.when(answers)
}

/** Biến gửi lên Camunda khi hoàn tất form. */
export function toVariables(choices: Choice[], answers: Variables): Variables {
  const variables: Variables = {}
  for (const choice of choices) {
    const value = isAsked(choice, answers) ? answers[choice.variable] : DEFAULT_VARIABLES[choice.variable]
    variables[choice.variable] = value
    if (choice.alsoSets) variables[choice.alsoSets] = value
  }
  return variables
}
