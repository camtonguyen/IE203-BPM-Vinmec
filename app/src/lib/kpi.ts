// Cách tính theo khung "Spec cho dev – cách tính dashboard" của T46 (link Figma ở design/dashboard/README.md)
// và Bảng 1 của docs/processes/M2-danh-gia-kpi.md.
import type { Booking, LogRow, Payment, Visit } from './eventLog.ts'
import { WAIT_GUARANTEE, WAIT_RESULT } from './eventLog.ts'

export interface Filters {
  /** Khoảng ngày YYYY-MM-DD, tính cả hai đầu; chuỗi rỗng = không giới hạn */
  from: string
  to: string
  booking: 'all' | Booking
  guarantee: 'all' | 'yes' | 'no'
  cls: 'all' | 'yes' | 'no'
}

export const NO_FILTERS: Filters = { from: '', to: '', booking: 'all', guarantee: 'all', cls: 'all' }

/** Trung bình kèm cỡ mẫu. `value` là `null` khi n = 0. */
export interface Mean {
  value: number | null
  n: number
}

export interface WaitStep extends Mean {
  activity: string
  label: string
}

export interface GroupPair {
  title: string
  groups: (Mean & { label: string })[]
}

export interface GuaranteeCase {
  caseId: string
  sentAt: string
  repliedAt: string
  minutes: number
}

export interface RecentVisit {
  caseId: string
  booking: Booking | null
  payment: Payment | null
  hasCls: boolean
  totalMinutes: number
  longestWait: { activity: string; minutes: number } | null
  overThreeHours: boolean
}

export interface DashboardData {
  visitCount: number
  totalTime: Mean
  examWait: Mean
  resultWait: Mean
  guaranteeWait: Mean & { max: number | null }
  /** Phần trăm thời gian ở bệnh viện là chờ; `null` khi không có lượt nào */
  waitRatio: number | null
  waitSteps: WaitStep[]
  groupPairs: GroupPair[]
  guaranteeTop: GuaranteeCase[]
  recentVisits: RecentVisit[]
}

/** Năm bước chờ trên biểu đồ, theo thứ tự quy trình. "Chờ thanh toán" chỉ có 1 dòng nên không vẽ. */
const WAIT_STEPS = [
  { activity: 'Chờ đo sinh hiệu', label: 'Chờ đo sinh hiệu' },
  { activity: 'Chờ khám', label: 'Chờ khám' },
  { activity: 'Chờ cận lâm sàng', label: 'Chờ cận lâm sàng' },
  { activity: WAIT_RESULT, label: 'Chờ kết quả' },
  { activity: WAIT_GUARANTEE, label: 'Chờ duyệt bảo lãnh' },
]

const THREE_HOURS = 180
const TOP_ROWS = 5

function sum(values: number[]): number {
  return values.reduce((total, value) => total + value, 0)
}

function mean(values: number[]): Mean {
  return { value: values.length > 0 ? sum(values) / values.length : null, n: values.length }
}

function compareCaseId(a: string, b: string): number {
  return a.localeCompare(b, 'en', { numeric: true })
}

export function applyFilters(visits: Visit[], filters: Filters): Visit[] {
  return visits.filter(
    (visit) =>
      (filters.from === '' || visit.date >= filters.from) &&
      (filters.to === '' || visit.date <= filters.to) &&
      (filters.booking === 'all' || visit.booking === filters.booking) &&
      (filters.guarantee === 'all' || visit.hasGuarantee === (filters.guarantee === 'yes')) &&
      (filters.cls === 'all' || visit.hasCls === (filters.cls === 'yes')),
  )
}

export function computeDashboard(visits: Visit[]): DashboardData {
  const rows = visits.flatMap((visit) => visit.rows)
  const minutesOf = (activity: string) =>
    rows.filter((row) => row.activity === activity).map((row) => row.minutes)
  const totalOf = (group: Visit[]) => mean(group.map((visit) => visit.totalMinutes))

  const guaranteeRows: LogRow[] = rows.filter((row) => row.activity === WAIT_GUARANTEE)
  const guaranteeMinutes = guaranteeRows.map((row) => row.minutes)
  const totalMinutes = sum(visits.map((visit) => visit.totalMinutes))

  return {
    visitCount: visits.length,
    totalTime: totalOf(visits),
    examWait: mean(visits.flatMap((visit) => visit.examWaitMinutes ?? [])),
    resultWait: mean(minutesOf(WAIT_RESULT)),
    guaranteeWait: {
      ...mean(guaranteeMinutes),
      max: guaranteeMinutes.length > 0 ? Math.max(...guaranteeMinutes) : null,
    },
    // Gộp trên toàn bộ tập lượt (Σ chờ ÷ Σ tổng thời gian), không lấy trung bình của tỉ lệ từng lượt.
    waitRatio:
      totalMinutes > 0 ? (sum(visits.map((visit) => visit.waitUnionMinutes)) / totalMinutes) * 100 : null,
    waitSteps: WAIT_STEPS.map((step) => ({ ...step, ...mean(minutesOf(step.activity)) })),
    groupPairs: [
      {
        title: 'Hình thức đặt lịch',
        groups: [
          { label: 'Có hẹn', ...totalOf(visits.filter((visit) => visit.booking === 'co_hen')) },
          { label: 'Đến trực tiếp', ...totalOf(visits.filter((visit) => visit.booking === 'truc_tiep')) },
        ],
      },
      {
        title: 'Có cận lâm sàng',
        groups: [
          { label: 'Có CLS', ...totalOf(visits.filter((visit) => visit.hasCls)) },
          { label: 'Không CLS', ...totalOf(visits.filter((visit) => !visit.hasCls)) },
        ],
      },
      {
        title: 'Thanh toán',
        groups: [
          { label: 'Tự chi trả', ...totalOf(visits.filter((visit) => visit.payment === 'tu_chi_tra')) },
          { label: 'BH tư nhân', ...totalOf(visits.filter((visit) => visit.payment === 'bh_tu_nhan')) },
        ],
      },
    ],
    // Chờ lâu nhất đứng trước; nếu hòa, mã lượt nhỏ hơn đứng trước.
    guaranteeTop: [...guaranteeRows]
      .sort((a, b) => b.minutes - a.minutes || compareCaseId(a.caseId, b.caseId))
      .slice(0, TOP_ROWS)
      .map((row) => ({
        caseId: row.caseId,
        sentAt: row.startClock,
        repliedAt: row.endClock,
        minutes: row.minutes,
      })),
    recentVisits: [...visits]
      .sort((a, b) => b.start - a.start || compareCaseId(b.caseId, a.caseId))
      .slice(0, TOP_ROWS)
      .map((visit) => ({
        caseId: visit.caseId,
        booking: visit.booking,
        payment: visit.payment,
        hasCls: visit.hasCls,
        totalMinutes: visit.totalMinutes,
        longestWait: visit.longestWait && {
          activity: visit.longestWait.activity,
          minutes: visit.longestWait.minutes,
        },
        overThreeHours: visit.totalMinutes > THREE_HOURS,
      })),
  }
}
