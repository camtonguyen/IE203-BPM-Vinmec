import { Activity, ClipboardList, LayoutDashboard, Menu } from 'lucide-react'
import { useEffect, useState } from 'react'
import type { ReactNode } from 'react'
import { Dashboard } from './dashboard/Dashboard.tsx'
import { TaskDemo } from './tasks/TaskDemo.tsx'

const PAGES = [
  { id: 'dashboard', label: 'Dashboard KPI', icon: LayoutDashboard },
  { id: 'tasks', label: 'Form task demo', icon: ClipboardList },
] as const

type PageId = (typeof PAGES)[number]['id']

function pageFromHash(): PageId {
  return window.location.hash === '#tasks' ? 'tasks' : 'dashboard'
}

export default function App() {
  const [page, setPage] = useState<PageId>(pageFromHash)
  const [navOpen, setNavOpen] = useState(false)

  // Giữ trang đang xem trên URL (#dashboard, #tasks) để tải lại hoặc gửi link không bị về trang đầu.
  useEffect(() => {
    const onHashChange = () => {
      setPage(pageFromHash())
      setNavOpen(false)
    }
    window.addEventListener('hashchange', onHashChange)
    return () => window.removeEventListener('hashchange', onHashChange)
  }, [])

  useEffect(() => {
    if (!navOpen) return
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') setNavOpen(false)
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [navOpen])

  const topbar = (title: string, right: ReactNode) => (
    <header className="topbar">
      <button
        type="button"
        className="btn btn--ghost btn--icon menu-button"
        aria-label="Mở menu"
        aria-expanded={navOpen}
        onClick={() => setNavOpen(true)}
      >
        <Menu aria-hidden />
      </button>
      <h1>{title}</h1>
      <div className="topbar__right">{right}</div>
    </header>
  )

  return (
    <div className="app" data-nav={navOpen ? 'open' : 'closed'}>
      <aside className="sidebar force-dark" aria-label="Điều hướng">
        <div className="sidebar__brand">
          <span className="brand-mark" aria-hidden>
            <Activity size={18} strokeWidth={2.25} />
          </span>
          <p className="brand-name">
            Khám ngoại trú
            <span>Vinmec Central Park</span>
          </p>
        </div>
        <nav className="sidebar__nav">
          {PAGES.map(({ id, label, icon: Icon }) => (
            <a key={id} href={`#${id}`} className="nav-link" aria-current={page === id ? 'page' : undefined}>
              <Icon aria-hidden />
              {label}
            </a>
          ))}
        </nav>
      </aside>
      <div className="scrim" aria-hidden onClick={() => setNavOpen(false)} />

      <main className="main">{page === 'tasks' ? <TaskDemo topbar={topbar} /> : <Dashboard topbar={topbar} />}</main>
    </div>
  )
}
