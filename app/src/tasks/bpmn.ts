// Đọc tên nhánh ra của các cổng từ chính file BPMN, để nhật ký lượt khám ghi được lượt đi nhánh nào.
import bpmnXml from '../../../bpmn/to-be/C1-kham-ngoai-tru.bpmn?raw'
import type { ElementInstance } from './camunda.ts'

const BPMN_NS = 'http://www.omg.org/spec/BPMN/20100524/MODEL'

/** `id` cổng → (`id` phần tử đích → tên nhánh). Chỉ gồm các luồng có tên. */
function readBranchNames(xml: string): Map<string, Map<string, string>> {
  const branches = new Map<string, Map<string, string>>()
  const flows = new DOMParser().parseFromString(xml, 'application/xml').getElementsByTagNameNS(BPMN_NS, 'sequenceFlow')
  for (const flow of flows) {
    const source = flow.getAttribute('sourceRef')
    const target = flow.getAttribute('targetRef')
    const name = flow.getAttribute('name')
    if (!source || !target || !name) continue
    const targets = branches.get(source) ?? new Map<string, string>()
    targets.set(target, name)
    branches.set(source, targets)
  }
  return branches
}

const BRANCH_NAMES = readBranchNames(bpmnXml)

/** Tên nhánh mà lượt khám đã đi sau cổng ở vị trí `index`; `null` nếu cổng chưa đi tiếp hoặc nhánh không có tên. */
export function branchTaken(steps: ElementInstance[], index: number): string | null {
  const targets = BRANCH_NAMES.get(steps[index].elementId)
  if (!targets) return null
  const next = steps.slice(index + 1).find((step) => targets.has(step.elementId))
  return next ? (targets.get(next.elementId) ?? null) : null
}
