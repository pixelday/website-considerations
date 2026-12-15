# Testing

The core tasks that show the site does its job, quality assurance and the upkeep of the code.

## Principles

- Browser emulation, automation and [accessibility scanners](https://www.w3.org/WAI/test-evaluate/) do not replace real-device and human evaluation
- All code is valid and standards-compliant
- Views are data-centric, so content can be managed without breaking them
- Code is modular. Repeated assets (e.g. icons) are generated from a single source of truth

## Core tasks

- <a id="task-001"></a>**TASK-001** Each top task from [Project](project.md) has an entry point, an expected result and a proof
  - Recommended
  - Verify (records): the written list

- <a id="task-002"></a>**TASK-002** Each task completes on a phone and by keyboard alone, starting from a page other than the home page
  - Required
  - Verify (runtime): each task run by hand, once on a phone and once by keyboard

- <a id="task-003"></a>**TASK-003** A representative visitor can find and understand the answer they came for
  - Recommended
  - Verify (runtime): an observed test

- <a id="task-004"></a>**TASK-004** The same tasks pass on the live site with test data and again on a schedule
  - Recommended
  - Verify (live, records): the tasks run on the live site, and the date of the last scheduled run

## Quality assurance

- <a id="qa-001"></a>**QA-001** A browser/device matrix and an assistive-technology matrix are defined and tested
  - Recommended
  - Verify (records): the two matrices, with the result for each cell. Where visitors arrive from social or messaging apps, the matrix includes an in-app browser, with sign-in and checkout tried there

- <a id="qa-002"></a>**QA-002** Each core task is varied along the dimensions that break it, and the sample tested is recorded. Role: signed out, each permission level, a second account. State: first use, empty, error, retry, expired session. Data: missing, longest, malformed, duplicate. Environment: small screen, assistive technology, slow or lost network. Time: time zones, a daylight-saving change, two people editing at once. Lifecycle: create, change, export, delete
  - Recommended
  - Verify (records): the recorded sample for each task

- <a id="qa-003"></a>**QA-003** Top tasks are tested with real users, including people who use assistive technology, and the findings are acted on
  - Recommended
  - Verify (records): the sessions held, the findings and what changed

- <a id="qa-004"></a>**QA-004** Repeatable checks cover HTML, links, accessibility and performance. They run before release, in continuous integration (CI) where available, and manual checks are recorded for the rest
  - Recommended
  - Verify (source, records): the last run of each check, for example Nu Html Checker, lychee, axe and Lighthouse

- <a id="qa-005"></a>**QA-005** Repeatable checks cover visual regressions
  - Recommended
  - Verify (source, records): the reviewed baselines and the last comparison run

- <a id="qa-006"></a>**QA-006** Where automation is worthwhile, critical browser journeys are automated with a suitable open-source runner, such as [Playwright](https://playwright.dev/docs/ci-intro), [Cypress](https://docs.cypress.io/app/continuous-integration/overview) or [Selenium](https://www.selenium.dev/documentation/). Hosted services such as [BrowserStack](https://www.browserstack.com/docs/automate/playwright) can extend browser/device coverage. The choice follows support needs, cost and maintenance effort
  - Recommended
  - Verify (source): the automated journeys and their last run

- <a id="qa-007"></a>**QA-007** Tests use isolated test data, reliable assertions and reviewed visual baselines. Failure evidence is retained, secrets in traces are protected and flaky tests are fixed
  - Recommended
  - Verify (source, records): the test data setup, and the handling of the last failed and the last flaky test

- <a id="qa-008"></a>**QA-008** Bugs are tracked, triaged and fixed
  - Recommended
  - Verify (records): the tracker, with the open bugs and their priorities

- <a id="qa-009"></a>**QA-009** DevTools Issues panel is clear on core pages, or each issue is recorded
  - Recommended
  - Verify (runtime): the Issues panel on each core page

## Maintainability and scalability

- <a id="code-001"></a>**CODE-001** The architecture is no more complex than the problem needs, fits expected load and has a known path to 10 times that
  - Recommended
  - Verify (records): the architecture decision, with the expected load and the path to ten times it

- <a id="code-002"></a>**CODE-002** Linting, formatting and type checking are enforced
  - Recommended
  - Verify (source): the configuration, and the step that fails a change that breaks it

- <a id="code-003"></a>**CODE-003** Changes are recoverable through version control or platform history
  - Required
  - Verify (source, records): an earlier version of a page or file restored

- <a id="code-004"></a>**CODE-004** Protected branches and code review are used where the workflow warrants them
  - Recommended
  - Verify (records): the branch settings of the repository

- <a id="code-005"></a>**CODE-005** Builds are reproducible (lockfiles, pinned runtime versions)
  - Recommended
  - Verify (source): the lockfile and the pinned runtime version, and a clean build that matches

- <a id="code-006"></a>**CODE-006** Dependencies are updated on a schedule
  - Recommended
  - Verify (records): the schedule, and the date of the last update

## Related

- [CLNT-003](client-performance.md#clnt-003) holds core content without JavaScript, and [CLNT-006](client-performance.md#clnt-006) holds third-party failure
- [FORM-010](forms-email.md#form-010), [FORM-013](forms-email.md#form-013), [FORM-008](forms-email.md#form-008) and [FORM-015](forms-email.md#form-015) hold the form tests: delivery, retry, oversized payloads and automatic replies. [SEC-012](security.md#sec-012) holds throttling
- [MAIL-011](forms-email.md#mail-011) holds email action links that survive an automated fetch
- [CONT-001](content-design.md#cont-001) holds proofreading, and [A11Y-003](accessibility.md#a11y-003) and [A11Y-004](accessibility.md#a11y-004) the automated scan and the screen-reader tests
- [Launch and operations](launch-operate.md) holds the schedule on which [TASK-004](#task-004) runs again
- Evidence for these checks: [Evidence: topic modules, part 2](../reference/evidence-topics-2.md#testing)
