# Large models or on-device AI

Applies when: `on-device-models`

WebAssembly, WebGPU, browser AI APIs.

## Checks

- <a id="model-001"></a>**MODEL-001** Current support is checked
  - Recommended
  - Verify (records, runtime): the browsers that run the feature today, and what the others get

- <a id="model-002"></a>**MODEL-002** Large assets load on user intent with size shown
  - Required
  - Verify (runtime): the requests before the user asks for the feature, and the size the prompt shows

- <a id="model-003"></a>**MODEL-003** Caching is deliberate
  - Recommended
  - Verify (runtime): a second visit, and where the model files are stored

- <a id="model-004"></a>**MODEL-004** Model licenses are recorded
  - Recommended
  - Verify (records): the license of each model and of its weights

- <a id="model-005"></a>**MODEL-005** Heavy work moves to workers where supported and low memory is handled
  - Recommended
  - Verify (runtime): the page kept responsive during inference, and the feature on a low-memory device

- <a id="model-006"></a>**MODEL-006** CSP `'wasm-unsafe-eval'` or cross-origin isolation is enabled only when needed
  - Recommended
  - Verify (live): the policy on pages that run the model, and on pages that do not

- <a id="model-007"></a>**MODEL-007** The same fallback and accessibility checks as graphics apply ([GFX-003](graphics-xr.md#gfx-003), [GFX-004](graphics-xr.md#gfx-004), [GFX-005](graphics-xr.md#gfx-005)), plus the [AI feature](ai-features.md) controls
  - Required
  - Verify (runtime, records): those three checks run on the model feature, and the AI feature checks that apply to it

## Related

- [Real-time graphics, 3D and XR](graphics-xr.md) and [AI features](ai-features.md) hold the checks that [MODEL-007](#model-007) names
- [HDR-001](../security.md#hdr-001) and [HDR-011](../security.md#hdr-011) hold the baseline policy and cross-origin isolation
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#large-models-or-on-device-ai)
