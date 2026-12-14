import { useMemo, useState } from 'react'
import type { ReactNode } from 'react'
import { eventLog } from '../data.ts'
import { formatDate, formatDateRange } from '../lib/format.ts'
import { applyFilters, computeDashboard, NO_FILTERS } from '../lib/kpi.ts'
import type { Filters } from '../lib/kpi.ts'
import { Select } from '../ui/Select.tsx'
import { GroupComparison, WaitSteps } from './charts.tsx'
import { KpiCards } from './KpiCards.tsx'
import { GuaranteeDetail, NoShow, RecentVisits } from './tables.tsx'

const YES_NO = [
  { value: 'all', label: 'Tất cả' },
  { value: 'yes', label: 'Có' },
  { value: 'no', label: 'Không' },
]

const BOOKING = [
  { value: 'all', label: 'Tất cả' },
  { value: 'co_hen', label: 'Có hẹn' },
  { value: 'truc_tiep', label: 'Đến trực tiếp' },
]

/** "L31–L33" hoặc "L31, L33" tùy các mã có liền nhau không. */
function describeCases(caseIds: string[]): string {
  const numbers = caseIds.map((caseId) => Number(caseId.replace(/\D/g, '')))
  const consecutive = numbers.every((value, i) => i === 0 || value === numbers[i - 1] + 1)
  return caseIds.length > 2 && consecutive ? `${caseIds[0]}–${caseIds.at(-1)}` : caseIds.join(', ')
}

export function Dashboard({ topbar }: { topbar: (title: string, right: ReactNode) => ReactNode }) {
  const { visits, error } = eventLog
  const [filters, setFilters] = useState<Filters>(NO_FILTERS)
  const dates = useMemo(() => [...new Set(visits.map((visit) => visit.date))].sort(), [visits])
  const shown = useMemo(() => applyFilters(visits, filters), [visits, filters])
  const data = useMemo(() => computeDashboard(shown), [shown])

  const firstDate = dates[0] ?? ''
  const lastDate = dates.at(-1) ?? ''
  // Bản mô phỏng ghi "mô phỏng" ở đầu cột note của mọi dòng (data/HUONG-DAN-GHI-THOI-GIAN.md).
  const simulated = visits.some((visit) => visit.rows.some((row) => row.note.startsWith('mô phỏng')))
  const outside = describeCases(visits.filter((visit) => visit.outsideVinmec).map((visit) => visit.caseId))
  const filtering = (Object.keys(NO_FILTERS) as (keyof Filters)[]).some((key) => filters[key] !== NO_FILTERS[key])

  const from = filters.from || firstDate
  const to = filters.to || lastDate
  const setRange = (nextFrom: string, nextTo: string) =>
    setFilters({
      ...filters,
      from: nextFrom === firstDate ? '' : nextFrom,
      to: nextTo === lastDate ? '' : nextTo,
    })
  const dateOptions = dates.map((date) => ({ value: date, label: formatDate(date) }))

  return (
    <>
      {topbar(
        'Dashboard KPI khám ngoại trú',
        <>
          {simulated && <span className="badge badge--warning">Dữ liệu mô phỏng</span>}
          <span className="note tabular">
            {visits.length} lượt khám{visits.length > 0 && ` · ${formatDateRange(firstDate, lastDate)}`} · event log T27
          </span>
        </>,
      )}

      <div className="content">
        {error && (
          <p className="banner" role="alert">
            Không đọc được data/event_log.csv: {error}. Kiểm tra bằng{' '}
            <code>python scripts/check_event_log.py data/event_log.csv</code>.
          </p>
        )}

        <div className="toolbar" role="group" aria-label="Bộ lọc">
          <Select
            label="Từ ngày"
            value={from}
            options={dateOptions}
            onChange={(value) => setRange(value, value > to ? value : to)}
          />
          <Select
            label="Đến ngày"
            value={to}
            options={dateOptions}
            onChange={(value) => setRange(value < from ? value : from, value)}
          />
          <Select
            label="Đặt lịch"
            value={filters.booking}
            options={BOOKING}
            onChange={(booking) => setFilters({ ...filters, booking: booking as Filters['booking'] })}
          />
          <Select
            label="Bảo lãnh"
            value={filters.guarantee}
            options={YES_NO}
            onChange={(guarantee) => setFilters({ ...filters, guarantee: guarantee as Filters['guarantee'] })}
          />
          <Select
            label="Cận lâm sàng"
            value={filters.cls}
            options={YES_NO}
            onChange={(cls) => setFilters({ ...filters, cls: cls as Filters['cls'] })}
          />
          {filtering && (
            <span className="toolbar__count" role="status">
              <span className="tabular">
                Đang xem {shown.length}/{visits.length} lượt
              </span>
              <button type="button" className="link-btn" onClick={() => setFilters(NO_FILTERS)}>
                Bỏ lọc
              </button>
            </span>
          )}
        </div>

        <KpiCards data={data} />

        <div className="grid-main">
          <WaitSteps data={data} simulated={simulated} />
          <GroupComparison data={data} outsideCases={outside} />
        </div>

        <div className="grid-main grid-main--stretch">
          <GuaranteeDetail data={data} />
          <NoShow />
        </div>

        <RecentVisits data={data} simulated={simulated} />

        <ul className="notes">
          <li className="note">
            Nguồn: data/event_log.csv (T27, {visits.length} lượt).
            {simulated && ' Đây là số mô phỏng, không phải số đo thật'}
            {simulated && outside && `; ${outside} dựng từ chứng từ ngoài Vinmec`}
            {simulated && '.'}
          </li>
          <li className="note">
            Tỉ lệ thời gian chờ = tổng thời gian các hoạt động Chờ (đã gộp chồng giờ) ÷ tổng thời gian lượt khám. Chờ
            khám TB theo M2 = hết Tiếp đón đến bắt đầu Khám lần 1.
          </li>
          <li className="note">
            "To-be: —" là ô chờ số của phương án cải tiến. Mã lượt ẩn danh, không hiển thị tên hay chẩn đoán người bệnh.
          </li>
        </ul>
      </div>
    </>
  )
}
