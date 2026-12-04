# Dashboard layout width — 2026-12-03

The shared main container previously limited the Dashboard to a 1360 px box
including gutters. Only the Dashboard now uses a 1680 px maximum. The shared
page gutters, vertical spacing, compact banner and section order are preserved.
The organizations and indicators use equal-width cards. The attention and
activity panels also use equal columns on desktop. All three grids use a 16 px
horizontal gap from 1200 px.

The panels stack at 1050 px and below. Below 640 px, organizations stack and the
four indicators use a two-by-two grid. UI/UX Pro Max's focused layout search
informed the bounded width and reflow. The React stack guidance supports leaving
viewport decisions in CSS without introducing layout state.

## Files

- `frontend/src/pages/overview.css` scopes the new width and grid sizing to Dashboard.
- `frontend/e2e/dashboard.spec.ts` measures width, row wrapping, equal columns,
  vertical fit and the shared width on the Profile detail route. The existing
  Manager and Editor flows still exercise access and Task Start.
- `documentation/design-system/hustlytasker/MASTER.md`, `HANDOVER.md` and
  `PROGRESS.md` record the layout rule and its verification.

## Verification

| Check | Command | Result |
| --- | --- | --- |
| Dashboard and Profile onboarding | `npm.cmd run test -- src/pages/overview.test.tsx src/pages/profile-create.test.tsx` | PASS 26/26, exit 0 |
| Lint | `npm.cmd run lint` | PASS, exit 0 |
| TypeScript and Vite build | `npm.cmd run build` | PASS, exit 0. Vite reported its existing 500 kB chunk-size advisory. |
| Dashboard browser suite | `./scripts/test-frontend-integration.ps1 -Suite dashboard -BackendPort 8010` | PASS 2/2, exit 0. The Playwright server used a temporary loopback port of 5178. |
| Git whitespace | `git diff --check` | PASS, exit 0 |

At 1920 px and 100% zoom, usable Dashboard width grew from 1288 px to 1593 px
(+305 px). Each of the lower panels measured 788.5 px. The entire page fit at
1920×1080 and 1920×960, with the panels ending at about 804 px for Manager and
800 px for Editor. At 1440×900 the primary content still fit within the viewport,
and reaching the footer required up to 15 px of scrolling in the fixtures.
At 768×1024, 844×390, 375×812 and 390×844, the browser verified reflow and no
horizontal scrolling. Axe found zero violations in the tested WCAG A/AA checks
at 1920×1080 and 390×844 for both roles.

Browser run `8b0cf49d8e1c4dd69bfe7cb45dc3b51f` confirmed cleanup of the owned
database, containers and networks. Both desktop and mobile screenshots for
Manager and Editor are under the Git-ignored directory
`.local_backups/HT-DASHBOARD/screenshots/8b0cf49d8e1c4dd69bfe7cb45dc3b51f/`.

The change is frontend layout only. Browser testing uses the existing isolated
fixture launcher with its own PostgreSQL and loopback ports. The earlier
Dashboard backend and Analytics test results remain historical. Owner visual
review is the remaining checkpoint.
