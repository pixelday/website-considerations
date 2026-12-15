# Accessibility

These checks cover the process and a selection of success criteria. They are not the whole standard: the recorded target ([A11Y-001](#a11y-001)), by default every Level A and AA criterion of WCAG 2.2, still applies in full. A basis names the success criterion a check rests on and links to its text, and the [crosswalk](#wcag-22-crosswalk) at the end lists every criterion.

## Principles

- Content is usable with screen readers, keyboard-only input, voice control, zoom and captions
- Color, contrast, text size, spacing and motion respect user needs and OS preferences
- The universal experience meets the accessibility target on its own. An inclusive layer, such as a simplified mode or an alternative format, adds to it and never stands in for a part of it that fails ([PROJ-015](project.md#proj-015))

## Target and process

- <a id="a11y-001"></a>**A11Y-001** Accessibility target and applicable legal or contractual requirements are recorded, with [WCAG 2.2](https://www.w3.org/TR/WCAG22/) Level AA as the default build target
  - Required
  - Verify (records): the recorded target, and the laws and contracts it answers to

- <a id="a11y-002"></a>**A11Y-002** Semantic HTML first, with native `<dialog>`, `popover` and `<details>` before custom widgets. ARIA only when native elements cannot do the job
  - Recommended
  - Verify (source, runtime): each custom widget with the reason a native element would not do. Its keyboard behavior against the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) pattern for its type

- <a id="a11y-003"></a>**A11Y-003** An automated accessibility scan is run on each template
  - Recommended
  - Verify (runtime): axe-core, Pa11y or Lighthouse, in CI or a recorded local/browser run

- <a id="a11y-004"></a>**A11Y-004** Accessibility is tested manually with real assistive technology, not only automated tools. Core tasks pass with screen readers: NVDA, VoiceOver (macOS/iOS), TalkBack
  - Required
  - Verify (runtime): each core task completed with each screen reader in the support matrix

- <a id="a11y-005"></a>**A11Y-005** Accessibility overlays
  - Omit
  - Verify (live): view source for an overlay script

- <a id="a11y-006"></a>**A11Y-006** Third-party components and embeds meet the same standard as the site ([A11Y-001](#a11y-001))
  - Required when `third-party`
  - Verify (runtime): each component and embed, by keyboard and with a screen reader

- <a id="a11y-007"></a>**A11Y-007** The editing interface works for editors with disabilities ([ATAG 2.0](https://www.w3.org/WAI/standards-guidelines/atag/glance/))
  - Recommended when `cms`
  - Verify (runtime): a page created and published in the editor by keyboard and with a screen reader

- <a id="a11y-008"></a>**A11Y-008** Vendors are asked for an Accessibility Conformance Report (ACR) before adoption, and contracts name the accessibility target
  - Recommended when `third-party`
  - Verify (records): the report on file for each vendor, and the clause in each contract

- <a id="a11y-009"></a>**A11Y-009** An Accessibility Conformance Report (ACR, usually on the [VPAT template](https://www.section508.gov/sell/how-to-create-acr-with-vpat/)) is kept current where buyers ask for one
  - Recommended
  - Verify (records): the report and its date, against the current release

## Keyboard and focus

- <a id="a11y-010"></a>**A11Y-010** A skip link moves focus to the main content
  - Required, WCAG 2.2 [2.4.1 Bypass Blocks](https://www.w3.org/TR/WCAG22/#bypass-blocks)
  - Verify (runtime): keyboard. The first Tab press on each template shows a link that moves focus to the main content

- <a id="a11y-011"></a>**A11Y-011** Visible focus, not entirely hidden by sticky headers, banners or chat widgets
  - Required, WCAG 2.2 [2.4.7 Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) and [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)
  - Verify (runtime): keyboard. Tab through each template, with the focus indicator visible at every stop

- <a id="a11y-012"></a>**A11Y-012** Keyboard focus is never trapped in a component
  - Required, WCAG 2.2 [2.1.2 No Keyboard Trap](https://www.w3.org/TR/WCAG22/#no-keyboard-trap)
  - Verify (runtime): keyboard. Tab and Shift+Tab through every widget, with focus able to leave each one

- <a id="a11y-013"></a>**A11Y-013** Focus moves into dialogs and returns on close, where the site has dialogs
  - Required, WCAG 2.2 [2.4.3 Focus Order](https://www.w3.org/TR/WCAG22/#focus-order)
  - Verify (runtime): keyboard, screen reader. Each dialog opened and closed, with focus followed. Once a dialog or menu has closed, tabbing does not enter it

- <a id="a11y-014"></a>**A11Y-014** Client-side route changes update the title, move focus to the new content and are announced, where the site uses client-side routing
  - Required, WCAG 2.2 [2.4.2 Page Titled](https://www.w3.org/TR/WCAG22/#page-titled) and [2.4.3 Focus Order](https://www.w3.org/TR/WCAG22/#focus-order)
  - Verify (runtime): keyboard, screen reader. A route change, with the title, the focus and the announcement followed

## Structure and names

- <a id="a11y-015"></a>**A11Y-015** Pages use landmarks and a logical heading outline
  - Required, WCAG 2.2 [1.3.1 Info and Relationships](https://www.w3.org/TR/WCAG22/#info-and-relationships) and [2.4.6 Headings and Labels](https://www.w3.org/TR/WCAG22/#headings-and-labels)
  - Verify (runtime): axe, and the headings list of a screen reader

- <a id="a11y-016"></a>**A11Y-016** `lang` on passages: language changes within a page are marked
  - Required, WCAG 2.2 [3.1.2 Language of Parts](https://www.w3.org/TR/WCAG22/#language-of-parts)
  - Verify (runtime): axe for valid values, then a screen reader on a page that holds a passage in another language

- <a id="a11y-017"></a>**A11Y-017** Every control and link has an accessible name
  - Required, WCAG 2.2 [4.1.2 Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value)
  - Verify (runtime): axe

- <a id="a11y-018"></a>**A11Y-018** Accessible name contains the visible label text
  - Required, WCAG 2.2 [2.5.3 Label in Name](https://www.w3.org/TR/WCAG22/#label-in-name)
  - Verify (runtime): axe, voice control

- <a id="a11y-019"></a>**A11Y-019** Status messages announced without moving focus
  - Required, WCAG 2.2 [4.1.3 Status Messages](https://www.w3.org/TR/WCAG22/#status-messages)
  - Verify (runtime): screen reader

## Pointer and gestures

- <a id="a11y-020"></a>**A11Y-020** Targets ≥24×24 CSS px, or spaced as the criterion's exceptions allow
  - Required, WCAG 2.2 [2.5.8 Target Size (Minimum)](https://www.w3.org/TR/WCAG22/#target-size-minimum)
  - Verify (runtime): manual. The smallest controls measured in DevTools, with the space around any under 24 CSS px

- <a id="a11y-021"></a>**A11Y-021** Dragging, path and multipoint gestures have a single-pointer alternative, where the site has drag, swipe or pinch UI
  - Required, WCAG 2.2 [2.5.1 Pointer Gestures](https://www.w3.org/TR/WCAG22/#pointer-gestures) and [2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements)
  - Verify (runtime): manual. Each drag, swipe and pinch action done again with single taps or clicks

- <a id="a11y-022"></a>**A11Y-022** Orientation is not locked to portrait or landscape
  - Required, WCAG 2.2 [1.3.4 Orientation](https://www.w3.org/TR/WCAG22/#orientation)
  - Verify (runtime): manual. Each template turned to portrait and to landscape on a phone

- <a id="a11y-023"></a>**A11Y-023** Content shown on hover or focus is dismissible, hoverable and persistent, where the site has tooltips, menus or popovers
  - Required, WCAG 2.2 [1.4.13 Content on Hover or Focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus)
  - Verify (runtime): keyboard, pointer. Each tooltip, menu and popover opened, hovered and dismissed with Escape

## Seeing and reading

- <a id="a11y-024"></a>**A11Y-024** Alt text on every image, empty for a decorative one
  - Required, WCAG 2.2 [1.1.1 Non-text Content](https://www.w3.org/TR/WCAG22/#non-text-content)
  - Verify (runtime): WAVE

- <a id="a11y-025"></a>**A11Y-025** Text is real text, not an image of text, logos aside
  - Required, WCAG 2.2 [1.4.5 Images of Text](https://www.w3.org/TR/WCAG22/#images-of-text)
  - Verify (runtime): manual. Text selected with the pointer on each template

- <a id="a11y-026"></a>**A11Y-026** Contrast ≥4.5:1 text, ≥3:1 large text/UI
  - Required, WCAG 2.2 [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum) and [1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
  - Verify (runtime): axe

- <a id="a11y-027"></a>**A11Y-027** Color is never the only signal
  - Required, WCAG 2.2 [1.4.1 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color)
  - Verify (runtime): manual. Links, errors, charts and states viewed in grayscale

- <a id="a11y-028"></a>**A11Y-028** Link purpose is clear from the link text or its context
  - Required, WCAG 2.2 [2.4.4 Link Purpose (In Context)](https://www.w3.org/TR/WCAG22/#link-purpose-in-context)
  - Verify (runtime): manual. The links list of a screen reader as a first pass, then each unclear link read with its programmatic context: its sentence, paragraph, list item or table cell

- <a id="a11y-029"></a>**A11Y-029** Reflow at 320 CSS px, which is 400% zoom at 1280 px wide
  - Required, WCAG 2.2 [1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow)
  - Verify (runtime): browser. Each template at a width of 320 CSS px, with no scrolling in two directions

- <a id="a11y-030"></a>**A11Y-030** Text resizes to 200%
  - Required, WCAG 2.2 [1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text)
  - Verify (runtime): browser. Zoom at 200%, with no clipped or overlapping text

- <a id="a11y-031"></a>**A11Y-031** Text spacing overrides lose no content
  - Required, WCAG 2.2 [1.4.12 Text Spacing](https://www.w3.org/TR/WCAG22/#text-spacing)
  - Verify (runtime): bookmarklet. One that sets the four spacing values of the criterion, with no clipped or overlapping text

- <a id="a11y-032"></a>**A11Y-032** Nothing flashes more than three times a second
  - Required, WCAG 2.2 [2.3.1 Three Flashes or Below Threshold](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold)
  - Verify (runtime): manual. Each animation and video watched, or run through a flash analysis tool

## Forms and input

- <a id="a11y-033"></a>**A11Y-033** Labels, error identification and suggestions: every form has visible labels and accessible error messages
  - Required, WCAG 2.2 [3.3.1 Error Identification](https://www.w3.org/TR/WCAG22/#error-identification), [3.3.2 Labels or Instructions](https://www.w3.org/TR/WCAG22/#labels-or-instructions) and [3.3.3 Error Suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion)
  - Verify (runtime): axe, screen reader. After a failed submit, focus lands on the error summary or the first invalid field

- <a id="a11y-034"></a>**A11Y-034** Redundant entry: information already entered or given in a process is filled in or offered for selection when it is needed again, unless entering it again is essential, it is needed for security or the earlier entry is no longer valid
  - Required, WCAG 2.2 [3.3.7 Redundant Entry](https://www.w3.org/TR/WCAG22/#redundant-entry)
  - Verify (runtime): manual. A multi-step form completed, with nothing typed a second time that could have been filled in or selected

- <a id="a11y-035"></a>**A11Y-035** Consistent help: help and contact links sit in the same order on every page that has them
  - Required, WCAG 2.2 [3.2.6 Consistent Help](https://www.w3.org/TR/WCAG22/#consistent-help)
  - Verify (runtime): manual. The place of help and contact links compared across templates

- <a id="a11y-036"></a>**A11Y-036** Accessible authentication: no step of signing in rests on a memory or puzzle test alone, so password managers and paste work
  - Required when `accounts`, WCAG 2.2 [3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum)
  - Verify (runtime): manual. Sign-in completed with a password manager and with pasted credentials, with no puzzle or transcription step

- <a id="a11y-037"></a>**A11Y-037** Legal, financial and data submissions can be reversed afterward or reviewed and corrected before they are final
  - Required when `shop` or `payments` or `accounts`, WCAG 2.2 [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data)
  - Verify (runtime): manual. An order or a change of account data taken to its last step, where it can be reviewed, corrected or canceled. In a store, a quantity changed and an item removed at that step

- <a id="a11y-038"></a>**A11Y-038** `autocomplete` tokens on fields that collect the user's own data
  - Required when `forms` and `personal-data`, WCAG 2.2 [1.3.5 Identify Input Purpose](https://www.w3.org/TR/WCAG22/#identify-input-purpose)
  - Verify (source): manual. The `autocomplete` attribute of each field for a name, an address, an email address or a phone number

## Media, timing, documents and data

- <a id="a11y-039"></a>**A11Y-039** Prerecorded video with sound has captions. Every prerecorded video whose sound does not already convey what is shown has an audio description or a text alternative. Prerecorded audio has a transcript
  - Required when `video` or `audio`, WCAG 2.2 [1.2.1 Audio-only and Video-only (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded), [1.2.2 Captions (Prerecorded)](https://www.w3.org/TR/WCAG22/#captions-prerecorded) and [1.2.3 Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded)
  - Verify (runtime): manual. Each video played with captions on, and the transcript of each audio item opened

- <a id="a11y-040"></a>**A11Y-040** Prerecorded video has audio description, unless its sound already conveys everything important that is shown
  - Required when `video`, WCAG 2.2 [1.2.5 Audio Description (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded)
  - Verify (runtime): manual. Each prerecorded video checked for an audio-described version, a description track or a soundtrack that already says what is shown

- <a id="a11y-041"></a>**A11Y-041** Moving or auto-updating content can be paused, where the site has carousels or auto-refresh
  - Required, WCAG 2.2 [2.2.2 Pause, Stop, Hide](https://www.w3.org/TR/WCAG22/#pause-stop-hide)
  - Verify (runtime): manual. Each carousel and auto-updating region, and the control that pauses it

- <a id="a11y-042"></a>**A11Y-042** Time limits can be extended, where the site has timers. A timed `meta refresh` or scripted redirect counts as a time limit
  - Required, WCAG 2.2 [2.2.1 Timing Adjustable](https://www.w3.org/TR/WCAG22/#timing-adjustable)
  - Verify (runtime): manual. Each timed step left to run out, and the warning that offers more time

- <a id="a11y-043"></a>**A11Y-043** Downloadable documents (PDF, office files) are accessible: tagged and readable, or have an HTML equivalent
  - Required when `documents`
  - Verify (runtime): PAC, screen reader

- <a id="a11y-044"></a>**A11Y-044** Data tables have header cells and captions. Charts and maps have a text, table or list equivalent
  - Required when `data-viz`, WCAG 2.2 [1.1.1 Non-text Content](https://www.w3.org/TR/WCAG22/#non-text-content) and [1.3.1 Info and Relationships](https://www.w3.org/TR/WCAG22/#info-and-relationships)
  - Verify (runtime): axe, screen reader

## WCAG 2.2 crosswalk

Every Level A and AA success criterion of WCAG 2.2, with the checks that rest on it. "No check here" means this reference has no check of its own for the criterion. The criterion still applies through the target recorded under [A11Y-001](#a11y-001). The list comes from the W3C's own [data file for WCAG 2.2](https://www.w3.org/WAI/WCAG22/wcag.json), read on December 12, 2026.

| Criterion | Level | Checks |
|---|---|---|
| [1.1.1 Non-text Content](https://www.w3.org/TR/WCAG22/#non-text-content) | A | [A11Y-024](#a11y-024), [A11Y-044](#a11y-044) |
| [1.2.1 Audio-only and Video-only (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-only-and-video-only-prerecorded) | A | [A11Y-039](#a11y-039) |
| [1.2.2 Captions (Prerecorded)](https://www.w3.org/TR/WCAG22/#captions-prerecorded) | A | [A11Y-039](#a11y-039) |
| [1.2.3 Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-or-media-alternative-prerecorded) | A | [A11Y-039](#a11y-039) |
| [1.2.4 Captions (Live)](https://www.w3.org/TR/WCAG22/#captions-live) | AA | No check here |
| [1.2.5 Audio Description (Prerecorded)](https://www.w3.org/TR/WCAG22/#audio-description-prerecorded) | AA | [A11Y-040](#a11y-040) |
| [1.3.1 Info and Relationships](https://www.w3.org/TR/WCAG22/#info-and-relationships) | A | [A11Y-015](#a11y-015), [A11Y-044](#a11y-044) |
| [1.3.2 Meaningful Sequence](https://www.w3.org/TR/WCAG22/#meaningful-sequence) | A | No check here |
| [1.3.3 Sensory Characteristics](https://www.w3.org/TR/WCAG22/#sensory-characteristics) | A | No check here |
| [1.3.4 Orientation](https://www.w3.org/TR/WCAG22/#orientation) | AA | [A11Y-022](#a11y-022) |
| [1.3.5 Identify Input Purpose](https://www.w3.org/TR/WCAG22/#identify-input-purpose) | AA | [A11Y-038](#a11y-038) |
| [1.4.1 Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color) | A | [A11Y-027](#a11y-027) |
| [1.4.2 Audio Control](https://www.w3.org/TR/WCAG22/#audio-control) | A | No check here |
| [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG22/#contrast-minimum) | AA | [A11Y-026](#a11y-026) |
| [1.4.4 Resize Text](https://www.w3.org/TR/WCAG22/#resize-text) | AA | [A11Y-030](#a11y-030), [HEAD-003](site-basics.md#head-003) |
| [1.4.5 Images of Text](https://www.w3.org/TR/WCAG22/#images-of-text) | AA | [A11Y-025](#a11y-025) |
| [1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow) | AA | [A11Y-029](#a11y-029) |
| [1.4.11 Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast) | AA | [A11Y-026](#a11y-026) |
| [1.4.12 Text Spacing](https://www.w3.org/TR/WCAG22/#text-spacing) | AA | [A11Y-031](#a11y-031) |
| [1.4.13 Content on Hover or Focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus) | AA | [A11Y-023](#a11y-023) |
| [2.1.1 Keyboard](https://www.w3.org/TR/WCAG22/#keyboard) | A | [TASK-002](testing.md#task-002) tests every task by keyboard alone, and [A11Y-004](#a11y-004) with screen readers |
| [2.1.2 No Keyboard Trap](https://www.w3.org/TR/WCAG22/#no-keyboard-trap) | A | [A11Y-012](#a11y-012) |
| [2.1.4 Character Key Shortcuts](https://www.w3.org/TR/WCAG22/#character-key-shortcuts) | A | No check here |
| [2.2.1 Timing Adjustable](https://www.w3.org/TR/WCAG22/#timing-adjustable) | A | [A11Y-042](#a11y-042) |
| [2.2.2 Pause, Stop, Hide](https://www.w3.org/TR/WCAG22/#pause-stop-hide) | A | [A11Y-041](#a11y-041) |
| [2.3.1 Three Flashes or Below Threshold](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) | A | [A11Y-032](#a11y-032) |
| [2.4.1 Bypass Blocks](https://www.w3.org/TR/WCAG22/#bypass-blocks) | A | [A11Y-010](#a11y-010) |
| [2.4.2 Page Titled](https://www.w3.org/TR/WCAG22/#page-titled) | A | [A11Y-014](#a11y-014), [HEAD-004](site-basics.md#head-004) |
| [2.4.3 Focus Order](https://www.w3.org/TR/WCAG22/#focus-order) | A | [A11Y-013](#a11y-013), [A11Y-014](#a11y-014) |
| [2.4.4 Link Purpose (In Context)](https://www.w3.org/TR/WCAG22/#link-purpose-in-context) | A | [A11Y-028](#a11y-028) |
| [2.4.5 Multiple Ways](https://www.w3.org/TR/WCAG22/#multiple-ways) | AA | [UX-006](content-design.md#ux-006) and [PAGE-007](site-basics.md#page-007), in part |
| [2.4.6 Headings and Labels](https://www.w3.org/TR/WCAG22/#headings-and-labels) | AA | [A11Y-015](#a11y-015) |
| [2.4.7 Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) | AA | [A11Y-011](#a11y-011) |
| [2.4.11 Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) | AA | [A11Y-011](#a11y-011) |
| [2.5.1 Pointer Gestures](https://www.w3.org/TR/WCAG22/#pointer-gestures) | A | [A11Y-021](#a11y-021) |
| [2.5.2 Pointer Cancellation](https://www.w3.org/TR/WCAG22/#pointer-cancellation) | A | No check here |
| [2.5.3 Label in Name](https://www.w3.org/TR/WCAG22/#label-in-name) | A | [A11Y-018](#a11y-018) |
| [2.5.4 Motion Actuation](https://www.w3.org/TR/WCAG22/#motion-actuation) | A | No check here |
| [2.5.7 Dragging Movements](https://www.w3.org/TR/WCAG22/#dragging-movements) | AA | [A11Y-021](#a11y-021) |
| [2.5.8 Target Size (Minimum)](https://www.w3.org/TR/WCAG22/#target-size-minimum) | AA | [A11Y-020](#a11y-020) |
| [3.1.1 Language of Page](https://www.w3.org/TR/WCAG22/#language-of-page) | A | [HEAD-001](site-basics.md#head-001) |
| [3.1.2 Language of Parts](https://www.w3.org/TR/WCAG22/#language-of-parts) | AA | [A11Y-016](#a11y-016) |
| [3.2.1 On Focus](https://www.w3.org/TR/WCAG22/#on-focus) | A | No check here |
| [3.2.2 On Input](https://www.w3.org/TR/WCAG22/#on-input) | A | No check here |
| [3.2.3 Consistent Navigation](https://www.w3.org/TR/WCAG22/#consistent-navigation) | AA | No check here |
| [3.2.4 Consistent Identification](https://www.w3.org/TR/WCAG22/#consistent-identification) | AA | No check here |
| [3.2.6 Consistent Help](https://www.w3.org/TR/WCAG22/#consistent-help) | A | [A11Y-035](#a11y-035) |
| [3.3.1 Error Identification](https://www.w3.org/TR/WCAG22/#error-identification) | A | [A11Y-033](#a11y-033) |
| [3.3.2 Labels or Instructions](https://www.w3.org/TR/WCAG22/#labels-or-instructions) | A | [A11Y-033](#a11y-033) |
| [3.3.3 Error Suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion) | AA | [A11Y-033](#a11y-033) |
| [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) | AA | [A11Y-037](#a11y-037) |
| [3.3.7 Redundant Entry](https://www.w3.org/TR/WCAG22/#redundant-entry) | A | [A11Y-034](#a11y-034) |
| [3.3.8 Accessible Authentication (Minimum)](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) | AA | [A11Y-036](#a11y-036) |
| [4.1.2 Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value) | A | [A11Y-017](#a11y-017) |
| [4.1.3 Status Messages](https://www.w3.org/TR/WCAG22/#status-messages) | AA | [A11Y-019](#a11y-019) |

## Related

- [PAGE-006](site-basics.md#page-006) holds the accessibility statement and its feedback route, [PAGE-012](site-basics.md#page-012) a fuller statement on a page of its own and [PAGE-013](site-basics.md#page-013) the service information the European Accessibility Act asks for
- [HEAD-001](site-basics.md#head-001) declares the page language and direction, and [HEAD-003](site-basics.md#head-003) keeps zoom available
- [PRIV-014](privacy-legal.md#priv-014) holds keyboard and screen-reader access to the consent mechanism
- Editor's notes (opinion): [Universal and inclusive](../guides/editors-notes.md#universal-and-inclusive)
- Evidence for these checks: [Evidence: topic modules, part 1](../reference/evidence-topics-1.md#accessibility)
