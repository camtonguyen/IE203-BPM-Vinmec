// Giá trị mong đợi lấy từ khung "Spec cho dev – cách tính dashboard" của T46 (Figma) và
// design/dashboard/README.md, Bảng 2. Các số này chỉ đúng với data/event_log.csv bản mô phỏng 33 lượt:
// khi file được thay bằng số đo thật thì phải cập nhật lại test.
import { describe, expect, it } from 'vitest'
import { eventLog } from '../data.ts'
import { formatNumber } from './format.ts'
import { applyFilters, computeDashboard, NO_FILTERS } from './kpi.ts'
import type { Filters } from './kpi.ts'

const { visits } = eventLog
const all = computeDashboard(visits)

describe('thẻ KPI trên toàn bộ event log mô phỏng', () => {
  it('đọc đủ 33 lượt', () => {
    expect(eventLog.error).toBeNull()
    expect(visits).toHaveLength(33)
    expect(all.visitCount).toBe(33)
  })

  it('tổng thời gian một lượt: 163 phút, n = 33', () => {
    expect(formatNumber(all.totalTime.value)).toBe('163')
    expect(all.totalTime.n).toBe(33)
  })

  it('chờ khám theo M2: 40,2 phút, n = 32 (L33 không có Khám lần 1)', () => {
    expect(formatNumber(all.examWait.value, 1)).toBe('40,2')
    expect(all.examWait.n).toBe(32)
  })

  it('chờ kết quả cận lâm sàng: 60,2 phút, n = 20', () => {
    expect(formatNumber(all.resultWait.value, 1)).toBe('60,2')
    expect(all.resultWait.n).toBe(20)
  })

  it('chờ duyệt bảo lãnh: 26,3 phút, tối đa 37, n = 9', () => {
    expect(formatNumber(all.guaranteeWait.value, 1)).toBe('26,3')
    expect(all.guaranteeWait.max).toBe(37)
    expect(all.guaranteeWait.n).toBe(9)
  })

  it('tỉ lệ thời gian chờ: 55,2%, hiển thị 55%', () => {
    expect(formatNumber(all.waitRatio, 1)).toBe('55,2')
    expect(formatNumber(all.waitRatio)).toBe('55')
  })
})

describe('biểu đồ và bảng', () => {
  it('chờ trung bình theo bước, đúng thứ tự quy trình', () => {
    expect(all.waitSteps.map((step) => [step.label, formatNumber(step.value, 1), step.n])).toEqual([
      ['Chờ đo sinh hiệu', '9,3', 30],
      ['Chờ khám', '25,4', 32],
      ['Chờ cận lâm sàng', '16,2', 27],
      ['Chờ kết quả', '60,2', 20],
      ['Chờ duyệt bảo lãnh', '26,3', 9],
    ])
  })

  it('so sánh tổng thời gian theo nhóm; đặt lịch và thanh toán không gồm L31–L33', () => {
    const groups = all.groupPairs.flatMap((pair) => pair.groups)
    expect(groups.map((group) => [group.label, formatNumber(group.value), group.n])).toEqual([
      ['Có hẹn', '153', 15],
      ['Đến trực tiếp', '175', 15],
      ['Có CLS', '203', 20],
      ['Không CLS', '102', 13],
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

  it('đặt lịch: lượt không có nhãn (L31–L33) bị loại khi chọn một nhóm', () => {
    expect(count({ booking: 'co_hen' })).toBe(15)
    expect(count({ booking: 'truc_tiep' })).toBe(15)
  })

  it('bảo lãnh và cận lâm sàng', () => {
    expect(count({ guarantee: 'yes' })).toBe(9)
    expect(count({ guarantee: 'no' })).toBe(24)
    expect(count({ cls: 'yes' })).toBe(20)
    expect(count({ cls: 'no' })).toBe(13)
  })

  it('thời gian: lọc theo ngày bắt đầu của lượt, tính cả hai đầu', () => {
    expect(count({ from: '2026-11-23' })).toBe(30)
    expect(count({ to: '2026-11-18' })).toBe(3)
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
