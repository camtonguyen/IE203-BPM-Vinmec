// Cách tính theo khung "Spec cho dev – cách tính dashboard" của T46 (Figma) và design/dashboard/README.md, Bảng 2.
// Dashboard tính trên 30 lượt L01–L30 (loại L31–L33 như T44), nên các số trùng với analysis/T44-dinh-luong.md.
// Các số này chỉ đúng với data/event_log.csv bản mô phỏng: khi file được thay bằng số đo thật thì phải cập nhật lại test.
import { describe, expect, it } from 'vitest'
import { eventLog } from '../data.ts'
import { formatNumber } from './format.ts'
import { applyFilters, computeDashboard, NO_FILTERS } from './kpi.ts'
import type { Filters } from './kpi.ts'

const { visits } = eventLog
const all = computeDashboard(visits)

describe('thẻ KPI trên toàn bộ event log mô phỏng', () => {
  it('đọc 30 lượt L01–L30, loại ba lượt ngoài Vinmec L31–L33', () => {
    expect(eventLog.error).toBeNull()
    expect(visits).toHaveLength(30)
    expect(eventLog.excluded).toEqual(['L31', 'L32', 'L33'])
    expect(all.visitCount).toBe(30)
  })

  it('tổng thời gian một lượt: 164 phút (164,0 như T44), n = 30', () => {
    expect(formatNumber(all.totalTime.value)).toBe('164')
    expect(formatNumber(all.totalTime.value, 1)).toBe('164,0')
    expect(all.totalTime.n).toBe(30)
  })

  it('chờ khám theo M2: 41,1 phút, n = 30', () => {
    expect(formatNumber(all.examWait.value, 1)).toBe('41,1')
    expect(all.examWait.n).toBe(30)
  })

  it('chờ kết quả cận lâm sàng: 58,7 phút, n = 18', () => {
    expect(formatNumber(all.resultWait.value, 1)).toBe('58,7')
    expect(all.resultWait.n).toBe(18)
  })

  it('chờ duyệt bảo lãnh: 26,3 phút, tối đa 37, n = 9', () => {
    expect(formatNumber(all.guaranteeWait.value, 1)).toBe('26,3')
    expect(all.guaranteeWait.max).toBe(37)
    expect(all.guaranteeWait.n).toBe(9)
  })

  it('tỉ lệ thời gian chờ: 53,7%, hiển thị 54%', () => {
    expect(formatNumber(all.waitRatio, 1)).toBe('53,7')
    expect(formatNumber(all.waitRatio)).toBe('54')
  })
})

describe('biểu đồ và bảng', () => {
  it('chờ trung bình theo bước, đúng thứ tự quy trình', () => {
    expect(all.waitSteps.map((step) => [step.label, formatNumber(step.value, 1), step.n])).toEqual([
      ['Chờ đo sinh hiệu', '9,3', 30],
      ['Chờ khám', '25,3', 30],
      ['Chờ cận lâm sàng', '15,2', 24],
      ['Chờ kết quả', '58,7', 18],
      ['Chờ duyệt bảo lãnh', '26,3', 9],
    ])
  })

  it('so sánh tổng thời gian theo nhóm', () => {
    const groups = all.groupPairs.flatMap((pair) => pair.groups)
    expect(groups.map((group) => [group.label, formatNumber(group.value), group.n])).toEqual([
      ['Có hẹn', '153', 15],
      ['Đến trực tiếp', '175', 15],
      ['Có CLS', '204', 18],
      ['Không CLS', '104', 12],
      ['Tự chi trả', '158', 21],
      ['BH tư nhân', '179', 9],
    ])
  })

  it('5 hồ sơ bảo lãnh chờ lâu nhất; hòa thì mã lượt nhỏ hơn đứng trước', () => {
    expect(all.guaranteeTop).toEqual([
      { caseId: 'L26', sentAt: '10:48', repliedAt: '11:25', minutes: 37 },
      { caseId: 'L04', sentAt: '10:50', repliedAt: '11:21', minutes: 31 },
      { caseId: 'L06', sentAt: '09:30', repliedAt: '10:00', minutes: 30 },
      { caseId: 'L20', sentAt: '14:53', repliedAt: '15:23', minutes: 30 },
      { caseId: 'L05', sentAt: '09:40', repliedAt: '10:08', minutes: 28 },
    ])
  })

  it('5 lượt khám gần đây; bước chờ lâu nhất hòa thì lấy dòng xảy ra trước', () => {
    expect(
      all.recentVisits.map((visit) => [
        visit.caseId,
        visit.totalMinutes,
        visit.longestWait?.activity,
        visit.longestWait?.minutes,
        visit.overThreeHours,
      ]),
    ).toEqual([
      ['L30', 106, 'Chờ khám', 38, false],
      ['L29', 191, 'Chờ khám', 31, true],
      ['L28', 209, 'Chờ kết quả', 63, true],
      ['L27', 251, 'Chờ kết quả', 67, true],
      ['L26', 243, 'Chờ kết quả', 37, true],
    ])
  })
})

describe('bộ lọc', () => {
  const count = (filters: Partial<Filters>) => applyFilters(visits, { ...NO_FILTERS, ...filters }).length

  it('đặt lịch: 15 lượt có hẹn, 15 lượt đến trực tiếp', () => {
    expect(count({ booking: 'co_hen' })).toBe(15)
    expect(count({ booking: 'truc_tiep' })).toBe(15)
  })

  it('bảo lãnh và cận lâm sàng', () => {
    expect(count({ guarantee: 'yes' })).toBe(9)
    expect(count({ guarantee: 'no' })).toBe(21)
    expect(count({ cls: 'yes' })).toBe(18)
    expect(count({ cls: 'no' })).toBe(12)
  })

  it('thời gian: lọc theo ngày bắt đầu của lượt, tính cả hai đầu', () => {
    expect(count({ from: '2026-11-23' })).toBe(30)
    expect(count({ to: '2026-11-23' })).toBe(5)
    expect(count({ from: '2026-11-28', to: '2026-11-28' })).toBe(5)
  })

  it('không còn lượt nào thì mọi ô là "—"', () => {
    const empty = computeDashboard(applyFilters(visits, { ...NO_FILTERS, from: '2027-01-01' }))
    expect(empty.visitCount).toBe(0)
    expect(formatNumber(empty.totalTime.value)).toBe('—')
    expect(formatNumber(empty.waitRatio)).toBe('—')
    expect(empty.guaranteeWait.max).toBeNull()
    expect(empty.guaranteeTop).toEqual([])
  })
})
