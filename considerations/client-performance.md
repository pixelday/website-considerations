# Client and performance

How the site behaves across devices, browsers and connections, how fast it loads and what it costs to load.

## Principles

- The site is agnostic to device, input method (touch, mouse, keyboard, voice) and browser, including the in-app browsers of social and messaging apps
- Images, fonts and media are optimized, responsive and served in modern formats

## Client agnosticism and resilience

- <a id="clnt-001"></a>**CLNT-001** The site is responsive and adapts to any screen size, orientation and zoom level
  - Required
  - Verify (runtime): each template at 320 CSS px, on a tablet and on a wide screen, in both orientations and at 200% zoom

- <a id="clnt-002"></a>**CLNT-002** A written browser support policy exists before build starts (e.g. [Baseline](https://web.dev/baseline) Widely available plus named exceptions)
  - Recommended
  - Verify (records): the policy, dated before the build, and the test matrix that follows from it

- <a id="clnt-003"></a>**CLNT-003** [Progressive enhancement](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement): core content works without JavaScript where feasible, and enhancements are feature-detected. Tasks that require JavaScript have a clear capability message and an accessible alternative where needed
  - Recommended
  - Verify (runtime): disable JavaScript and test the intended fallback

- <a id="clnt-004"></a>**CLNT-004** The site degrades gracefully on older browsers and on slow, flaky or offline connections
  - Recommended
  - Verify (runtime): the oldest browser in the support policy, then a throttled and an interrupted connection

- <a id="clnt-005"></a>**CLNT-005** Where the site accepts changes offline, they are queued, shown as pending and sent in order when the connection returns. A conflict with newer data on the server is shown to the user, not resolved silently
  - Recommended when `pwa`
  - Verify (runtime): a change made offline and then synchronized, and the same record changed on two devices

- <a id="clnt-006"></a>**CLNT-006** Third-party failure leaves unrelated content usable, preserves recoverable input and gives dependent tasks a recovery path
  - Recommended when `third-party`
  - Verify (runtime, records): block each dependency and test, then run the core tasks with a common content blocker on. The uptime record of each integration

- <a id="clnt-007"></a>**CLNT-007** A script error in one component does not blank the page: the failure is contained, reported and offers a way to recover
  - Recommended
  - Verify (runtime): an error forced in one component, with the rest of the page still usable

- <a id="clnt-008"></a>**CLNT-008** In views that update from requests, a response that arrives late cannot overwrite newer input or newer results. A change shown before the server confirms it is rolled back, and the user is told, when the request fails
  - Recommended
  - Verify (runtime): two requests answered out of order under network throttling, and a save forced to fail

- <a id="clnt-009"></a>**CLNT-009** Features the browser brings keep working: page translation, reader mode, find-in-page, password managers and autofill. Text that must stay verbatim, such as code and product names, carries `translate="no"`
  - Recommended
  - Verify (runtime): each feature tried on a content page and on a form

- <a id="clnt-010"></a>**CLNT-010** User preferences are respected through media queries: reduced motion and `forced-colors`
  - Required
  - Verify (runtime): each preference emulated in DevTools → Rendering, with every task still possible

- <a id="clnt-011"></a>**CLNT-011** User preferences (color scheme, contrast) and device capabilities (`hover`, `pointer`) are respected through media queries, plus `print` where pages are likely to be printed
  - Recommended
  - Verify (runtime): each preference emulated in DevTools → Rendering, and a print preview

- <a id="clnt-012"></a>**CLNT-012** Reduced transparency (`prefers-reduced-transparency`) is respected. Chromium supports it, and Firefox only [behind a preference](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Experimental_features), so it is [not Baseline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-transparency). A browser without it does not match the query
  - Recommended
  - Verify (runtime): the preference emulated in a Chromium browser

- <a id="clnt-013"></a>**CLNT-013** A reduced-data preference is honored where the browser sends one ([`Save-Data`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data))
  - Recommended
  - Verify (live, runtime): the weight and the number of requests of a page loaded with and without `Save-Data: on`

- <a id="clnt-014"></a>**CLNT-014** Logical properties, container queries, `clamp()`, `dvh`/`svh`, safe-area insets, `@supports`, per support policy
  - Recommended
  - Verify (source): the stylesheets, against the browser support policy

## Performance targets

- <a id="perf-001"></a>**PERF-001** The targets are the [Core Web Vitals](https://web.dev/articles/vitals) "good" field thresholds at the 75th percentile, assessed separately for mobile and desktop: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. [Time to first byte](https://web.dev/articles/ttfb) of 0.8 s or less is the usual diagnostic target behind LCP. Field performance is recorded as not verified until measured
  - Recommended
  - Verify (records, live): the field data of the Chrome UX Report or of the site's own real-user measurement. For time to first byte, `curl -s -o /dev/null -w '%{time_starttransfer}'` from the audience's regions

- <a id="perf-002"></a>**PERF-002** Repeatable lab and interaction tests serve as diagnostics before enough field data exists, run with the consent banner, tag manager and chat widget loaded as visitors get them
  - Recommended
  - Verify (runtime): a recorded lab run of each key template, with the tool and browser version, throttling, cache, sign-in and consent state written down

- <a id="perf-003"></a>**PERF-003** Key interactions (menu, search, form submit) respond within 200 ms at 4× CPU throttle. This is a lab check, not the INP field threshold: real-user INP is the final test
  - Recommended
  - Verify (runtime): [DevTools Performance](https://developer.chrome.com/docs/devtools/performance/overview) (live LCP, INP and CLS, with CPU and network throttling, beside Chrome UX Report field data where enabled)

- <a id="perf-004"></a>**PERF-004** Performance budgets are set by the project for each resource class (scripts, styles, images, fonts, third parties) and checked before release, automatically where practical (e.g. Lighthouse CI budgets)
  - Recommended
  - Verify (source, records): the budget file, and the last run against it

## Front-end code and delivery

- <a id="perf-005"></a>**PERF-005** Front-end code carries no library or framework the site does not use, leaks no memory and hydrates only what is interactive
  - Recommended
  - Verify (source, runtime): a bundle analysis, and a heap snapshot after repeated navigation

- <a id="perf-006"></a>**PERF-006** Scripts `defer`/`type="module"`. No render-blocking third parties. Render-blocking resources are minimized
  - Recommended
  - Verify (source, runtime): the script tags in the `<head>`, and the render-blocking requests in a performance trace. No synchronous XHR, `document.write` or chained CSS `@import`

- <a id="perf-007"></a>**PERF-007** Long main-thread tasks are minimized
  - Recommended
  - Verify (runtime): the long tasks in a DevTools Performance trace

- <a id="perf-008"></a>**PERF-008** Rendering does not wait on real-time calls to other services where content can be prebuilt or cached
  - Recommended
  - Verify (source, runtime): the requests a page makes before its first render

- <a id="perf-009"></a>**PERF-009** Text assets are compressed: Brotli (precompressed) + zstd + gzip fallback
  - Recommended
  - Verify (live): `curl -sI -H 'Accept-Encoding: br'`, then the same with `zstd` and with `gzip`, or a `GET` where a `HEAD` response does not show the encoding

- <a id="perf-010"></a>**PERF-010** Text assets are minified. Tree-shake, code-split, remove unused CSS
  - Recommended
  - Verify (source): the build configuration and the size of the built files, with build targets that follow the written support policy ([CLNT-002](#clnt-002))

- <a id="perf-011"></a>**PERF-011** Source maps: public on purpose, uploaded privately to error monitoring or not deployed. A decision to record. A public map can expose the original source and its comments
  - Recommended
  - Verify (live, records): a request for a `.map` file, against the recorded decision

## Images, icons and media

- <a id="perf-012"></a>**PERF-012** AVIF (or WebP). JPEG/PNG fallback via `<picture>` where the support policy or non-browser clients (feeds, email) need one. JPEG XL optional. AVIF has been [Baseline Widely available since July 2026](https://webstatus.dev/features/avif). With no fallback, an unsupported client shows the alt text or a broken image
  - Recommended
  - Verify (live): the formats of the images a page serves

- <a id="perf-013"></a>**PERF-013** `srcset` on images, with `sizes` where `srcset` lists widths
  - Recommended
  - Verify (source, runtime): the image markup, and the file chosen at a narrow and a wide viewport

- <a id="perf-014"></a>**PERF-014** `width`/`height` on images, video, iframes, so media that loads late does not shift the layout
  - Recommended
  - Verify (source): the markup of each template

- <a id="perf-015"></a>**PERF-015** LCP image eager + `fetchpriority="high"`. Images below the first screen `loading="lazy" decoding="async"`
  - Recommended
  - Verify (source, runtime): the LCP element named by DevTools and its attributes, and the `loading` attribute of images below the first screen

- <a id="perf-016"></a>**PERF-016** SVG files are optimized with SVGO or a similar tool
  - Recommended
  - Verify (source): the build step that runs it

- <a id="perf-017"></a>**PERF-017** Icons from one source: inline SVG components, or a same-origin `<symbol>` sprite (`<use href="/sprite.[hash].svg#id">`). External `<use>` fails cross-origin. `viewBox` per symbol. Decorative icons `aria-hidden="true"`
  - Recommended
  - Verify (source): the icon component or the sprite

- <a id="perf-018"></a>**PERF-018** Video: `poster`, `preload="none"`, `<track>` captions
  - Recommended when `video`
  - Verify (source): the `<video>` markup

- <a id="perf-019"></a>**PERF-019** Video longer than a short clip is streamed at adaptive bitrate (for example HLS or DASH), not served as one large file
  - Recommended when `video`
  - Verify (runtime): the requests a long video makes on a throttled connection

## Fonts

- <a id="perf-020"></a>**PERF-020** Where the font's license allows it ([LEGAL-006](privacy-legal.md#legal-006)): self-hosted WOFF2, subset (pyftsubset/glyphhanger) + `unicode-range`, `font-display: swap`, preload 1–2 files with `crossorigin` ([web.dev: Best practices for fonts](https://web.dev/articles/font-best-practices)). Without `crossorigin` a preloaded font is [fetched twice](https://web.dev/articles/preload-critical-assets)
  - Recommended when `web-fonts`
  - Verify (live, runtime, source): the font requests in the DevTools Network panel, each fetched once from the site's own origin, and the `@font-face` rules for `unicode-range` and `font-display`

- <a id="perf-021"></a>**PERF-021** Fallback metric overrides (`size-adjust`, `ascent-override`)
  - Recommended when `web-fonts`
  - Verify (source, runtime): the `@font-face` rules, and the layout shift when the web font arrives

## Sustainability

- <a id="sust-001"></a>**SUST-001** Page weight and request counts are budgeted as a proxy for energy use ([W3C Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/))
  - Recommended
  - Verify (records): the budget for each template, and the measured weight and request count

- <a id="sust-002"></a>**SUST-002** Hosting uses verified renewable energy where possible
  - Recommended
  - Verify (records): the host's published evidence for its energy claim

- <a id="sust-003"></a>**SUST-003** Media and compute-heavy features, AI calls included, are used deliberately (no autoplay video backgrounds by default)
  - Recommended
  - Verify (live, records): each heavy feature on the site, and the reason recorded for it

- <a id="sust-004"></a>**SUST-004** Unused pages, assets, scripts and data are deleted rather than accumulated
  - Recommended
  - Verify (source, records): the date and result of the last cleanup

- <a id="sust-005"></a>**SUST-005** The W3C Web Sustainability Guidelines are consulted
  - Recommended
  - Verify (records): the review of the site against the guidelines

## Related

- [CACHE-001](infrastructure.md#cache-001) and [CACHE-002](infrastructure.md#cache-002) set the caching of hashed assets and HTML, and [CACHE-005](infrastructure.md#cache-005) keeps pages eligible for the back/forward cache
- [SEC-004](security.md#sec-004) holds Subresource Integrity on third-party scripts and styles
- [PRIV-024](privacy-legal.md#priv-024) and [PRIV-025](privacy-legal.md#priv-025) strip metadata from published images and documents
- [HEAD-010](site-basics.md#head-010) and [HEAD-011](site-basics.md#head-011) hold preload, preconnect and Speculation Rules
- Evidence for these checks: [Evidence: topic modules, part 1](../reference/evidence-topics-1.md#client-and-performance)
