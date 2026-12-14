import { parseCsv } from './csv.ts'

// Tên hoạt động lấy đúng theo danh mục ở data/HUONG-DAN-GHI-THOI-GIAN.md, mục 3.
const RECEPTION = 'Tiếp đón - mở hồ sơ'
const FIRST_EXAM = 'Khám lần 1'
export const WAIT_RESULT = 'Chờ kết quả'
export const WAIT_GUARANTEE = 'Chờ bảo lãnh'
/** Hoạt động chờ là hoạt động có tên bắt đầu bằng chữ này. */
const WAIT_PREFIX = 'Chờ'
/** Lượt có ít nhất một dòng thuộc nhóm này thì tính là có cận lâm sàng (CLS). */
const CLS_ACTIVITIES = ['Xét nghiệm - lấy mẫu', 'Chẩn đoán hình ảnh', 'Thăm dò chức năng']

export type Booking = 'co_hen' | 'truc_tiep'
export type Payment = 'tu_chi_tra' | 'bh_tu_nhan'

/** Một dòng của event log: một hoạt động của một lượt khám. Thời điểm tính bằng phút. */
export interface LogRow {
  caseId: string
  activity: string
  start: number
  end: number
  /** Ngày bắt đầu, dạng YYYY-MM-DD */
  date: string
  /** Giờ bắt đầu và kết thúc, dạng HH:MM */
  startClock: string
  endClock: string
  minutes: number
  note: string
}

/** Một lượt khám (một `case_id`) cùng các thuộc tính dùng để lọc và tính KPI. */
export interface Visit {
  caseId: string
  /** Các dòng của lượt, đã sắp theo giờ bắt đầu */
  rows: LogRow[]
  /** Ngày của dòng bắt đầu sớm nhất */
  date: string
  start: number
  totalMinutes: number
  /** `null`: dòng tiếp đón không ghi nhãn (các lượt ngoài Vinmec) */
  booking: Booking | null
  payment: Payment | null
  hasCls: boolean
  hasGuarantee: boolean
  /** Chờ khám theo M2: hết tiếp đón đến bắt đầu khám lần 1; `null` nếu thiếu một trong hai dòng */
  examWaitMinutes: number | null
  /** Tổng thời gian chờ sau khi gộp các dòng chờ chồng giờ */
  waitUnionMinutes: number
  /** Dòng chờ dài nhất; nếu hòa thì lấy dòng xảy ra trước */
  longestWait: LogRow | null
  outsideVinmec: boolean
}

const COLUMNS = ['case_id', 'activity', 'start_time', 'end_time', 'resource', 'note']
const TIME_PATTERN = /^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2})$/

function toMinutes(text: string, line: number): number {
  const match = TIME_PATTERN.exec(text)
  if (!match) {
    throw new Error(`event_log.csv dòng ${line}: "${text}" không đúng định dạng YYYY-MM-DD HH:MM`)
  }
  const [year, month, day, hour, minute] = match.slice(1).map(Number)
  // Dùng UTC để phép trừ không phụ thuộc múi giờ của máy; giờ trong log là giờ đồng hồ tại chỗ.
  return Date.UTC(year, month - 1, day, hour, minute) / 60_000
}

export function parseEventLog(csvText: string): LogRow[] {
  const [header, ...lines] = parseCsv(csvText)
  if (!header) throw new Error('event_log.csv không có dòng nào')
  const index = Object.fromEntries(COLUMNS.map((name) => [name, header.indexOf(name)]))
  const missing = COLUMNS.filter((name) => index[name] < 0)
  if (missing.length > 0) throw new Error(`event_log.csv thiếu cột: ${missing.join(', ')}`)

  return lines.map((cells, i) => {
    const line = i + 2
    const startText = (cells[index.start_time] ?? '').trim()
    const endText = (cells[index.end_time] ?? '').trim()
    const start = toMinutes(startText, line)
    const end = toMinutes(endText, line)
    if (end < start) throw new Error(`event_log.csv dòng ${line}: end_time nhỏ hơn start_time`)
    return {
      caseId: (cells[index.case_id] ?? '').trim(),
      activity: (cells[index.activity] ?? '').trim(),
      start,
      end,
      date: startText.slice(0, 10),
      startClock: startText.slice(11),
      endClock: endText.slice(11),
      minutes: end - start,
      note: cells[index.note] ?? '',
    }
  })
}

/** Tổng độ dài sau khi gộp các khoảng chồng nhau (hai dòng chờ song song chỉ tính một lần). */
function unionMinutes(rows: LogRow[]): number {
  let total = 0
  let spanStart = 0
  let spanEnd = -Infinity
  for (const row of [...rows].sort((a, b) => a.start - b.start)) {
    if (row.start > spanEnd) {
      if (spanEnd > spanStart) total += spanEnd - spanStart
      spanStart = row.start
      spanEnd = row.end
    } else {
      spanEnd = Math.max(spanEnd, row.end)
    }
  }
  if (spanEnd > spanStart) total += spanEnd - spanStart
  return total
}

function toVisit(caseId: string, unsorted: LogRow[]): Visit {
  // Array.prototype.sort ổn định: hai dòng cùng giờ bắt đầu giữ thứ tự trong file.
  const rows = [...unsorted].sort((a, b) => a.start - b.start)
  const start = rows[0].start
  const end = Math.max(...rows.map((row) => row.end))
  const reception = rows.find((row) => row.activity === RECEPTION)
  const firstExam = rows.find((row) => row.activity === FIRST_EXAM)
  const waits = rows.filter((row) => row.activity.startsWith(WAIT_PREFIX))
  const label = reception?.note ?? ''

  let booking: Booking | null = null
  if (label.includes('có lịch hẹn')) booking = 'co_hen'
  else if (label.includes('đến trực tiếp')) booking = 'truc_tiep'

  let payment: Payment | null = null
  if (label.includes('tự chi trả')) payment = 'tu_chi_tra'
  else if (label.includes('bảo hiểm tư nhân')) payment = 'bh_tu_nhan'

  let longestWait: LogRow | null = null
  for (const row of waits) {
    if (!longestWait || row.minutes > longestWait.minutes) longestWait = row
  }

  return {
    caseId,
    rows,
    date: rows[0].date,
    start,
    totalMinutes: end - start,
    booking,
    payment,
    hasCls: rows.some((row) => CLS_ACTIVITIES.includes(row.activity)),
    hasGuarantee: rows.some((row) => row.activity === WAIT_GUARANTEE),
    examWaitMinutes: reception && firstExam ? firstExam.start - reception.end : null,
    waitUnionMinutes: unionMinutes(waits),
    longestWait,
    outsideVinmec: rows.some((row) => row.note.includes('ngoài Vinmec')),
  }
}

/** Gom các dòng theo `case_id`, giữ thứ tự xuất hiện của lượt trong file. */
export function buildVisits(rows: LogRow[]): Visit[] {
  const byCase = new Map<string, LogRow[]>()
  for (const row of rows) {
    const group = byCase.get(row.caseId)
    if (group) group.push(row)
    else byCase.set(row.caseId, [row])
  }
  return [...byCase].map(([caseId, group]) => toVisit(caseId, group))
}
