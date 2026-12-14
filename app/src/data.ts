// Nguồn số liệu duy nhất của dashboard. Vite đọc thẳng file ở thư mục data/ của repo lúc chạy và lúc build,
// nên app không giữ bản sao nào của event log.
import eventLogCsv from '../../data/event_log.csv?raw'
import { buildVisits, parseEventLog } from './lib/eventLog.ts'
import type { Visit } from './lib/eventLog.ts'

function loadEventLog(): { visits: Visit[]; error: string | null } {
  try {
    return { visits: buildVisits(parseEventLog(eventLogCsv)), error: null }
  } catch (cause) {
    return { visits: [], error: cause instanceof Error ? cause.message : String(cause) }
  }
}

export const eventLog = loadEventLog()
