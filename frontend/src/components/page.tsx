import { useEffect, useRef } from 'react'
import type { ReactNode } from 'react'
import { Link } from 'react-router'
import { ArrowLeftIcon } from '@phosphor-icons/react'

export function PageHeader({ eyebrow, title, description, action, back, compact, titleAccessory }: {
  eyebrow?: string; title: string; description?: string; action?: ReactNode; back?: { to: string; label: string }; compact?: boolean; titleAccessory?: ReactNode
}) {
  const heading = useRef<HTMLHeadingElement>(null)
  useEffect(() => {
    document.title = `${title} · HustlyTasker`
    heading.current?.focus({ preventScroll: true })
  }, [title])
  const backLink = back && <Link className="back-link" to={back.to}><ArrowLeftIcon aria-hidden="true" />{back.label}</Link>
  const titleHeading = <h1 ref={heading} tabIndex={-1}>{title}</h1>
  return <header className={`page-header${compact ? ' page-header--compact' : ''}${titleAccessory ? ' page-header--with-accessory' : ''}`}>
    {compact && backLink}
    <div className="page-header__intro">
      {!compact && backLink}
      {eyebrow && <p className="eyebrow">{eyebrow}</p>}
      {titleAccessory ? <div className="page-header__title-group">{titleHeading}{titleAccessory}</div> : titleHeading}
      {description && <p className="page-description">{description}</p>}
    </div>
    {action && <div className="page-header__action">{action}</div>}
  </header>
}

const dateFormatter = new Intl.DateTimeFormat('vi-VN', { day: '2-digit', month: '2-digit', year: 'numeric' })
const timeFormatter = new Intl.DateTimeFormat('vi-VN', { hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })

export function dateLabel(value: string) {
  return dateFormatter.format(new Date(value))
}

export function dateTimeLabel(value: string) {
  const date = new Date(value)
  return `${dateFormatter.format(date)} ${timeFormatter.format(date)}`
}

export function periodLabel(value: string | null) {
  if (!value) return 'Chưa có kỳ làm việc'
  return new Intl.DateTimeFormat('vi-VN', { month: 'long', year: 'numeric', timeZone: 'UTC' })
    .format(new Date(`${value}T00:00:00Z`))
}
