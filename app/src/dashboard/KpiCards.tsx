import { EMPTY, formatNumber } from '../lib/format.ts'
import type { DashboardData, Mean } from '../lib/kpi.ts'
import { BigNumber, SampleSize } from './parts.tsx'

/** Hàng ô số liệu: một khối kẻ chia, số cùng màu chữ chính, khác nhau ở con số chứ không ở màu (charts.md). */
export function KpiCards({ data }: { data: DashboardData }) {
  const cards: (Mean & { title: string; digits: number; extra?: string })[] = [
    { title: 'Tổng thời gian một lượt', digits: 0, ...data.totalTime },
    { title: 'Chờ khám TB (theo M2)', digits: 1, ...data.examWait },
    { title: 'Chờ kết quả cận lâm sàng', digits: 1, ...data.resultWait },
    {
      title: 'Chờ duyệt bảo lãnh',
      digits: 1,
      ...data.guaranteeWait,
      extra: `Tối đa ${formatNumber(data.guaranteeWait.max)} · `,
    },
  ]

  return (
    <section className="kpis" aria-label="Chỉ số chính">
      {cards.map((card) => (
        <article key={card.title} className="kpi">
          <h2 className="kpi__label">{card.title}</h2>
          <p className="kpi__value">
            <BigNumber value={card.value} digits={card.digits} unit="phút" />
          </p>
          <p className="kpi__meta">
            {card.extra}
            <SampleSize n={card.n} />
            {/* Ô to-be để "—" cho tới khi có số của phương án cải tiến. */}
            <span> · to-be {EMPTY}</span>
          </p>
        </article>
      ))}

      <article className="kpi">
        <h2 className="kpi__label">Tỉ lệ thời gian chờ</h2>
        <p className="kpi__value">
          <BigNumber value={data.waitRatio} unit="%" />
        </p>
        <p className="kpi__meta">Phần thời gian lượt khám là chờ</p>
      </article>
    </section>
  )
}
