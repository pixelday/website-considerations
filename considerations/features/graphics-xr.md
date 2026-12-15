# Real-time graphics, 3D and XR

Applies when: `graphics`

WebGL, [WebGPU](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API), WebXR, libraries such as [Three.js](https://threejs.org/docs/).

## Checks

- <a id="gfx-001"></a>**GFX-001** Use is justified against user tasks
  - Recommended
  - Verify (records): the task each scene serves

- <a id="gfx-002"></a>**GFX-002** Browser/device support is tested
  - Recommended
  - Verify (runtime): each scene on every browser and device in the support matrix

- <a id="gfx-003"></a>**GFX-003** Feature detection selects a suitable 2D, static or server fallback
  - Required
  - Verify (runtime): the page with the graphics API disabled

- <a id="gfx-004"></a>**GFX-004** Accessible semantic HTML exposes controls, state and equivalent content or tasks alongside canvas output. A canvas label alone is insufficient
  - Required
  - Verify (runtime): each task done by keyboard and with a screen reader

- <a id="gfx-005"></a>**GFX-005** Keyboard, assistive technology, reduced motion, flashing and motion discomfort are tested
  - Required
  - Verify (records, runtime): the test notes for each of the five

- <a id="gfx-006"></a>**GFX-006** Permissions, device loss, memory, battery and heat are tested
  - Recommended
  - Verify (records, runtime): the test notes for each of the five, and a long session on a phone

## Related

- [CLNT-010](../client-performance.md#clnt-010) respects reduced motion, and [A11Y-032](../accessibility.md#a11y-032) limits flashing
- [Large models or on-device AI](on-device-models.md) shares the fallback and accessibility checks
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#real-time-graphics-3d-and-xr)
