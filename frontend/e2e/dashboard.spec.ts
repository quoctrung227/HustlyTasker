import { createHash } from 'node:crypto'
import { join } from 'node:path'
import AxeBuilder from '@axe-core/playwright'
import { expect, test, type Page } from '@playwright/test'

function required(name: string): string {
  const value = process.env[name]
  if (!value) throw new Error('Use the isolated Dashboard integration launcher.')
  return value
}

const runId = required('HT_FRONTEND_TEST_RUN_ID')
if (!/^[a-f0-9]{32}$/.test(runId)) throw new Error('Invalid isolated fixture run identity.')
function fixtureId(label: string): string {
  const hash = createHash('sha1').update(Buffer.from(runId, 'hex')).update(label, 'utf8').digest()
  hash[6] = (hash.readUInt8(6) & 0x0f) | 0x50
  hash[8] = (hash.readUInt8(8) & 0x3f) | 0x80
  const hex = hash.subarray(0, 16).toString('hex')
  return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20)}`
}

const profile = fixtureId('management_profile')
const workspace = fixtureId('management_workspace')
const taskList = `/profiles/${profile}/workspaces/${workspace}/tasks`
const assignedDetail = `${taskList}/${fixtureId('dashboard_expired')}`
const assets = required('HT_FRONTEND_SCREENSHOT_DIR')
const organizationCards = (page: Page) => page.locator('.dashboard-profile')
const attention = (page: Page) => page.getByRole('region', { name: 'Công việc cần chú ý' })

async function login(page: Page, role: 'manager' | 'editor') {
  await page.goto('/login')
  await page.getByLabel('Email', { exact: true }).pressSequentially(`${role}.${runId}@example.test`)
  try {
    await page.getByLabel('Mật khẩu', { exact: true }).evaluate((element, password) => {
      if (!(element instanceof HTMLInputElement) || element.type !== 'password') throw new Error('Masked input required.')
      const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')?.set
      if (!setter) throw new Error('Native setter unavailable.')
      setter.call(element, password)
      element.dispatchEvent(new Event('input', { bubbles: true }))
    }, required('HT_FRONTEND_TEST_PASSWORD'))
  } catch { throw new Error('Isolated masked credential entry failed.') }
  await page.getByRole('button', { name: 'Đăng nhập', exact: true }).click()
  await expect(page).toHaveURL('/dashboard')
  await expect(organizationCards(page)).toHaveCount(3)
  // The manager receives two review notifications. The Editor has a longer feed, capped at three here.
  await expect(page.locator('.dashboard-activity li')).toHaveCount(role === 'manager' ? 2 : 3)
}

async function verifyLayoutAndCapture(page: Page, role: 'manager' | 'editor') {
  await page.emulateMedia({ reducedMotion: 'reduce' })
  const viewports = [
    { width: 1920, height: 1080 }, { width: 1920, height: 960 }, { width: 1440, height: 900 },
    { width: 768, height: 1024 }, { width: 844, height: 390 }, { width: 375, height: 812 }, { width: 390, height: 844 },
  ]
  for (const viewport of viewports) {
    await page.setViewportSize(viewport)
    const dimensions = await page.locator('.dashboard-overview').evaluate((overview) => {
      function measureRows(selector: string) {
        const rects = Array.from(overview.querySelectorAll(selector), (item) => item.getBoundingClientRect())
        return { rows: new Set(rects.map(({ top }) => top)).size, widths: rects.map(({ width }) => width) }
      }
      return {
        documentWidth: document.documentElement.scrollWidth,
        width: document.documentElement.clientWidth,
        documentHeight: document.documentElement.scrollHeight,
        dashboardWidth: overview.getBoundingClientRect().width,
        panelBottom: overview.querySelector('.dashboard-panels')?.getBoundingClientRect().bottom,
        profiles: measureRows('.dashboard-profile'),
        indicators: measureRows('.dashboard-indicator'),
        panels: measureRows('.dashboard-panel'),
        height: innerHeight,
        zoom: window.visualViewport?.scale,
      }
    })
    expect(dimensions.zoom).toBe(1)
    expect(dimensions.documentWidth).toBeLessThanOrEqual(dimensions.width)
    expect(dimensions.profiles.rows).toBe(viewport.width < 640 ? 3 : 1)
    expect(dimensions.indicators.rows).toBe(viewport.width < 640 ? 2 : 1)
    expect(dimensions.panels.rows).toBe(viewport.width <= 1050 ? 2 : 1)
    for (const { widths } of [dimensions.profiles, dimensions.indicators, dimensions.panels]) {
      expect(Math.max(...widths) - Math.min(...widths)).toBeLessThanOrEqual(1)
    }
    if (viewport.width === 1920) {
      expect(dimensions.dashboardWidth).toBeGreaterThanOrEqual(1500)
      expect(dimensions.panelBottom).toBeLessThanOrEqual(dimensions.height)
      if (viewport.height === 1080) expect(dimensions.documentHeight).toBeLessThanOrEqual(dimensions.height + 1)
      else await expect(page.locator('.app-footer')).toBeInViewport()
    }
    if (viewport.height === 1080 || viewport.width === 390) {
      const audit = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze()
      expect(audit.violations.map(({ id }) => id)).toEqual([])
      await page.screenshot({ path: join(assets, `${role}-${viewport.width === 1920 ? 'desktop' : 'mobile'}.png`), fullPage: true })
    }
    console.log(`HT_DASHBOARD_LAYOUT ${role} ${JSON.stringify(dimensions)}`)
  }
}

test('signed-in pages share header geometry and preserve navigation when scrolling', async ({ page }) => {
  test.setTimeout(120_000)
  await login(page, 'manager')
  for (const viewport of [{ width: 1920, height: 1080 }, { width: 375, height: 812 }]) {
    await page.setViewportSize(viewport)
    for (const path of ['/dashboard', '/profiles', '/analytics', '/notifications', '/trash', '/account', taskList]) {
      await page.goto(path)
      const heading = page.locator('main h1').first()
      await expect(heading).toBeVisible()
      await expect(page.locator('main .page-skeleton')).toHaveCount(0)
      if (path === '/dashboard' && viewport.width >= 1024) {
        const banner = await page.locator('.dashboard-banner').boundingBox()
        const message = await page.locator('#dashboard-brand-message').boundingBox()
        if (!banner || !message) throw new Error('Dashboard banner missing')
        expect(banner.height).toBeGreaterThanOrEqual(180)
        expect(banner.height).toBeLessThanOrEqual(220)
        expect(Math.abs(message.y + message.height / 2 - banner.y - banner.height / 2)).toBeLessThan(1)
      }
      if (path === taskList) {
        const rows = page.locator('.task-row')
        await expect(rows.first()).toBeVisible()
        if (viewport.width >= 1024) {
          const heights = await rows.evaluateAll(items => items.map(item => item.getBoundingClientRect().height))
          expect(Math.min(...heights)).toBeGreaterThanOrEqual(80)
          expect(Math.max(...heights)).toBeLessThanOrEqual(100)
        }
        await expect(rows.locator('.task-preview').first()).toHaveCSS('text-overflow', 'ellipsis')
      }
      await expect(page.locator('.topbar')).toHaveCSS('height', '66px')
      await expect(heading).toHaveCSS('font-size', viewport.width === 375 ? '28px' : '30px')
      await expect(page.locator('.sidebar')).toHaveCSS(viewport.width === 375 ? 'display' : 'width', viewport.width === 375 ? 'none' : '240px')
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
      await page.screenshot({ path: join(assets, `shell-${viewport.width}-${path.split('/').pop()}.png`) })
    }
    await page.goto('/analytics')
    await expect(page.locator('.analytics-kpis')).toBeVisible()
    await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight))
    await expect.poll(() => page.evaluate(() => scrollY)).toBeGreaterThan(0)
    expect((await page.locator('.topbar').boundingBox())?.y).toBe(0)
    await page.getByRole('button', { name: 'Mở thông báo' }).click()
    await expect(page.getByRole('dialog', { name: 'Thông báo của bạn' })).toBeVisible()
    await page.keyboard.press('Escape')
    await expect(page.getByRole('dialog')).toHaveCount(0)
  }
})

test('manager overview respects each Workspace role and links to ranked organizations', async ({ page }) => {
  test.setTimeout(100_000)
  await page.setViewportSize({ width: 1920, height: 1080 })
  await login(page, 'manager')
  await expect(attention(page).getByRole('listitem')).toHaveCount(3)
  await expect(attention(page).getByText('Bản dựng của đồng nghiệp')).toBeVisible()
  await expect(page.getByText('Fixture ngoài phân công cá nhân')).toHaveCount(0)
  await expect(page.getByText('Hậu kỳ video')).toHaveCount(0)
  const recent = fixtureId('dashboard_release')
  await organizationCards(page).filter({ hasText: 'Kế hoạch phát hành' }).click()
  await expect(page.getByRole('heading', { name: 'Kế hoạch phát hành', exact: true })).toBeVisible()
  await expect(page.getByRole('main')).toHaveCSS('max-width', '1360px')
  await page.getByRole('navigation', { name: 'Điều hướng chính' }).getByRole('link', { name: 'Tổng quan' }).click()
  await expect(organizationCards(page).first()).toHaveAttribute('href', `/profiles/${recent}`)
  const revoked = await page.request.get(`/api/v1/dashboard/?recent=${fixtureId('dashboard_editing')}`)
  expect(revoked.status()).toBe(200)
  expect(await revoked.text()).not.toContain('Hậu kỳ video')
  await verifyLayoutAndCapture(page, 'manager')

  const work = page.getByRole('navigation', { name: 'Tổng quan công việc' })
  await work.getByRole('link', { name: /Đang thực hiện/ }).focus()
  await page.keyboard.press('Enter')
  await expect(page).toHaveURL('/dashboard?attention=working#dashboard-attention')
  await expect(page.getByRole('heading', { name: 'Công việc cần chú ý' })).toBeFocused()
  await expect(attention(page).getByRole('link', { name: /Fixture ngoài phân công cá nhân/ })).toHaveCount(0)
  await page.getByRole('link', { name: 'Bỏ lọc' }).click()
  await expect(page).toHaveURL('/dashboard#dashboard-attention')
})

test('Editor sees personal tasks and goes through the authorized Start list', async ({ page }) => {
  test.setTimeout(100_000)
  await login(page, 'editor')
  await expect(attention(page).getByRole('listitem')).toHaveCount(3)
  await expect(attention(page).getByText('Dựng đoạn mở đầu')).toBeVisible()
  await expect(attention(page).getByText('Đồng bộ phụ đề tiếng Việt')).toBeVisible()
  await expect(page.getByText('Bản dựng của đồng nghiệp')).toHaveCount(0)
  await expect(page.getByText('Chi tiết riêng tư chỉ có trong Task')).toHaveCount(0)
  const detail = await page.request.get(`/api/v1${assignedDetail}/`)
  expect(detail.status()).toBe(404)
  await verifyLayoutAndCapture(page, 'editor')

  await page.getByRole('navigation', { name: 'Tổng quan công việc' }).getByRole('link', { name: /Cần bắt đầu/ }).click()
  const task = attention(page).getByRole('link', { name: /Dựng đoạn mở đầu/ })
  await expect(task).toHaveAttribute('href', `${taskList}?status=ASSIGNED`)
  await task.click()
  await expect(page).toHaveURL(`${taskList}?status=ASSIGNED`)
  const assignedCard = page.locator('.task-row').filter({ hasText: 'Dựng đoạn mở đầu' })
  await expect(assignedCard.getByRole('link')).toHaveCount(0)
  await assignedCard.getByRole('button', { name: 'Bắt đầu công việc' }).click()
  await expect(page).toHaveURL(assignedDetail)
  await expect(page.getByText('Chi tiết riêng tư chỉ có trong Task', { exact: true })).toBeVisible()
})
