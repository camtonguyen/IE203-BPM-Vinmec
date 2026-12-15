import { CalendarX2, SearchX } from 'lucide-react'
import { EMPTY } from '../lib/format.ts'
import type { DashboardData } from '../lib/kpi.ts'
import { BigNumber, SmallSample } from './parts.tsx'

const BOOKING_LABEL = { co_hen: 'Có hẹn', truc_tiep: 'Đến trực tiếp' }
const PAYMENT_LABEL = { tu_chi_tra: 'Tự chi trả', bh_tu_nhan: 'Bảo hiểm tư nhân' }

function EmptyRows({ text }: { text: string }) {
  return (
    <div className="empty">
      <span className="empty__icon" aria-hidden>
        <SearchX />
      </span>
      <p className="empty__text">{text}</p>
    </div>
  )
}

export function GuaranteeDetail({ data }: { data: DashboardData }) {
  const { guaranteeWait, guaranteeTop } = data

  return (
    <section className="card card--flush">
      <header className="card__head">
        <div>
          <h2 className="card__title">Chi tiết duyệt bảo lãnh</h2>
          {guaranteeWait.n > guaranteeTop.length && (
            <p className="card__desc">
              {guaranteeTop.length} hồ sơ chờ lâu nhất trong {guaranteeWait.n} hồ sơ
            </p>
          )}
        </div>
      </header>

      <dl className="stats">
        <div>
          <dt>Số hồ sơ</dt>
          <dd>
            {guaranteeWait.n}
            <SmallSample n={guaranteeWait.n} />
          </dd>
        </div>
        <div>
          <dt>Trung bình</dt>
          <dd>
            <BigNumber value={guaranteeWait.value} digits={1} unit="phút" />
          </dd>
        </div>
        <div>
          <dt>Tối đa</dt>
          <dd>
            <BigNumber value={guaranteeWait.max} unit="phút" />
          </dd>
        </div>
      </dl>

      {guaranteeTop.length === 0 ? (
        <EmptyRows text="Không có hồ sơ bảo lãnh trong các lượt đang xem." />
      ) : (
        <>
          <ul className="mlist only-narrow">
            {guaranteeTop.map((row) => (
              <li key={row.caseId}>
                <div className="mlist__main">
                  <p className="mlist__title">{row.caseId}</p>
                  <p className="mlist__sub">
                    Gửi {row.sentAt} · có phản hồi {row.repliedAt}
                  </p>
                </div>
                <p className="mlist__aside">{row.minutes} phút</p>
              </li>
            ))}
          </ul>
          <div className="table-scroll only-wide">
            <table className="table">
              <thead>
                <tr>
                  <th scope="col">Mã lượt</th>
                  <th scope="col">Giờ gửi yêu cầu</th>
                  <th scope="col">Giờ có phản hồi</th>
                  <th scope="col" className="num">
                    Thời gian chờ
                  </th>
                </tr>
              </thead>
              <tbody>
                {guaranteeTop.map((row) => (
                  <tr key={row.caseId}>
                    <th scope="row">{row.caseId}</th>
                    <td>{row.sentAt}</td>
                    <td>{row.repliedAt}</td>
                    <td className="num">{row.minutes} phút</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}
    </section>
  )
}

/** No-show không tính được từ event log (log chỉ ghi người đã đến khám), nên ô này không bao giờ hiện số. */
export function NoShow() {
  return (
    <section className="card">
      <header className="card__head">
        <h2 className="card__title">Tỉ lệ no-show</h2>
      </header>
      <div className="empty">
        <span className="empty__icon" aria-hidden>
          <CalendarX2 />
        </span>
        <p className="empty__title">Chưa có dữ liệu</p>
        <p className="empty__text">
          Công thức: lượt hẹn không đến ÷ lượt hẹn. Nguồn là hệ thống đặt lịch C4 (QN05); event log chỉ ghi người đã
          đến khám nên không tính được, và không dùng số giả lập.
        </p>
      </div>
    </section>
  )
}

export function RecentVisits({ data, simulated }: { data: DashboardData; simulated: boolean }) {
  const visits = data.recentVisits

  return (
    <section className="card card--flush">
      <header className="card__head">
        <div>
          <h2 className="card__title">Lượt khám gần đây</h2>
          <p className="card__desc">
            {visits.length} lượt bắt đầu gần đây nhất trong event log{simulated && ' mô phỏng'}, mã lượt ẩn danh
            <SmallSample n={visits.length} />
          </p>
        </div>
      </header>

      {visits.length === 0 ? (
        <EmptyRows text="Không có lượt khám nào khớp bộ lọc." />
      ) : (
        <>
          <ul className="mlist only-narrow">
            {visits.map((visit) => (
              <li key={visit.caseId}>
                <div className="mlist__main">
                  <p className="mlist__title">{visit.caseId}</p>
                  <p className="mlist__sub">
                    {[
                      visit.booking ? BOOKING_LABEL[visit.booking] : null,
                      visit.payment ? PAYMENT_LABEL[visit.payment] : null,
                      visit.hasCls ? 'Có CLS' : 'Không CLS',
                    ]
                      .filter(Boolean)
                      .join(' · ')}
                  </p>
                  {visit.longestWait && (
                    <p className="mlist__sub">
                      Chờ lâu nhất: {visit.longestWait.activity} · {visit.longestWait.minutes} phút
                    </p>
                  )}
                </div>
                <div className="mlist__aside">
                  <span>{visit.totalMinutes} phút</span>
                  {visit.overThreeHours && <span className="badge badge--warning">Quá 3 giờ</span>}
                </div>
              </li>
            ))}
          </ul>
          <div className="table-scroll only-wide">
            <table className="table">
              <thead>
                <tr>
                  <th scope="col">Mã lượt</th>
                  <th scope="col" className="col-opt">Hình thức đặt lịch</th>
                  <th scope="col" className="col-opt">Thanh toán</th>
                  <th scope="col" className="col-opt">Cận lâm sàng</th>
                  <th scope="col" className="num">
                    Tổng thời gian
                  </th>
                  <th scope="col">Bước chờ lâu nhất</th>
                  <th scope="col">Cảnh báo</th>
                </tr>
              </thead>
              <tbody>
                {visits.map((visit) => (
                  <tr key={visit.caseId}>
                    <th scope="row">{visit.caseId}</th>
                    <td className="col-opt">{visit.booking ? BOOKING_LABEL[visit.booking] : EMPTY}</td>
                    <td className="col-opt">{visit.payment ? PAYMENT_LABEL[visit.payment] : EMPTY}</td>
                    <td className="col-opt">{visit.hasCls ? 'Có' : 'Không'}</td>
                    <td className="num">{visit.totalMinutes} phút</td>
                    <td>
                      {visit.longestWait ? `${visit.longestWait.activity} · ${visit.longestWait.minutes} phút` : EMPTY}
                    </td>
                    <td>
                      {visit.overThreeHours ? (
                        <span className="badge badge--warning">Quá 3 giờ</span>
                      ) : (
                        <span className="muted">{EMPTY}</span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}
    </section>
  )
}
