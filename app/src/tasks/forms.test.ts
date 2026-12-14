// Form phải khớp sơ đồ. Test đọc thẳng bpmn/to-be/C1-kham-ngoai-tru.bpmn nên sẽ báo lỗi khi sơ đồ đổi
// tên task, đổi biến hoặc đổi giá trị ở cổng mà form chưa sửa theo.
import { describe, expect, it } from 'vitest'
import bpmnXml from '../../../bpmn/to-be/C1-kham-ngoai-tru.bpmn?raw'
import { DEFAULT_VARIABLES, initialAnswers, ROLES, START_FORM, TASK_FORMS, toVariables } from './forms.ts'

const userTaskIds = [...bpmnXml.matchAll(/<bpmn:userTask id="([^"]+)"/g)].map((match) => match[1])
const candidateGroups = [...bpmnXml.matchAll(/candidateGroups="([^"]+)"/g)].map((match) => match[1])
// Điều kiện trên sơ đồ đều có dạng `=tenBien = giaTri`.
const conditions = [...bpmnXml.matchAll(/<bpmn:conditionExpression[^>]*>=(\w+) = ([^<]+)</g)].map((match) => ({
  variable: match[1],
  value: JSON.parse(match[2]) as boolean | string,
}))
const gatewayVariables = [...new Set(conditions.map((condition) => condition.variable))]
const allChoices = [...START_FORM, ...Object.values(TASK_FORMS).flat()]

function choicesSetting(variable: string) {
  return allChoices.filter((choice) => choice.variable === variable || choice.alsoSets === variable)
}

describe('form khớp sơ đồ C1 to-be', () => {
  it('đọc được user task và điều kiện từ file BPMN', () => {
    expect(userTaskIds.length).toBeGreaterThan(20)
    expect(conditions.length).toBeGreaterThan(15)
    expect(bpmnXml.match(/<bpmn:conditionExpression/g)).toHaveLength(conditions.length)
  })

  it('mỗi form gắn với một user task có trên sơ đồ', () => {
    expect(userTaskIds).toEqual(expect.arrayContaining(Object.keys(TASK_FORMS)))
  })

  it('danh sách vai trò trùng candidateGroups của sơ đồ', () => {
    expect(ROLES.map((role) => role.id).sort()).toEqual([...new Set(candidateGroups)].sort())
  })

  it('mỗi biến của cổng có giá trị mặc định và được đúng một câu hỏi ghi', () => {
    expect(Object.keys(DEFAULT_VARIABLES).sort()).toEqual([...gatewayVariables].sort())
    for (const variable of gatewayVariables) {
      expect(choicesSetting(variable), variable).toHaveLength(1)
    }
  })

  it('giá trị nào sơ đồ kiểm tra thì form chọn được', () => {
    for (const { variable, value } of conditions) {
      const values = choicesSetting(variable)[0].options.map((option) => option.value)
      expect(values, variable).toContain(value)
    }
  })

  it('giá trị mặc định không khớp điều kiện nào, tức là đi theo nhánh mặc định của mọi cổng', () => {
    for (const { variable, value } of conditions) {
      expect(DEFAULT_VARIABLES[variable], variable).not.toBe(value)
    }
  })
})

describe('biến gửi lên Camunda', () => {
  it('câu hỏi bị ẩn thì ghi giá trị mặc định', () => {
    const form = TASK_FORMS.T_KetLuan
    const answers = { ...initialAnswers(form), ketLuan: 'nhap_vien', canKeDon: true, taiKham: true }
    expect(toVariables(form, answers)).toEqual({ ketLuan: 'nhap_vien', canKeDon: false, taiKham: false })
  })

  it('có bảo lãnh trực tiếp thì ghi luôn biến dùng bảo lãnh', () => {
    const form = TASK_FORMS.T_KTBaoLanh
    expect(toVariables(form, { coBaoLanh: true })).toEqual({ coBaoLanh: true, dungBaoLanh: true })
  })

  it('lúc tạo lượt: đã khai hồ sơ trên app thì không hỏi khách mới hay cũ', () => {
    expect(toVariables(START_FORM, { daKhaiHoSo: true, khachMoi: true })).toEqual({
      daKhaiHoSo: true,
      khachMoi: false,
    })
  })
})
