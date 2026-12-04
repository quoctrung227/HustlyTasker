import { join } from 'node:path'
import AxeBuilder from '@axe-core/playwright'
import { expect, test } from '@playwright/test'
import { countTasks, login, openTasksFromNavigation, required, scope } from './ai-helpers'

// The owned launcher uses real Django/PostgreSQL and substitutes the decoder and
// provider transports; these bytes are a synthetic marker for that fake decoder.
const file = { name: 'video-mau.mp4', mimeType: 'video/mp4', buffer: Buffer.from('synthetic-video-decoder-marker') }
const partialFile = { name: 'video-ba-khung.mp4', mimeType: 'video/mp4', buffer: Buffer.from('synthetic-video-partial-replay') }
const noEvidenceFile = { name: 'video-thieu-bang-chung.mp4', mimeType: 'video/mp4', buffer: Buffer.from('synthetic-video-no-evidence') }
const viewports = [{ width: 375, height: 812 }, { width: 768, height: 1024 },
  { width: 1440, height: 1000 }, { width: 812, height: 375 }]

test('uploads with consent, selects grounded draft inputs and confirms one edited flat task', async ({ page }) => {
  test.setTimeout(120_000)
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await login(page, 'ai_manager')
  await openTasksFromNavigation(page)
  const before = await countTasks(page.request)
  const analysisPath = scope().apiAi.replace('task-proposals/', 'video-analyses/')
  await page.getByRole('link', { name: 'Tạo công việc bằng AI', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Dùng video mẫu', exact: true })).toBeEnabled()
  await page.getByRole('button', { name: 'Dùng mô tả văn bản', exact: true }).click()
  await expect(page.getByLabel('Mô tả yêu cầu (bắt buộc)', { exact: true })).toBeVisible()
  await page.getByRole('button', { name: 'Dùng video mẫu', exact: true }).click()
  const availability = await page.request.fetch(analysisPath, { method: 'OPTIONS' })
  expect(availability.status()).toBe(200)
  expect(await availability.json()).toMatchObject({ video_analysis: { max_frames: 3, max_frames_per_upload: 1 } })
  const upload = page.getByRole('button', { name: 'Phân tích video bằng AI', exact: true })
  await expect(upload).toHaveAccessibleDescription(/Hạn mức hiện tại cho phép tối đa 1 khung hình mỗi lần tải lên/)
  await page.getByLabel('Tệp video mẫu', { exact: true }).setInputFiles({ name: 'ghi-chu.txt', mimeType: 'text/plain', buffer: Buffer.from('synthetic') })
  await expect(page.getByText('Không đọc được video. Hãy kiểm tra định dạng, chất lượng tệp và codec.', { exact: true })).toBeVisible()
  await expect(page.getByText('ghi-chu.txt', { exact: true })).toHaveCount(0)
  const dropped = await page.evaluateHandle(({ name, mimeType, marker }) => {
    const transfer = new DataTransfer()
    transfer.items.add(new File([marker], name, { type: mimeType }))
    return transfer
  }, { name: file.name, mimeType: file.mimeType, marker: file.buffer.toString() })
  await page.locator('.ai-video-drop').dispatchEvent('drop', { dataTransfer: dropped })
  await dropped.dispose()
  await expect(page.getByText(file.name, { exact: true })).toBeVisible()
  await expect(page.getByLabel('Xem trước video mẫu', { exact: true })).toHaveAttribute('src', /^blob:/)
  await expect(upload).toBeDisabled()
  await page.getByRole('checkbox', { name: /Tôi có quyền chia sẻ/ }).check()
  const uploaded = page.waitForResponse((response) => new URL(response.url()).pathname === analysisPath && response.request().method() === 'POST')
  await upload.focus()
  await upload.press('Enter')
  const response = await uploaded
  expect(response.status()).toBe(201)
  const headers = response.request().headers()
  expect(headers['content-type']).toMatch(/^multipart\/form-data; boundary=/)
  expect(Boolean(headers['x-csrftoken'])).toBe(true)
  expect(headers['idempotency-key']).toMatch(/^[\da-f-]{36}$/i)
  const result = await response.json() as { id: string; status: string; frames: { id: string; timestamp_ms: number }[]; observations: unknown[] }
  expect(result).toMatchObject({ status: 'SUCCEEDED', frames: [{ id: 'F1', timestamp_ms: 1250 }] })
  expect(result.observations).toContainEqual(expect.objectContaining({ frame_ids: ['F1'], description: 'Logo nằm góc phải.' }))
  await expect(page.getByRole('heading', { name: 'Kết quả phân tích video mẫu', exact: true })).toBeFocused()
  expect(await countTasks(page.request)).toBe(before)
  await expect(page).toHaveURL(new RegExp(`[?&]analysis=${result.id}`))

  const restored = page.waitForResponse((reply) => new URL(reply.url()).pathname === `${analysisPath}${result.id}/` && reply.request().method() === 'GET')
  await page.reload()
  expect((await restored).status()).toBe(200)
  const analysis = page.getByRole('form', { name: 'Rà soát kết quả phân tích video' })
  await expect(analysis.getByText('Đã phân tích 1 khung hình.', { exact: true })).toBeVisible()
  await expect(analysis.getByText('F1 · 00:01,250', { exact: true })).toBeVisible()
  const observed = analysis.getByRole('region', { name: 'Quan sát từ video mẫu', exact: true })
  const suggestions = analysis.getByRole('region', { name: 'Gợi ý kỹ thuật dựng', exact: true })
  const verify = analysis.getByRole('region', { name: 'Nội dung cần xác minh', exact: true })
  const include = observed.getByRole('checkbox', { name: 'Dùng quan sát 1 cho bản nháp', exact: true })
  const approve = suggestions.getByRole('checkbox', { name: 'Chấp thuận gợi ý 2 làm yêu cầu', exact: true })
  await expect(include).toBeChecked()
  await expect(approve).not.toBeChecked()
  await expect(verify.getByText('Nền đang chuyển động dọc.', { exact: true })).toBeVisible()
  await expect(verify.getByRole('checkbox')).toHaveCount(0)
  await expect(approve).toHaveAccessibleDescription(/Có thể thêm gạch nhấn vàng.*F1/)
  await include.uncheck()
  await expect(analysis.getByRole('button', { name: 'Tạo bản nháp công việc', exact: true })).toBeDisabled()
  await approve.focus()
  await approve.press('Space')
  await expect(approve).toBeChecked()
  await expect(analysis.getByRole('button', { name: 'Tạo bản nháp công việc', exact: true })).toBeDisabled()
  await include.check()
  for (const size of viewports) {
    await page.setViewportSize(size)
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
    const audit = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze()
    expect(audit.violations.map((item) => ({ id: item.id, targets: item.nodes.map((node) => node.target) }))).toEqual([])
  }
  await page.screenshot({ path: join(required('HT_FRONTEND_SCREENSHOT_DIR'), 'video-analysis-review.png'), fullPage: true })

  const requirements = 'Dùng nền trung tính và giữ khoảng cách với mép khung.'
  const manager = analysis.getByRole('region', { name: 'Yêu cầu bổ sung của quản lý', exact: true })
  await manager.getByLabel('Nội dung yêu cầu', { exact: true }).fill(requirements)
  await analysis.getByLabel('Số công việc mong muốn', { exact: true }).fill('1')
  const proposed = page.waitForResponse((reply) => new URL(reply.url()).pathname === `${analysisPath}${result.id}/propose/` && reply.request().method() === 'POST')
  await analysis.getByRole('button', { name: 'Tạo bản nháp công việc', exact: true }).click()
  const proposalResponse = await proposed
  expect(proposalResponse.status()).toBe(201)
  expect(proposalResponse.request().postDataJSON()).toEqual({
    observations: [expect.objectContaining({ certainty: 'OBSERVED', frame_ids: ['F1'], description: 'Logo nằm góc phải.' })],
    approved_suggestions: [1], requirements, task_count: 1,
  })
  const proposal = await proposalResponse.json() as { proposal_id: string; payload: { tasks: { parent_ref: string | null }[] } }
  expect(proposal.payload.tasks).toHaveLength(1)
  expect(proposal.payload.tasks[0]?.parent_ref).toBeNull()
  await expect(page.getByLabel('Tên công việc 1', { exact: true })).toHaveValue('Công việc kiểm thử video 1')
  expect(await countTasks(page.request)).toBe(before)

  await page.getByRole('textbox', { name: 'Số giờ ước tính 1', exact: true }).fill('3,25')
  await page.getByRole('button', { name: 'Kiểm tra và xác nhận', exact: true }).click()
  const confirmed = page.waitForResponse((reply) => new URL(reply.url()).pathname === `${scope().apiAi}${proposal.proposal_id}/confirm/` && reply.request().method() === 'POST')
  await page.getByRole('dialog', { name: 'Xác nhận tạo công việc', exact: true }).getByRole('button', { name: 'Xác nhận tạo công việc', exact: true }).click()
  const confirmation = await confirmed
  expect(confirmation.status()).toBe(201)
  const saved = await confirmation.json() as { created_tasks: Record<string, string> }
  expect(await countTasks(page.request)).toBe(before + 1)
  const task = await page.request.get(`${scope().apiTasks}${saved.created_tasks.item_1}/`)
  expect(task.status()).toBe(200)
  expect(await task.json()).toMatchObject({ estimated_hours: '3.25', parent_id: null, active_assignment: null, status: 'PENDING' })
})

test('continues past the recorded empty first frame and requires partial acceptance before an edited task', async ({ page }) => {
  test.setTimeout(65_000)
  page.setDefaultTimeout(12_000)
  const actor = 'ai_recovery'
  const { apiAi, apiTasks } = scope(actor)
  const analysisPath = apiAi.replace('task-proposals/', 'video-analyses/')
  const sent: string[] = []
  page.on('request', (request) => {
    const path = new URL(request.url()).pathname
    if (request.method() === 'POST' && path.startsWith(analysisPath)) sent.push(path)
  })

  await login(page, actor)
  await openTasksFromNavigation(page, actor)
  const before = await countTasks(page.request, actor)
  await page.setViewportSize({ width: 375, height: 812 })
  await page.getByRole('link', { name: 'Tạo công việc bằng AI', exact: true }).click()
  await page.getByRole('button', { name: 'Dùng video mẫu', exact: true }).click()
  await page.getByLabel('Tệp video mẫu', { exact: true }).setInputFiles(partialFile)
  await page.getByRole('checkbox', { name: /Tôi có quyền chia sẻ/ }).check()
  const uploaded = page.waitForResponse((reply) => new URL(reply.url()).pathname === analysisPath && reply.request().method() === 'POST')
  await page.getByRole('button', { name: 'Phân tích video bằng AI', exact: true }).click()
  const response = await uploaded
  expect(response.status()).toBe(201)
  const result = await response.json() as { id: string; status: string }
  expect(result).toMatchObject({
    status: 'PARTIAL', frames: [{ id: 'F2', timestamp_ms: 3000 }, { id: 'F3', timestamp_ms: 4800 }],
    partial: { expected_frames: 3, frame_warnings: [{ id: 'F2', timestamp_ms: 3000, error_code: 'INVALID_OBSERVATION_DESCRIPTION' }] },
    no_evidence_frames: [{ id: 'F1', timestamp_ms: 0 }],
  })
  await expect(page).toHaveURL(new RegExp(`[?&]analysis=${result.id}`))
  const recovered = page.waitForResponse((reply) => new URL(reply.url()).pathname === `${analysisPath}${result.id}/` && reply.request().method() === 'GET')
  await page.reload()
  expect(await (await recovered).json()).toEqual(result)
  const analysis = page.getByRole('form', { name: 'Rà soát kết quả phân tích video' })
  await expect(analysis.getByText('Kết quả phân tích một phần', { exact: true })).toBeVisible()
  await expect(analysis.getByText('Có nhận xét từ 2/3 khung hình.', { exact: true })).toBeVisible()
  await expect(analysis.getByText(/Khung F1.*00:00,000.*không có quan sát/)).toBeVisible()
  await expect(analysis.getByText(/Khung F2.*00:03,000.*thiếu mô tả đã được loại bỏ/)).toBeVisible()
  const observed = analysis.getByRole('region', { name: 'Quan sát từ video mẫu', exact: true })
  const verify = analysis.getByRole('region', { name: 'Nội dung cần xác minh', exact: true })
  await expect(observed.getByText('Hình vuông viền ngọc lam bên phải.', { exact: true })).toBeVisible()
  await expect(verify.getByText(/Nội dung chữ chính gồm .*BA BƯỚC/)).toBeVisible()
  await expect(verify.getByRole('checkbox')).toHaveCount(0)
  const acceptPartial = analysis.getByRole('checkbox', { name: 'Tôi chấp nhận dùng kết quả phân tích một phần để tạo bản nháp.', exact: true })
  const propose = analysis.getByRole('button', { name: 'Tạo bản nháp công việc', exact: true })
  const manager = analysis.getByRole('region', { name: 'Yêu cầu bổ sung của quản lý', exact: true })
  const requirements = 'Giữ khoảng cách với mép khung.'
  await manager.getByLabel('Nội dung yêu cầu', { exact: true }).fill(requirements)
  await analysis.getByLabel('Số công việc mong muốn', { exact: true }).fill('1')
  await expect(acceptPartial).not.toBeChecked()
  await expect(propose).toBeDisabled()
  expect(sent).toEqual([analysisPath])
  expect(await countTasks(page.request, actor)).toBe(before)

  await acceptPartial.focus()
  await acceptPartial.press('Space')
  await expect(acceptPartial).toBeChecked()
  const selectable = observed.getByRole('checkbox')
  for (const box of await selectable.all()) await box.uncheck()
  await expect(propose).toBeDisabled()
  await expect(analysis.getByRole('button', { name: 'Tạo công việc từ mô tả', exact: true })).toBeVisible()
  await observed.getByRole('checkbox').check()
  await expect(propose).toBeEnabled()
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
  const audit = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze()
  expect(audit.violations.map((item) => ({ id: item.id, targets: item.nodes.map((node) => node.target) }))).toEqual([])
  await page.screenshot({ path: join(required('HT_FRONTEND_SCREENSHOT_DIR'), 'video-analysis-partial.png'), fullPage: true })

  const proposalPath = `${analysisPath}${result.id}/propose/`
  const proposed = page.waitForResponse((reply) => new URL(reply.url()).pathname === proposalPath && reply.request().method() === 'POST')
  await propose.click()
  const proposalResponse = await proposed
  expect(proposalResponse.status()).toBe(201)
  expect(proposalResponse.request().postDataJSON()).toEqual({
    observations: [expect.objectContaining({ certainty: 'OBSERVED', frame_ids: ['F3'], description: 'Hình vuông viền ngọc lam bên phải.' })],
    requirements, task_count: 1, accept_partial: true,
  })
  expect(sent).toEqual([analysisPath, proposalPath])
  const proposal = await proposalResponse.json() as { proposal_id: string }
  expect(await countTasks(page.request, actor)).toBe(before)
  await page.getByRole('textbox', { name: 'Số giờ ước tính 1', exact: true }).fill('3,25')
  await page.getByRole('button', { name: 'Kiểm tra và xác nhận', exact: true }).click()
  const confirmPath = `${apiAi}${proposal.proposal_id}/confirm/`
  const confirmed = page.waitForResponse((reply) => new URL(reply.url()).pathname === confirmPath && reply.request().method() === 'POST')
  await page.getByRole('dialog', { name: 'Xác nhận tạo công việc', exact: true }).getByRole('button', { name: 'Xác nhận tạo công việc', exact: true }).click()
  const confirmation = await confirmed
  expect(confirmation.status()).toBe(201)
  const saved = await confirmation.json() as { created_tasks: Record<string, string> }
  const original = confirmation.request()
  const originalHeaders = original.headers()
  const token = originalHeaders['x-csrftoken']
  const replayKey = originalHeaders['idempotency-key']
  if (!token || !replayKey) throw new Error('Expected replay headers on the original scoped request.')
  const replay = await page.request.post(confirmPath, { data: original.postDataJSON(), headers: {
    'x-csrftoken': token, 'idempotency-key': replayKey,
  } })
  expect(replay.status()).toBe(200)
  expect(await replay.json()).toEqual(saved)
  expect(await countTasks(page.request, actor)).toBe(before + 1)
  const task = await page.request.get(`${apiTasks}${saved.created_tasks.item_1}/`)
  expect(task.status()).toBe(200)
  expect(await task.json()).toMatchObject({ estimated_hours: '3.25', parent_id: null, active_assignment: null, status: 'PENDING',
    description: expect.stringMatching(/Tiêu chí hoàn thành[\s\S]*Hình vuông viền ngọc lam/) })
})

test('shows a completed upload with no evidence and offers the text workflow without dispatching synthesis', async ({ page }) => {
  await login(page, 'ai_manager')
  await openTasksFromNavigation(page)
  const before = await countTasks(page.request)
  const analysisPath = scope().apiAi.replace('task-proposals/', 'video-analyses/')
  const mutations: string[] = []
  page.on('request', (request) => {
    if (request.method() === 'POST' && new URL(request.url()).pathname.startsWith(analysisPath)) mutations.push(new URL(request.url()).pathname)
  })
  await page.getByRole('link', { name: 'Tạo công việc bằng AI', exact: true }).click()
  await page.getByRole('button', { name: 'Dùng video mẫu', exact: true }).click()
  await page.getByLabel('Tệp video mẫu', { exact: true }).setInputFiles(noEvidenceFile)
  await page.getByRole('checkbox', { name: /Tôi có quyền chia sẻ/ }).check()
  const uploaded = page.waitForResponse((reply) => new URL(reply.url()).pathname === analysisPath && reply.request().method() === 'POST')
  await page.getByRole('button', { name: 'Phân tích video bằng AI', exact: true }).click()
  const response = await uploaded
  expect(response.status()).toBe(201)
  expect(await response.json()).toMatchObject({
    status: 'NO_EVIDENCE', frames: [], observations: [], error_code: null,
    no_evidence_frames: [{ id: 'F1', timestamp_ms: 0 }], partial: { expected_frames: 1 },
  })
  await expect(page.getByText('Không đủ bằng chứng từ video', { exact: true })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Tạo bản nháp công việc', exact: true })).toHaveCount(0)
  await page.getByRole('button', { name: 'Tạo công việc từ mô tả', exact: true }).click()
  await expect(page.getByLabel('Mô tả yêu cầu (bắt buộc)', { exact: true })).toBeVisible()
  expect(mutations).toEqual([analysisPath])
  expect(await countTasks(page.request)).toBe(before)
  await page.getByRole('button', { name: 'Dùng video mẫu', exact: true }).click()
  await page.getByRole('button', { name: 'Tạo công việc thủ công' }).click()
  const manual = page.getByRole('dialog', { name: 'Tạo công việc thủ công' })
  await expect(manual.getByLabel('Mô tả', { exact: true })).toHaveValue('Không sử dụng bằng chứng video.')
  await manual.getByLabel('Tên công việc', { exact: true }).fill('Intro dựng thủ công')
  await manual.getByLabel('Mô tả', { exact: true }).fill('Dựng intro theo brief quản lý.')
  const saved = page.waitForResponse(reply => reply.request().method() === 'POST' && new URL(reply.url()).pathname.endsWith('/tasks/'))
  await manual.getByRole('button', { name: 'Tạo công việc', exact: true }).click()
  expect((await saved).status()).toBe(201)
  await expect(page.getByRole('heading', { name: 'Intro dựng thủ công' }).first()).toBeVisible()
  expect(await countTasks(page.request)).toBe(before + 1)
  expect(mutations).toEqual([analysisPath])
})
