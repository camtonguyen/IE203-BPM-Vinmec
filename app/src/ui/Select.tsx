import { Check, ChevronDown } from 'lucide-react'
import { useEffect, useId, useRef, useState } from 'react'
import type { KeyboardEvent } from 'react'

export interface SelectOption {
  value: string
  label: string
}

/**
 * Ô chọn dạng nút lọc (choice-controls.md, mục Select): nút trông như ô nhập, danh sách tự dựng thay cho
 * <select> gốc để bấm vào không bung menu xám của hệ điều hành. Giữ trong DOM cả lúc đóng để chạy chuyển động ra.
 */
export function Select(props: {
  label: string
  value: string
  options: SelectOption[]
  onChange: (value: string) => void
}) {
  const id = useId()
  const rootRef = useRef<HTMLDivElement>(null)
  const buttonRef = useRef<HTMLButtonElement>(null)
  const [open, setOpen] = useState(false)
  const [highlighted, setHighlighted] = useState(0)
  const selectedIndex = Math.max(
    0,
    props.options.findIndex((option) => option.value === props.value),
  )
  const selected = props.options[selectedIndex]

  useEffect(() => {
    if (!open) return
    const onPointerDown = (event: PointerEvent) => {
      if (!rootRef.current?.contains(event.target as Node)) setOpen(false)
    }
    document.addEventListener('pointerdown', onPointerDown)
    return () => document.removeEventListener('pointerdown', onPointerDown)
  }, [open])

  function show() {
    setHighlighted(selectedIndex)
    setOpen(true)
  }

  function choose(index: number) {
    props.onChange(props.options[index].value)
    setOpen(false)
    buttonRef.current?.focus()
  }

  function onKeyDown(event: KeyboardEvent) {
    const last = props.options.length - 1
    if (!open) {
      if (['ArrowDown', 'ArrowUp', 'Enter', ' '].includes(event.key)) {
        event.preventDefault()
        show()
      }
      return
    }
    if (event.key === 'Escape' || event.key === 'Tab') {
      if (event.key === 'Escape') event.preventDefault()
      setOpen(false)
    } else if (event.key === 'ArrowDown') {
      event.preventDefault()
      setHighlighted((index) => Math.min(last, index + 1))
    } else if (event.key === 'ArrowUp') {
      event.preventDefault()
      setHighlighted((index) => Math.max(0, index - 1))
    } else if (event.key === 'Home' || event.key === 'End') {
      event.preventDefault()
      setHighlighted(event.key === 'Home' ? 0 : last)
    } else if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault()
      choose(highlighted)
    }
  }

  return (
    <div className="select" ref={rootRef}>
      <button
        ref={buttonRef}
        type="button"
        role="combobox"
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-controls={`${id}-list`}
        aria-activedescendant={open ? `${id}-${highlighted}` : undefined}
        aria-label={`${props.label}: ${selected?.label ?? ''}`}
        className="select__button"
        onClick={() => (open ? setOpen(false) : show())}
        onKeyDown={onKeyDown}
      >
        <span className="select__label">{props.label}:</span>
        <span className="select__value">{selected?.label}</span>
        <ChevronDown className="select__chevron" aria-hidden />
      </button>
      <div className="popover" data-state={open ? 'open' : 'closed'}>
        <ul id={`${id}-list`} role="listbox" aria-label={props.label} className="popover__list">
          {props.options.map((option, index) => (
            <li
              key={option.value}
              id={`${id}-${index}`}
              role="option"
              aria-selected={index === selectedIndex}
              data-highlighted={index === highlighted}
              className="option"
              onPointerMove={() => setHighlighted(index)}
              onClick={() => choose(index)}
            >
              {option.label}
              <Check className="option__check" aria-hidden />
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}
