/**
 * Đọc CSV theo RFC 4180: ô chứa dấu phẩy, dấu nháy kép hoặc xuống dòng được bọc trong "...",
 * dấu nháy kép bên trong ô viết thành "". Trả về mảng dòng, mỗi dòng là mảng ô; bỏ dòng trống.
 */
export function parseCsv(text: string): string[][] {
  const input = text.startsWith('﻿') ? text.slice(1) : text
  const rows: string[][] = []
  let row: string[] = []
  let cell = ''
  let quoted = false

  for (let i = 0; i < input.length; i++) {
    const ch = input[i]
    if (quoted) {
      if (ch !== '"') {
        cell += ch
      } else if (input[i + 1] === '"') {
        cell += '"'
        i++
      } else {
        quoted = false
      }
    } else if (ch === '"') {
      quoted = true
    } else if (ch === ',') {
      row.push(cell)
      cell = ''
    } else if (ch === '\n' || ch === '\r') {
      if (ch === '\r' && input[i + 1] === '\n') i++
      row.push(cell)
      rows.push(row)
      row = []
      cell = ''
    } else {
      cell += ch
    }
  }
  if (cell !== '' || row.length > 0) {
    row.push(cell)
    rows.push(row)
  }
  return rows.filter((cells) => cells.length > 1 || cells[0] !== '')
}
