import { join } from 'node:path'
import AxeBuilder from '@axe-core/playwright'
import { expect, test, type Page } from '@playwright/test'
import { countTasks, login, openTasksFromNavigation, required, scope } from './ai-helpers'
import { feedbackLogin, feedbackNavigate, feedbackOpen, feedbackScope, feedbackState } from './feedback-helpers'

// Django and PostgreSQL are real. The owned launcher substitutes the outbound
// HTTPS transport with a deterministic response for the selected provider.
const provider = process.env.HT_FRONTEND_AI_PROVIDER ?? 'openai'
if (provider !== 'groq' && provider !== 'openai') throw new Error('Invalid isolated AI provider fixture.')
const providerName = provider === 'groq' ? 'Groq' : 'OpenAI'
const mode = `${provider}_live`
const model = provider === 'groq' ? 'openai/gpt-oss-120b' : 'gpt-5.4-mini'
const viewports = [{ width: 375, height: 812 }, { width: 768, height: 1024 },
  { width: 1440, height: 1000 }, { width: 812, height: 375 }]

async function verifyViewport(page: Page, name: string) {
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
  const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze()
  expect(result.violations.map((item) => ({ id: item.id, targets: item.nodes.map((node) => node.target) }))).toEqual([])
  const size = page.viewportSize()
  await page.screenshot({ path: join(required('HT_FRONTEND_SCREENSHOT_DIR'), `${name}-${size?.width}x${size?.height}.png`), fullPage: true })
}

test(`${providerName} wire flow with fake transport saves the edited estimate for only the chosen flat Task`, async ({ page }) => {
  test.setTimeout(120_000)
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await login(page, 'ai_manager')
  await openTasksFromNavigation(page)
  expect(await countTasks(page.request)).toBe(0)
  await page.getByRole('link', { name: 'Tạo công việc bằng AI', exact: true }).click()
  await expect(page.getByText(`Yêu cầu sẽ được gửi đến ${providerName} để tạo bản nháp.`, { exact: false })).toBeVisible()
  const brief = 'Kiểm tra chất lượng phụ đề cho video hướng dẫn tổng hợp.'
  await page.getByLabel('Mô tả yêu cầu (bắt buộc)', { exact: true }).fill(brief)
  await page.getByLabel('Số công việc mong muốn', { exact: true }).fill('2')
  const generated = page.waitForResponse((response) => new URL(response.url()).pathname === scope().apiAi && response.request().method() === 'POST')
  await page.getByRole('button', { name: 'AI tạo đề xuất', exact: true }).click()
  const reply = await generated
  expect(reply.status()).toBe(201)
  expect(reply.request().postDataJSON()).toEqual({ brief, task_count: 2 })
  expect(reply.request().headers()['idempotency-key']).toMatch(/^[\da-f-]{36}$/i)
  const proposal = await reply.json() as { proposal_id: string; mode: string; payload: { tasks: { parent_ref: string | null; proposed_deadline: string | null; estimated_hours: number }[] } }
  expect(proposal).toMatchObject({ mode, provider, model, usage: {
    input_tokens: 150, billable_output_tokens: 75, status: 'provider_reported',
  } })
  await expect(page.getByText(`Đề xuất từ ${providerName} · ${model}.`, { exact: false })).toBeVisible()
  await expect(page.getByText('Chi phí tham chiếu', { exact: false })).toBeVisible()
  expect(proposal.payload.tasks).toHaveLength(2)
  for (const task of proposal.payload.tasks) expect(task).toMatchObject({ parent_ref: null, proposed_deadline: null, estimated_hours: 2 })
  expect(await countTasks(page.request)).toBe(0)
  await expect(page.getByLabel('Tên công việc 1', { exact: true })).toHaveValue('Công việc kiểm thử AI 1')
  await page.getByLabel('Tên công việc 1', { exact: true }).fill('Công việc được duyệt từ bản nháp kiểm thử')
  const description = 'Rà soát phụ đề, đánh dấu những đoạn cần chỉnh và bàn giao bản tổng hợp.'
  await page.getByLabel('Mô tả công việc 1', { exact: true }).fill(description)
  await page.getByLabel('Độ ưu tiên 1', { exact: true }).selectOption('HIGH')
  const deadline = page.getByRole('group', { name: 'Thời hạn 1', exact: true })
  await deadline.getByLabel('Ngày (dd/mm/yyyy)', { exact: true }).fill('17/11/2099')
  await deadline.getByLabel('Giờ (00–23)', { exact: true }).selectOption('18')
  await deadline.getByLabel('Phút (00–59)', { exact: true }).selectOption('30')
  const expectedDeadline = await page.evaluate(() => new Date(2099, 10, 17, 18, 30).getTime())
  const hours = page.getByRole('textbox', { name: 'Số giờ ước tính 1', exact: true })
  await expect(hours).toHaveValue(/^2(?:[,.]00)?$/)
  await hours.fill('3,251')
  await page.getByRole('button', { name: 'Kiểm tra và xác nhận', exact: true }).click()
  await expect(hours).toHaveAttribute('aria-invalid', 'true')
  await expect(hours).toHaveValue('3,251')
  await expect(page.getByRole('dialog', { name: 'Xác nhận tạo công việc', exact: true })).toHaveCount(0)
  await page.getByRole('link', { name: 'Nhập từ 0,01 đến 1.000 giờ, tối đa 2 chữ số thập phân.', exact: true }).click()
  await expect(hours).toBeFocused()
  await hours.fill('3,25')
  await page.getByRole('checkbox', { name: 'Lưu công việc 2 khi xác nhận' }).uncheck()
  for (const size of viewports) {
    await page.setViewportSize(size)
    const trigger = page.getByRole('button', { name: 'Kiểm tra và xác nhận', exact: true })
    await trigger.focus()
    await page.keyboard.press('Enter')
    const dialog = page.getByRole('dialog', { name: 'Xác nhận tạo công việc', exact: true })
    await expect(dialog.getByText('Công việc được duyệt từ bản nháp kiểm thử', { exact: true })).toBeVisible()
    await expect(dialog.getByText('Ước tính: 3,25 giờ', { exact: true })).toBeVisible()
    await expect(dialog.getByText('Công việc kiểm thử AI 2', { exact: true })).toHaveCount(0)
    await verifyViewport(page, 'ai-mvp-generator-confirm')
    await page.keyboard.press('Escape')
    await expect(trigger).toBeFocused()
  }
  expect(await countTasks(page.request)).toBe(0)
  await page.getByRole('button', { name: 'Kiểm tra và xác nhận', exact: true }).click()
  const confirmed = page.waitForResponse((response) => new URL(response.url()).pathname === `${scope().apiAi}${proposal.proposal_id}/confirm/` && response.request().method() === 'POST')
  await page.getByRole('dialog', { name: 'Xác nhận tạo công việc', exact: true }).getByRole('button', { name: 'Xác nhận tạo công việc', exact: true }).click()
  const confirmation = await confirmed
  expect(confirmation.status()).toBe(201)
  expect(confirmation.request().postDataJSON()).toMatchObject({
    payload: { tasks: [{ local_ref: 'item_1', description, priority: 'HIGH', estimated_hours: '3.25' }] },
  })
  const result = await confirmation.json() as { created_tasks: Record<string, string> }
  const taskId = result.created_tasks.item_1
  expect(Object.keys(result.created_tasks)).toEqual(['item_1'])
  const detail = await page.request.get(`${scope().apiTasks}${taskId}/`)
  expect(detail.status()).toBe(200)
  const saved = await detail.json() as { deadline: string }
  expect(saved).toMatchObject({ description, priority: 'HIGH', status: 'PENDING', parent_id: null, active_assignment: null, estimated_hours: '3.25' })
  expect(Date.parse(saved.deadline)).toBe(expectedDeadline)
  const list = await page.request.get(scope().apiTasks)
  expect(list.status()).toBe(200)
  expect(await list.json()).toMatchObject({ count: 1, results: [{ id: taskId, estimated_hours: '3.25' }] })
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Đã tạo công việc', exact: true })).toBeVisible()
  await expect(page.getByText('Đã lưu: 3,25 giờ', { exact: true })).toBeVisible()
  const taskLink = page.getByRole('link', { name: 'Mở công việc 1', exact: true })
  await expect(taskLink).toHaveAttribute('href', `${scope().tasks}/${taskId}`)
  await taskLink.click()
  await expect(page).toHaveURL(`${scope().tasks}/${taskId}`)
  await page.reload()
  await expect(page.getByText('Số giờ ước tính', { exact: true })).toBeVisible()
  await expect(page.getByText('3,25 giờ', { exact: true })).toBeVisible()
})

test('rejects a generated draft and reloads the terminal state without creating Tasks', async ({ page }) => {
  await login(page, 'ai_manager')
  await openTasksFromNavigation(page)
  const before = await countTasks(page.request)
  await page.getByRole('link', { name: 'Tạo công việc bằng AI', exact: true }).click()
  await page.getByLabel('Mô tả yêu cầu (bắt buộc)', { exact: true }).fill('Kiểm tra phụ đề cho video minh họa giả lập.')
  await page.getByLabel('Số công việc mong muốn', { exact: true }).fill('1')
  const generated = page.waitForResponse((response) => new URL(response.url()).pathname === scope().apiAi && response.request().method() === 'POST')
  await page.getByRole('button', { name: 'AI tạo đề xuất', exact: true }).click()
  const reply = await generated
  expect(reply.status()).toBe(201)
  const proposal = await reply.json() as { proposal_id: string }
  await expect(page.getByLabel('Tên công việc 1', { exact: true })).toBeVisible()
  const trigger = page.getByRole('button', { name: 'Loại bỏ đề xuất', exact: true })
  await trigger.focus()
  await trigger.press('Enter')
  const dialog = page.getByRole('dialog', { name: 'Loại bỏ đề xuất', exact: true })
  await expect(dialog).toBeVisible()
  const rejected = page.waitForResponse((response) => new URL(response.url()).pathname === `${scope().apiAi}${proposal.proposal_id}/reject/` && response.request().method() === 'POST')
  await dialog.getByRole('button', { name: 'Xác nhận loại bỏ', exact: true }).press('Enter')
  const rejection = await rejected
  expect(rejection.status()).toBe(200)
  expect(await rejection.json()).toMatchObject({ status: 'REJECTED', payload: null, mode, provider, model })
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Đề xuất đã bị loại bỏ', exact: true })).toBeVisible()
  expect(await countTasks(page.request)).toBe(before)
})

test(`fake ${providerName} analyzes manual feedback, shows exact evidence and keeps edits out of Review`, async ({ page }) => {
  test.setTimeout(120_000)
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await feedbackLogin(page, 'analyzer_manager')
  await feedbackNavigate(page)
  const before = feedbackState() as Record<string, unknown>
  const panel = await feedbackOpen(page)
  await expect(panel.getByText(`được phép chia sẻ với ${providerName}.`, { exact: false })).toBeVisible()
  const feedback = 'Dòng phụ đề đầu tiên chạy quá nhanh.'
  await panel.getByLabel('Nhập phản hồi bổ sung', { exact: true }).fill(feedback)
  const analyze = panel.getByRole('button', { name: 'Phân tích bằng AI', exact: true })
  await expect(analyze).toBeEnabled()
  await analyze.focus()
  await expect(analyze).toBeFocused()
  const analyzed = page.waitForResponse((response) => new URL(response.url()).pathname === feedbackScope().analyze && response.request().method() === 'POST', { timeout: 30_000 })
  await analyze.press('Enter')
  const response = await analyzed
  expect(response.status()).toBe(200)
  expect(response.request().postDataJSON()).toEqual({ sources: [], feedback_text: feedback })
  expect(response.request().headers()['idempotency-key']).toMatch(/^[\da-f-]{36}$/i)
  expect(await response.json()).toMatchObject({ mode, provider, model, usage: {
    input_tokens: 150, billable_output_tokens: 75, status: 'provider_reported',
  } })
  await expect(panel.getByRole('heading', { name: 'Kết quả phân tích phản hồi' })).toBeFocused()
  await expect(panel.getByText('Tóm tắt kiểm thử AI', { exact: true })).toBeVisible()
  await expect(panel.locator('blockquote')).toHaveText(feedback)
  await expect(panel.getByText(`${providerName} · ${model}.`, { exact: false })).toBeVisible()
  const action = panel.getByLabel('Gợi ý 1', { exact: true })
  await action.fill('Điều chỉnh tốc độ phụ đề sau khi xem lại.')
  for (const size of viewports) {
    await page.setViewportSize(size)
    await verifyViewport(page, 'ai-mvp-feedback-result')
  }
  await panel.getByRole('button', { name: 'Bỏ kết quả', exact: true }).click()
  await expect(analyze).toBeFocused()
  const after = feedbackState() as Record<string, unknown>
  for (const key of Object.keys(before).filter((key) => !key.startsWith('ai.'))) expect(after[key]).toEqual(before[key])
})

test(`fake ${providerName} transfers edited feedback into a TaskComment only after the user sends it`, async ({ page, context }) => {
  await context.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: 'http://127.0.0.1:5173' })
  await page.setViewportSize({ width: 375, height: 812 })
  await feedbackLogin(page, 'analyzer_manager')
  await page.getByRole('button', { name: 'Mở điều hướng', exact: true }).press('Enter')
  await expect(page.getByRole('dialog', { name: 'Điều hướng', exact: true })).toBeVisible()
  await feedbackNavigate(page)
  const panel = await feedbackOpen(page)
  const discussion = page.getByRole('region', { name: 'Thảo luận', exact: true })
  const composer = discussion.getByRole('textbox', { name: 'Nội dung bình luận', exact: true })
  const commentPath = `${feedbackScope().apiTask}comments/`
  const posts: string[] = []
  page.on('request', (request) => {
    if (new URL(request.url()).pathname === commentPath && request.method() === 'POST') posts.push(request.url())
  })
  const existing = 'Ghi chú của quản lý trước khi xem gợi ý.'
  await composer.fill(existing)
  await panel.getByRole('checkbox', { name: 'Chọn Đánh giá bản nộp 1', exact: true }).check()
  await panel.getByRole('button', { name: 'Phân tích bằng AI', exact: true }).click()
  await expect(panel.locator('blockquote')).toHaveText('ANALYZER_SYNTHETIC_REVIEW: kiểm tra phụ đề trong ví dụ giả lập.')
  const edited = 'Đo lại thời điểm xuất hiện của phụ đề và gửi bản đối chiếu.'
  await panel.getByLabel('Gợi ý 1', { exact: true }).fill(edited)
  await panel.getByRole('button', { name: 'Sao chép gợi ý chỉnh sửa', exact: true }).click()
  await expect(panel.getByText('Đã sao chép gợi ý chỉnh sửa.', { exact: true })).toBeVisible()
  expect(await page.evaluate(() => navigator.clipboard.readText())).toContain(edited)

  const before = feedbackState() as Record<string, { count: number; sha256: string }>
  await panel.getByRole('button', { name: 'Đưa gợi ý vào bình luận', exact: true }).press('Enter')
  await expect(composer).toBeFocused()
  const transferred = await composer.inputValue()
  expect(transferred.startsWith(existing)).toBe(true)
  expect(transferred).toContain(edited)
  expect(posts).toHaveLength(0)
  expect(feedbackState()).toEqual(before)
  await verifyViewport(page, 'ai-mvp-feedback-comment-draft')

  const finalComment = `${transferred}\nKiểm tra lại trước khi chuyển cho đội dựng.`
  await composer.fill(finalComment)
  const sent = page.waitForResponse((response) => new URL(response.url()).pathname === commentPath && response.request().method() === 'POST')
  await discussion.getByRole('button', { name: 'Gửi bình luận', exact: true }).dblclick()
  const response = await sent
  expect(response.status()).toBe(201)
  expect(response.request().headers()['x-csrftoken']).toBeTruthy()
  expect(response.request().postDataJSON()).toEqual({ content: finalComment })
  const comment = await response.json() as { id: string }
  await expect(composer).toHaveValue('')
  expect(posts).toHaveLength(1)
  const readback = await page.request.get(`${commentPath}${comment.id}/`)
  expect(readback.status()).toBe(200)
  expect(await readback.json()).toMatchObject({ task_id: feedbackScope().task, content: finalComment, is_deleted: false, can_edit: true })
  const after = feedbackState() as typeof before
  for (const label of ['tasks.TaskComment', 'audit.AuditLog', 'notifications.Notification']) {
    const prior = before[label]
    const saved = after[label]
    if (!prior || !saved) throw new Error(`Missing isolated snapshot ${label}`)
    expect(saved.count).toBe(prior.count + 1)
  }
  for (const label of Object.keys(before).filter((label) => !['tasks.TaskComment', 'audit.AuditLog', 'notifications.Notification'].includes(label))) {
    expect(after[label], label).toEqual(before[label])
  }
  await page.reload()
  await expect(discussion.getByText(finalComment, { exact: true })).toBeVisible()
})
