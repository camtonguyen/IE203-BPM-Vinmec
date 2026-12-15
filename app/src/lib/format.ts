/** Ký hiệu cho ô không có số (n = 0, hoặc chưa có số to-be). */
export const EMPTY = '—'

/**
 * Làm tròn nửa về số chẵn (40,25 → 40,2; 40,35 → 40,4), giống `round()` của Python và pandas (T44 dùng).
 * Trên event log hiện tại, trung bình đúng của thẻ "Chờ khám TB" và "Chờ kết quả cận lâm sàng" là 40,25 và
 * 60,25 phút, còn giá trị mong đợi trong spec T46 là 40,2 và 60,2. `toFixed()` của JavaScript làm tròn nửa lên
 * nên sẽ ra 40,3 và 60,3.
 */
export function roundHalfEven(value: number, digits = 0): number {
  const factor = 10 ** digits
  const scaled = value * factor
  const floor = Math.floor(scaled)
  const fraction = scaled - floor
  let rounded: number
  if (Math.abs(fraction - 0.5) < 1e-9) {
    rounded = floor % 2 === 0 ? floor : floor + 1
  } else {
    rounded = Math.round(scaled)
  }
  return rounded / factor
}

/** Số kiểu Việt: dấu phẩy thập phân (40,2). `null` → "—". */
export function formatNumber(value: number | null, digits = 0): string {
  if (value === null || Number.isNaN(value)) return EMPTY
  return roundHalfEven(value, digits).toFixed(digits).replace('.', ',')
}

/** Số phút kèm đơn vị: "40,2 phút"; không có số thì chỉ còn "—". */
export function formatMinutes(value: number | null, digits = 0): string {
  return value === null ? EMPTY : `${formatNumber(value, digits)} phút`
}

/** "2026-11-16" → "16/11/2026" */
export function formatDate(isoDate: string): string {
  const [year, month, day] = isoDate.split('-')
  return `${day}/${month}/${year}`
}

/** Khoảng ngày gọn như trên wireframe: "16/11–28/11/2026". */
export function formatDateRange(from: string, to: string): string {
  if (from === to) return formatDate(from)
  const [fromYear, fromMonth, fromDay] = from.split('-')
  const start = fromYear === to.slice(0, 4) ? `${fromDay}/${fromMonth}` : formatDate(from)
  return `${start}–${formatDate(to)}`
}
