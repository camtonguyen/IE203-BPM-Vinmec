// Nguồn số liệu duy nhất của dashboard. Vite đọc thẳng file ở thư mục data/ của repo lúc chạy và lúc build,
// nên app không giữ bản sao nào của event log.
import eventLogCsv from '../../data/event_log.csv?raw'
import { buildVisits, parseEventLog } from './lib/eventLog.ts'
import type { Visit } from './lib/eventLog.ts'

// Ba lượt L31–L33 dựng từ chứng từ ngoài Vinmec bị loại như T44 (analysis/T44-dinh-luong.md), để số trên
// dashboard khớp với báo cáo (30 lượt).
function loadEventLog(): { visits: Visit[]; excluded: string[]; error: string | null } {
  try {
    const all = buildVisits(parseEventLog(eventLogCsv))
    return {
      visits: all.filter((visit) => !visit.outsideVinmec),
      excluded: all.filter((visit) => visit.outsideVinmec).map((visit) => visit.caseId),
      error: null,
    }
  } catch (cause) {
    return { visits: [], excluded: [], error: cause instanceof Error ? cause.message : String(cause) }
  }
}

export const eventLog = loadEventLog()
