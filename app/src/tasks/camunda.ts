// REST API v2 của Camunda 8 (infra/docker-compose.yml), gọi qua proxy /camunda của Vite (vite.config.ts).
// Các lời gọi giống infra/camunda/run_c1_test.py của T50.
import bpmnXml from '../../../bpmn/to-be/C1-kham-ngoai-tru.bpmn?raw'
import type { Variables } from './forms.ts'

export const PROCESS_ID = 'Process_C1_ToBe'
const BPMN_FILE = 'C1-kham-ngoai-tru.bpmn'
/** Tài khoản mặc định của bản Camunda local; task được gán cho tài khoản này trước khi hoàn tất. */
const ASSIGNEE = 'demo'

export interface UserTask {
  userTaskKey: string
  name: string
  elementId: string
  candidateGroups: string[]
  processInstanceKey: string
}

export interface ProcessInstance {
  processInstanceKey: string
  startDate: string
  state: 'ACTIVE' | 'COMPLETED' | 'TERMINATED'
  hasIncident: boolean
}

export interface ElementInstance {
  elementInstanceKey: string
  elementId: string
  elementName: string
  type: string
  state: string
  startDate: string
  endDate: string | null
}

interface SearchResult<Item> {
  items: Item[]
}

async function request<Body>(path: string, init?: RequestInit): Promise<Body> {
  const response = await fetch(`/camunda${path}`, init)
  const text = await response.text()
  let body: unknown = null
  try {
    body = text ? JSON.parse(text) : null
  } catch {
    // Không phải JSON: proxy báo lỗi vì Camunda chưa chạy, hoặc app được mở không qua Vite.
    throw new Error(`Camunda không trả lời đúng định dạng (HTTP ${response.status})`)
  }
  if (!response.ok) {
    const problem = body as { detail?: string; title?: string } | null
    throw new Error(problem?.detail ?? problem?.title ?? `HTTP ${response.status}`)
  }
  return body as Body
}

function post<Body>(path: string, payload: unknown): Promise<Body> {
  return request<Body>(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  })
}

/** Phiên bản cluster; ném lỗi nếu chưa kết nối được. */
export async function getClusterVersion(): Promise<string> {
  const topology = await request<{ gatewayVersion: string }>('/v2/topology')
  return topology.gatewayVersion
}

/** Phiên bản mới nhất của C1 to-be đã deploy, hoặc `null` nếu chưa deploy. */
export async function getDeployedVersion(): Promise<number | null> {
  const result = await post<SearchResult<{ version: number }>>('/v2/process-definitions/search', {
    filter: { processDefinitionId: PROCESS_ID },
    sort: [{ field: 'version', order: 'DESC' }],
    page: { limit: 1 },
  })
  return result.items[0]?.version ?? null
}

/** Deploy đúng file BPMN gốc của repo. Nội dung không đổi thì Camunda giữ nguyên phiên bản. */
export async function deployProcess(): Promise<void> {
  const form = new FormData()
  form.append('resources', new Blob([bpmnXml], { type: 'application/xml' }), BPMN_FILE)
  await request('/v2/deployments', { method: 'POST', body: form })
}

export async function startVisit(variables: Variables): Promise<string> {
  const instance = await post<{ processInstanceKey: string }>('/v2/process-instances', {
    processDefinitionId: PROCESS_ID,
    variables,
  })
  return instance.processInstanceKey
}

/** Các lượt khám demo mới nhất, cả đang chạy lẫn đã xong. */
export async function listVisits(limit: number): Promise<ProcessInstance[]> {
  const result = await post<SearchResult<ProcessInstance>>('/v2/process-instances/search', {
    filter: { processDefinitionId: PROCESS_ID },
    sort: [{ field: 'startDate', order: 'DESC' }],
    page: { limit },
  })
  return result.items
}

export async function listOpenTasks(): Promise<UserTask[]> {
  const result = await post<SearchResult<UserTask>>('/v2/user-tasks/search', {
    filter: { processDefinitionId: PROCESS_ID, state: 'CREATED' },
    sort: [{ field: 'creationDate', order: 'ASC' }],
    page: { limit: 100 },
  })
  return result.items
}

export async function completeTask(userTaskKey: string, variables: Variables): Promise<void> {
  await post(`/v2/user-tasks/${userTaskKey}/assignment`, { assignee: ASSIGNEE })
  await post(`/v2/user-tasks/${userTaskKey}/completion`, { variables })
}

/** Các phần tử lượt khám đã đi qua, theo thứ tự thời gian. */
export async function listSteps(processInstanceKey: string): Promise<ElementInstance[]> {
  const result = await post<SearchResult<ElementInstance>>('/v2/element-instances/search', {
    filter: { processInstanceKey },
    sort: [
      { field: 'startDate', order: 'ASC' },
      { field: 'elementInstanceKey', order: 'ASC' },
    ],
    page: { limit: 200 },
  })
  return result.items
}
