import { AlertCircle, Check, CheckCircle2, Inbox, Play, RefreshCw, Workflow } from 'lucide-react'
import { useEffect, useId, useState } from 'react'
import type { ReactNode } from 'react'
import { branchTaken } from './bpmn.ts'
import {
  completeTask,
  deployProcess,
  getClusterVersion,
  getDeployedVersion,
  listOpenTasks,
  listSteps,
  listVisits,
  startVisit,
} from './camunda.ts'
import type { ElementInstance, ProcessInstance, UserTask } from './camunda.ts'
import { DEFAULT_VARIABLES, initialAnswers, isAsked, ROLES, START_FORM, TASK_FORMS, toVariables } from './forms.ts'
import type { Choice, Variables } from './forms.ts'
import { Select } from '../ui/Select.tsx'

/** Camunda ghi dữ liệu tra cứu chậm hơn lệnh một chút, nên màn hình tự tải lại theo chu kỳ. */
const POLL_MS = 2000
const VISITS_SHOWN = 8
const ALL_ROLES = 'all'
const TOAST_MS = 4000

type Cluster = { state: 'checking' } | { state: 'up'; version: string } | { state: 'down' }
type Notice = { error: boolean; text: string; id: number }

/** Dữ liệu đọc từ Camunda ở lần tải gần nhất. */
interface Snapshot {
  deployedVersion: number | null
  tasks: UserTask[]
  visits: ProcessInstance[]
  /** Lượt khám mà `steps` thuộc về */
  stepsOf: string | null
  steps: ElementInstance[]
}

const NOTHING: Snapshot = { deployedVersion: null, tasks: [], visits: [], stepsOf: null, steps: [] }

const ROLE_LABEL: Record<string, string> = Object.fromEntries(ROLES.map((role) => [role.id, role.label]))

function roleOf(task: UserTask): string {
  return task.candidateGroups.map((group) => ROLE_LABEL[group] ?? group).join(', ')
}

function clock(isoTime: string): string {
  return new Date(isoTime).toLocaleTimeString('vi-VN', { hour12: false })
}

function duration(step: ElementInstance): string {
  if (!step.endDate) return 'đang chờ'
  const seconds = Math.round((Date.parse(step.endDate) - Date.parse(step.startDate)) / 1000)
  return seconds < 60 ? `${seconds} giây` : `${Math.floor(seconds / 60)} phút ${seconds % 60} giây`
}

function messageOf(cause: unknown): string {
  return cause instanceof Error ? cause.message : String(cause)
}

export function TaskDemo({ topbar }: { topbar: (title: string, right: ReactNode) => ReactNode }) {
  const [cluster, setCluster] = useState<Cluster>({ state: 'checking' })
  const [{ deployedVersion, tasks: openTasks, visits, stepsOf, steps }, setSnapshot] = useState(NOTHING)
  const [completedKeys, setCompletedKeys] = useState<string[]>([])
  const [role, setRole] = useState(ALL_ROLES)
  const [taskKey, setTaskKey] = useState<string | null>(null)
  const [visitKey, setVisitKey] = useState<string | null>(null)
  const [notice, setNotice] = useState<Notice | null>(null)
  const [noticeOpen, setNoticeOpen] = useState(false)
  const [loadError, setLoadError] = useState<string | null>(null)
  const [busy, setBusy] = useState(false)
  const [tick, setTick] = useState(0)

  const refresh = () => setTick((value) => value + 1)

  useEffect(() => {
    const timer = setInterval(refresh, POLL_MS)
    return () => clearInterval(timer)
  }, [])

  useEffect(() => {
    if (!notice) return
    const timer = setTimeout(() => setNoticeOpen(false), TOAST_MS)
    return () => clearTimeout(timer)
  }, [notice])

  useEffect(() => {
    let stale = false
    async function load() {
      let version: string
      try {
        version = await getClusterVersion()
      } catch {
        if (stale) return
        setCluster({ state: 'down' })
        setSnapshot(NOTHING)
        return
      }
      if (stale) return
      setCluster({ state: 'up', version })
      try {
        const [deployed, tasks, recentVisits, visitSteps] = await Promise.all([
          getDeployedVersion(),
          listOpenTasks(),
          listVisits(VISITS_SHOWN),
          visitKey ? listSteps(visitKey) : [],
        ])
        if (stale) return
        setSnapshot({ deployedVersion: deployed, tasks, visits: recentVisits, stepsOf: visitKey, steps: visitSteps })
        setLoadError(null)
      } catch (cause) {
        if (!stale) setLoadError(messageOf(cause))
      }
    }
    load()
    return () => {
      stale = true
    }
  }, [tick, visitKey])

  /** Chạy một lệnh gửi lên Camunda, báo kết quả bằng toast rồi tải lại màn hình. */
  async function run(action: () => Promise<string>) {
    setBusy(true)
    try {
      setNotice({ error: false, text: await action(), id: Date.now() })
    } catch (cause) {
      setNotice({ error: true, text: messageOf(cause), id: Date.now() })
    } finally {
      setNoticeOpen(true)
      setBusy(false)
      refresh()
    }
  }

  const up = cluster.state === 'up'
  // Task vừa hoàn tất còn nằm trong kết quả tra cứu thêm một nhịp; ẩn ngay để không bấm hoàn tất hai lần.
  const tasks = openTasks.filter((task) => !completedKeys.includes(task.userTaskKey))
  const shownTasks = tasks.filter((task) => role === ALL_ROLES || task.candidateGroups.includes(role))
  // Task đang mở form: task vừa bấm chọn; nếu nó đã xong thì chuyển sang task kế tiếp của cùng lượt khám.
  const openTask =
    shownTasks.find((task) => task.userTaskKey === taskKey) ??
    shownTasks.find((task) => task.processInstanceKey === visitKey)
  const shownVisit = visits.find((visit) => visit.processInstanceKey === visitKey)

  const openCount = (roleId: string) =>
    tasks.filter((task) => roleId === ALL_ROLES || task.candidateGroups.includes(roleId)).length

  const deployButton = up && (
    <button
      type="button"
      className="btn btn--outline"
      disabled={busy}
      onClick={() =>
        run(async () => {
          await deployProcess()
          return 'Đã deploy bpmn/to-be/C1-kham-ngoai-tru.bpmn lên Camunda.'
        })
      }
    >
      <RefreshCw aria-hidden />
      {deployedVersion === null ? 'Deploy C1 to-be' : 'Deploy lại'}
    </button>
  )

  return (
    <>
      {topbar(
        'Form task demo · C1 to-be',
        <span className="badge badge--warning">Dữ liệu giả lập</span>,
      )}

      <div className="content">
        <div className="camunda-bar">
          <ClusterStatus cluster={cluster} deployedVersion={deployedVersion} />
          {deployButton}
        </div>

        {cluster.state === 'down' && (
          <p className="banner" role="alert">
            <AlertCircle aria-hidden />
            <span>
              Chưa kết nối được Camunda ở localhost:8080. Từ thư mục gốc repo, chạy{' '}
              <code>docker compose -f infra/docker-compose.yml up -d --wait</code>; trang này tự kết nối lại.
            </span>
          </p>
        )}
        {loadError && (
          <p className="banner" role="alert">
            <AlertCircle aria-hidden />
            <span>Không đọc được dữ liệu từ Camunda: {loadError}</span>
          </p>
        )}

        <div className="task-grid">
          <div className="stack">
            <StartForm
              disabled={!up || deployedVersion === null || busy}
              hint={up && deployedVersion === null ? 'Bấm Deploy C1 to-be ở góc trên trước khi tạo lượt.' : null}
              onStart={(variables) =>
                run(async () => {
                  const key = await startVisit(variables)
                  setVisitKey(key)
                  setTaskKey(null)
                  return 'Đã tạo lượt khám mới. Form của bước đầu tiên sẽ hiện trong giây lát.'
                })
              }
            />

            <section className="card card--flush">
              <header className="card__head">
                <h2 className="card__title">Lượt khám demo</h2>
              </header>
              {visits.length === 0 ? (
                <p className="rows__empty">Chưa có lượt khám nào.</p>
              ) : (
                <ul className="rows">
                  {visits.map((visit) => {
                    const waiting = tasks.filter((task) => task.processInstanceKey === visit.processInstanceKey)
                    return (
                      <li key={visit.processInstanceKey}>
                        <button
                          type="button"
                          className="row"
                          aria-pressed={visit.processInstanceKey === visitKey}
                          onClick={() => {
                            setVisitKey(visit.processInstanceKey)
                            setTaskKey(null)
                            setRole(ALL_ROLES)
                          }}
                        >
                          <span className="row__main">
                            <span className="row__title">Lượt {clock(visit.startDate)}</span>
                            <span className="row__sub">{describeVisit(visit, waiting)}</span>
                          </span>
                          <VisitBadge visit={visit} />
                        </button>
                      </li>
                    )
                  })}
                </ul>
              )}
            </section>
          </div>

          <div className="stack">
            <section className="card card--flush">
              <header className="card__head">
                <div>
                  <h2 className="card__title">Việc cần làm theo vai trò</h2>
                  <p className="card__desc">Mỗi user task thuộc một nhóm người làm (candidateGroups) trên sơ đồ.</p>
                </div>
              </header>
              <div className="card__tools">
                <Select
                  label="Vai trò"
                  value={role}
                  options={[{ id: ALL_ROLES, label: 'Tất cả' }, ...ROLES].map((item) => ({
                    value: item.id,
                    label: `${item.label} · ${openCount(item.id)} việc`,
                  }))}
                  onChange={setRole}
                />
              </div>

              {shownTasks.length === 0 ? (
                <div className="empty">
                  <span className="empty__icon" aria-hidden>
                    <Inbox />
                  </span>
                  <p className="empty__text">
                    {!up && 'Chưa kết nối Camunda nên chưa đọc được task.'}
                    {up && tasks.length === 0 && 'Không có task nào đang chờ. Tạo một lượt khám mới ở cột bên trái.'}
                    {up && tasks.length > 0 && 'Vai trò này không có task đang chờ. Chọn vai trò khác ở ô Vai trò, mỗi lựa chọn ghi số việc đang chờ.'}
                  </p>
                </div>
              ) : (
                <ul className="rows">
                  {shownTasks.map((task) => (
                    <li key={task.userTaskKey}>
                      <button
                        type="button"
                        className="row"
                        aria-pressed={task.userTaskKey === openTask?.userTaskKey}
                        onClick={() => {
                          setTaskKey(task.userTaskKey)
                          setVisitKey(task.processInstanceKey)
                        }}
                      >
                        <span className="row__main">
                          <span className="row__title">{task.name}</span>
                          <span className="row__sub">
                            {roleOf(task)} · lượt {visitClock(visits, task.processInstanceKey)}
                          </span>
                        </span>
                      </button>
                    </li>
                  ))}
                </ul>
              )}
            </section>

            {openTask && (
              <TaskForm
                key={openTask.userTaskKey}
                task={openTask}
                visitLabel={visitClock(visits, openTask.processInstanceKey)}
                busy={busy}
                onComplete={(variables) =>
                  run(async () => {
                    await completeTask(openTask.userTaskKey, variables)
                    setCompletedKeys((keys) => [...keys, openTask.userTaskKey])
                    setVisitKey(openTask.processInstanceKey)
                    return `Đã hoàn tất "${openTask.name}".`
                  })
                }
              />
            )}

            {shownVisit && (
              <section className="card card--flush">
                <header className="card__head">
                  <div>
                    <h2 className="card__title">Đường đi của lượt {clock(shownVisit.startDate)}</h2>
                    <p className="card__desc">Các bước lượt khám đã qua trên Camunda và nhánh đã đi ở từng cổng.</p>
                  </div>
                  <a
                    className="link-btn"
                    href={`http://localhost:8080/operate/processes/${shownVisit.processInstanceKey}`}
                    target="_blank"
                    rel="noreferrer"
                  >
                    Mở trên Operate
                  </a>
                </header>
                <Timeline steps={stepsOf === visitKey ? steps : []} />
              </section>
            )}
          </div>
        </div>
      </div>

      <div
        className={notice?.error ? 'toast toast--error' : 'toast'}
        data-state={noticeOpen ? 'open' : 'closed'}
        role="status"
        aria-live="polite"
      >
        {notice?.error ? <AlertCircle aria-hidden /> : <CheckCircle2 aria-hidden />}
        <span>{notice?.text}</span>
      </div>
    </>
  )
}

function ClusterStatus({ cluster, deployedVersion }: { cluster: Cluster; deployedVersion: number | null }) {
  if (cluster.state === 'checking') {
    return <span className="status">Đang kiểm tra Camunda…</span>
  }
  if (cluster.state === 'down') {
    return (
      <span className="status status--down">
        <span className="status__dot" aria-hidden />
        Camunda chưa chạy
      </span>
    )
  }
  return (
    <span className="status status--up">
      <span className="status__dot" aria-hidden />
      Camunda {cluster.version}
      <span className="muted">
        · {deployedVersion === null ? 'chưa deploy C1 to-be' : `C1 to-be phiên bản ${deployedVersion}`}
      </span>
    </span>
  )
}

function VisitBadge({ visit }: { visit: ProcessInstance }) {
  if (visit.hasIncident) return <span className="badge badge--error">Sự cố</span>
  if (visit.state === 'COMPLETED') return <span className="badge badge--success">Đã kết thúc</span>
  if (visit.state === 'TERMINATED') return <span className="badge badge--neutral">Đã hủy</span>
  return <span className="badge badge--warning">Đang khám</span>
}

function visitClock(visits: ProcessInstance[], processInstanceKey: string): string {
  const visit = visits.find((item) => item.processInstanceKey === processInstanceKey)
  return visit ? clock(visit.startDate) : `#${processInstanceKey.slice(-4)}`
}

function describeVisit(visit: ProcessInstance, waiting: UserTask[]): string {
  if (visit.hasIncident) return 'Có sự cố (incident), xem trên Operate'
  if (visit.state !== 'ACTIVE') return 'Không còn task nào chờ'
  if (waiting.length === 0) return 'Đang chuyển bước…'
  return `Đang chờ: ${waiting.map((task) => `${task.name} (${roleOf(task)})`).join('; ')}`
}

function ChoiceField(props: {
  choice: Choice
  value: Variables[string]
  onChange: (value: Variables[string]) => void
}) {
  const name = useId()
  return (
    <fieldset>
      <legend className="legend">{props.choice.question}</legend>
      {props.choice.help && <p className="help">{props.choice.help}</p>}
      <div className="radios">
        {props.choice.options.map((option) => (
          <label key={String(option.value)} className="choice">
            <input
              type="radio"
              className="radio"
              name={name}
              checked={props.value === option.value}
              onChange={() => props.onChange(option.value)}
            />
            {option.label}
          </label>
        ))}
      </div>
    </fieldset>
  )
}

function Choices(props: { choices: Choice[]; answers: Variables; onChange: (answers: Variables) => void }) {
  return props.choices
    .filter((choice) => isAsked(choice, props.answers))
    .map((choice) => (
      <ChoiceField
        key={choice.variable}
        choice={choice}
        value={props.answers[choice.variable]}
        onChange={(value) => props.onChange({ ...props.answers, [choice.variable]: value })}
      />
    ))
}

function StartForm(props: { disabled: boolean; hint: string | null; onStart: (variables: Variables) => void }) {
  const [answers, setAnswers] = useState(() => initialAnswers(START_FORM))
  return (
    <form
      className="card"
      onSubmit={(event) => {
        event.preventDefault()
        props.onStart({ ...DEFAULT_VARIABLES, ...toVariables(START_FORM, answers) })
      }}
    >
      <header className="card__head">
        <div>
          <h2 className="card__title">Tạo lượt khám mới</h2>
          <p className="card__desc">Hai cổng đầu quy trình cần biết ngay khi người bệnh đến.</p>
        </div>
      </header>
      <div className="form-section">
        <Choices choices={START_FORM} answers={answers} onChange={setAnswers} />
      </div>
      <div className="form-foot">
        {props.hint && <p className="note">{props.hint}</p>}
        <button type="submit" className="btn btn--primary" disabled={props.disabled}>
          <Play aria-hidden />
          Bắt đầu lượt khám
        </button>
      </div>
    </form>
  )
}

function TaskForm(props: {
  task: UserTask
  visitLabel: string
  busy: boolean
  onComplete: (variables: Variables) => void
}) {
  const choices = TASK_FORMS[props.task.elementId] ?? []
  const [answers, setAnswers] = useState(() => initialAnswers(choices))
  const [done, setDone] = useState(false)

  return (
    <form
      className="card"
      onSubmit={(event) => {
        event.preventDefault()
        props.onComplete(toVariables(choices, answers))
      }}
    >
      <header className="card__head">
        <div>
          <h2 className="card__title">{props.task.name}</h2>
          <p className="card__desc">
            {roleOf(props.task)} · lượt {props.visitLabel}. Form chỉ ghi lựa chọn rẽ nhánh, không nhập thông tin cá
            nhân hay y tế của người bệnh.
          </p>
        </div>
      </header>

      {choices.length > 0 && (
        <div className="form-section">
          <Choices choices={choices} answers={answers} onChange={setAnswers} />
        </div>
      )}

      <div className="form-foot">
        <label className="choice">
          <span className="checkbox">
            <input type="checkbox" checked={done} onChange={(event) => setDone(event.target.checked)} />
            <Check strokeWidth={3} aria-hidden />
          </span>
          Đã làm xong bước này
        </label>
        <button type="submit" className="btn btn--primary" disabled={!done || props.busy} aria-busy={props.busy}>
          <Workflow aria-hidden />
          Hoàn tất bước
        </button>
      </div>
    </form>
  )
}

/** Sự kiện, task và cổng có tên mà lượt khám đã đi qua; bỏ cổng gộp và cổng song song không tên. */
function Timeline({ steps }: { steps: ElementInstance[] }) {
  return (
    <ol className="timeline">
      {steps.map((step, index) => {
        const gateway = step.type.endsWith('GATEWAY')
        // Cổng không đặt tên thì Camunda trả tên trùng với id.
        if (gateway && step.elementName === step.elementId) return null
        const branch = gateway ? branchTaken(steps, index) : null
        let dot = 'timeline__dot'
        if (gateway) dot += ' timeline__dot--gateway'
        else if (step.state === 'ACTIVE') dot += ' timeline__dot--active'
        else if (step.type === 'END_EVENT') dot += ' timeline__dot--end'
        return (
          <li key={step.elementInstanceKey}>
            <span className="timeline__mark" aria-hidden>
              <span className={dot} />
            </span>
            <span className={gateway ? 'timeline__text timeline__gateway' : 'timeline__text'}>
              {step.elementName}
              {branch && <strong> → {branch}</strong>}
              {step.type === 'USER_TASK' && <span className="timeline__meta"> · {duration(step)}</span>}
              {step.type === 'END_EVENT' && <span className="timeline__meta"> · kết thúc</span>}
            </span>
            <time>{clock(step.startDate)}</time>
          </li>
        )
      })}
    </ol>
  )
}
