import { describe, expect, it } from 'vitest'
import { parseCsv } from './csv.ts'
import { buildVisits, parseEventLog } from './eventLog.ts'
import { formatDateRange, formatNumber, roundHalfEven } from './format.ts'

describe('roundHalfEven', () => {
  it('số nằm chính giữa thì về số chẵn', () => {
    expect(roundHalfEven(40.25, 1)).toBe(40.2)
    expect(roundHalfEven(60.25, 1)).toBe(60.2)
    expect(roundHalfEven(40.75, 1)).toBe(40.8)
    expect(roundHalfEven(2.5)).toBe(2)
    expect(roundHalfEven(3.5)).toBe(4)
  })

  it('các số khác làm tròn như thường', () => {
    expect(roundHalfEven(162.97)).toBe(163)
    expect(roundHalfEven(25.4375, 1)).toBe(25.4)
    expect(roundHalfEven(16.185, 1)).toBe(16.2)
  })
})

describe('định dạng hiển thị', () => {
  it('dấu phẩy thập phân, "—" khi không có số', () => {
    expect(formatNumber(40.25, 1)).toBe('40,2')
    expect(formatNumber(9, 1)).toBe('9,0')
    expect(formatNumber(null)).toBe('—')
  })

  it('khoảng ngày gọn', () => {
    expect(formatDateRange('2026-11-16', '2026-11-28')).toBe('16/11–28/11/2026')
    expect(formatDateRange('2026-11-28', '2026-11-28')).toBe('28/11/2026')
    expect(formatDateRange('2026-12-30', '2027-01-02')).toBe('30/12/2026–02/01/2027')
  })
})

describe('parseCsv', () => {
  it('ô có dấu phẩy và dấu nháy kép', () => {
    expect(parseCsv('a,b\r\n1,"x, ""y"""\n\n2,\n')).toEqual([
      ['a', 'b'],
      ['1', 'x, "y"'],
      ['2', ''],
    ])
  })
})

describe('parseEventLog', () => {
  const header = 'case_id,activity,start_time,end_time,resource,note\n'

  it('gộp các dòng chờ chồng giờ khi tính tổng thời gian chờ', () => {
    const [visit] = buildVisits(
      parseEventLog(
        header +
          'L01,Chờ cận lâm sàng,2026-12-01 09:00,2026-12-01 09:20,,\n' +
          'L01,Chờ cận lâm sàng,2026-12-01 09:00,2026-12-01 09:30,,\n' +
          'L01,Chờ kết quả,2026-12-01 09:40,2026-12-01 10:00,,\n',
      ),
    )
    expect(visit.waitUnionMinutes).toBe(50)
    expect(visit.totalMinutes).toBe(60)
    expect(visit.longestWait?.minutes).toBe(30)
  })

  it('báo lỗi kèm số dòng khi sai định dạng giờ hoặc thiếu cột', () => {
    expect(() => parseEventLog(header + 'L01,Chờ khám,01/12/2026 09:00,2026-12-01 09:20,,\n')).toThrow(
      /dòng 2/,
    )
    expect(() => parseEventLog('case_id,activity\nL01,Chờ khám\n')).toThrow(/thiếu cột/)
  })
})
