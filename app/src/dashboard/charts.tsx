import { formatMinutes, formatNumber } from '../lib/format.ts'
import type { DashboardData, Mean } from '../lib/kpi.ts'
import { SampleSize } from './parts.tsx'

function largest(items: Mean[]): number {
  return Math.max(0, ...items.map((item) => item.value ?? 0))
}

/** Thanh ngang: độ dài = giá trị ÷ giá trị lớn nhất của khối. Một chuỗi một màu (charts.md). */
function Bar(props: { label: string; value: number | null; max: number; light?: boolean }) {
  const width = props.value !== null && props.max > 0 ? `${(props.value / props.max) * 100}%` : '0'
  return (
    <div className="bar__track" role="img" aria-label={`${props.label}: ${formatMinutes(props.value, 1)}`}>
      <div className={props.light ? 'bar__fill bar__fill--light' : 'bar__fill'} style={{ width }} />
    </div>
  )
}

function Value(props: { value: number | null; digits: number; n: number }) {
  return (
    <span className="bar__value">
      <strong>{formatNumber(props.value, props.digits)}</strong>
      {props.value !== null && <span> phút</span>}
      <span> · </span>
      <span>
        <SampleSize n={props.n} />
      </span>
    </span>
  )
}

export function WaitSteps({ data, simulated }: { data: DashboardData; simulated: boolean }) {
  const max = largest(data.waitSteps)

  return (
    <section className="card">
      <header className="card__head">
        <div>
          <h2 className="card__title">Thời gian chờ trung bình theo bước</h2>
          <p className="card__desc">
            Phút, theo thứ tự quy trình. Trung bình từng hoạt động chờ trong event log{simulated && ' mô phỏng'} (
            {data.visitCount} lượt); n là số dòng của hoạt động đó.
          </p>
        </div>
      </header>

      <div className="bars">
        {data.waitSteps.map((step) => {
          const longest = max > 0 && step.value === max
          return (
            <div key={step.activity} className="bar">
              <p className="bar__label">
                {step.label}
                {longest && <span className="bar__flag">Chờ lâu nhất</span>}
              </p>
              <Bar label={step.label} value={step.value} max={max} />
              <Value value={step.value} digits={1} n={step.n} />
            </div>
          )
        })}
      </div>

      <p className="note" style={{ marginTop: '1.25rem' }}>
        Chờ khám theo cách tính M2 (hết Tiếp đón đến bắt đầu Khám lần 1) là {formatNumber(data.examWait.value, 1)}{' '}
        phút, gồm cả đo sinh hiệu; ở đây chỉ tính riêng hoạt động Chờ khám.
      </p>
    </section>
  )
}

export function GroupComparison({ data, outsideCases }: { data: DashboardData; outsideCases: string }) {
  const max = largest(data.groupPairs.flatMap((pair) => pair.groups))

  return (
    <section className="card">
      <header className="card__head">
        <h2 className="card__title">Tổng thời gian một lượt theo nhóm</h2>
      </header>

      <div className="groups">
        {data.groupPairs.map((pair) => (
          <div key={pair.title} className="group">
            <h3 className="group__title">{pair.title}</h3>
            <div className="bars">
              {pair.groups.map((group, position) => (
                <div key={group.label} className="bar">
                  <p className="bar__label">{group.label}</p>
                  {/* Hai chuỗi trong một cặp phân biệt bằng đậm nhạt, theo vị trí chứ không theo giá trị. */}
                  <Bar label={group.label} value={group.value} max={max} light={position === 1} />
                  <Value value={group.value} digits={0} n={group.n} />
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>

      <p className="note" style={{ marginTop: '1.25rem' }}>
        Phút trung bình. {outsideCases && `Nhóm đặt lịch và thanh toán không gồm ${outsideCases} (lượt ngoài Vinmec). `}
        Mẫu nhỏ, chỉ để tham khảo.
      </p>
    </section>
  )
}
