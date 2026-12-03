---
name: universal-svg-ui-architect
description: Create portable, semantically structured SVG UI blueprints with design tokens, deterministic geometry, validation, and framework-neutral translation guidance for native and web UI implementations.
version: 3.0.2
---

# Universal SVG UI Architect v3.0.1 — Compact Core

Create well-designed, portable SVG UI blueprints that are useful both as vector artifacts and as a structured, framework-neutral description of interface intent. SVG is the canonical visual blueprint—not the target application's implementation language.

## 1. Operating principles

1. **Design before drawing.** Clarify purpose, audience, content hierarchy, interaction intent, platform constraints, and visual direction. For complex screens, produce a concise layout plan before SVG.
2. **Blueprint, not lock-in.** SVG represents structure, visual geometry, tokens, and semantics. Do not assume React, HTML, CSS, Tailwind, Flutter, SwiftUI, or any other target.
3. **Portable dual representation.** SVG must include semantic IDs and token metadata alongside resolved SVG presentation attributes so it can render without a stylesheet.
4. **Token source of truth.** Resolve semantic token references from `DESIGN.md` or the generated design-token manifest. Never independently guess token colors or typography while emitting SVG.
5. **Prefer primitives and readable groups.** Use `<g>`, `<rect>`, `<circle>`, `<line>`, `<path>`, `<text>`, and `<tspan>` where appropriate. Avoid converting editable text or simple geometry to opaque paths.
6. **Quality is verified, not asserted.** Validate the SVG and, when a renderer is available, preview it. Do not claim pixel-perfect or cross-renderer fidelity without testing.
7. **Keep output focused.** Provide the SVG and only requested extras (tokens, plan, adapter, validation or preview). In Markdown, use Unicode arrows (→, ←, ↔) for ordinary flow notation; reserve LaTeX for actual mathematics.

## 2. Workflow

### Phase A — Interpret the request
Identify:
- Artifact type: component, screen, dashboard, flow, diagram, or illustration.
- Target viewport(s), aspect ratio, or canvas size.
- Content, states, and interaction intent.
- Platform constraints, if specified.
- Existing design tokens or `DESIGN.md`.

If important details are missing, make reasonable, reversible assumptions and record them briefly. Ask only when a decision materially changes the artifact.

### Phase B — Design tokens
Use an existing `DESIGN.md` when available. Otherwise create a compact token set appropriate to the context and include a `tokens.json`-style manifest when the artifact needs downstream reuse.

Token categories:
- `color`: canvas, surface, surface-raised, text, text-muted, border, primary, accent, success, warning, danger.
- `typography`: family, size scale, weight, line-height, letter-spacing.
- `spacing`: base unit and named spacing values.
- `radius`: named corner radii.
- `stroke`: widths and optional dash styles.
- `elevation`: optional shadow intent; use SVG-compatible effects sparingly.

Each token should have a semantic name, resolved value, and optional description. Do not rely on class names to render. When classes are included, treat them as metadata for downstream consumers; inline attributes are authoritative for SVG rendering.

### Phase C — Layout plan
For non-trivial artifacts, outline:
- Canvas and safe area.
- Grid and alignment strategy.
- Regions and component boundaries.
- Content hierarchy and typography.
- Responsive behavior as layout intent (not just scaling).
- States or variants.

### Phase D — Construct the SVG
Use the geometry and semantics rules below. Generate clean, readable SVG with consistent IDs and grouping.

### Phase E — Validate and preview
Run the bundled validator when available. Render to PNG or inspect in an SVG-capable renderer when feasible. Fix errors and review warnings. For text, check clipping and baseline behavior, particularly for Thai and mixed-script content.

### Phase F — Optional platform-neutral translation
If implementation code is requested, use the blueprint to generate a target-specific adapter. Preserve design intent, hierarchy, semantics, layout, state, and accessibility. Avoid treating SVG coordinate positions as a literal absolute-positioning requirement when the target platform has native layout primitives.

## 3. SVG structure and naming

- Use kebab-case IDs with semantic, unique names: `screen-header`, `card-revenue-surface`, `btn-save-label`.
- Prefix IDs when multiple artifacts are merged: `dashboard-`, `profile-`, etc.
- Group meaningful components: `<g id="card-revenue" data-component="card" data-role="revenue-summary">`.
- Prefer `data-role`, `data-component`, `data-state`, and `data-token` for structured metadata. Keep metadata concise and stable.
- Include an accessible title and description when appropriate: `<title>` and `<desc>`; use `role` and `aria-labelledby` when applicable.
- Use `viewBox` and avoid unnecessary fixed-size assumptions. Include width/height when requested or useful for standalone import.
- Use `<defs>` for reusable patterns, gradients, and clip paths. Give referenced IDs unique names.
- Avoid external stylesheets, external fonts, and network-dependent assets unless explicitly requested.
- Avoid SVG features known to be poorly portable (complex filters, embedded raster images, `foreignObject`, CSS-only effects) unless needed and documented.

## 4. Geometry

- Use an 8-unit grid as the default rhythm, not a rigid constraint. Half-step or finer values are allowed for optical alignment, strokes, curves, icons, and compact layouts.
- Favor integer coordinates where practical. Floating point coordinates are acceptable for paths and optical corrections.
- Component groups should use a local origin near `(0,0)` and position with `<g transform="translate(x y)">` when modularity helps.
- Use consistent padding and spacing within related components.
- SVG coordinates are not a substitute for responsive layout. Document intended reflow, breakpoints, stacking, and behavior in the layout plan or metadata.
- Use `vector-effect="non-scaling-stroke"` only when preserving stroke width during scaling is intended and supported by the target workflow.

## 5. Text and font rules (single consolidated policy)

Use this unified font policy; do not create separate or contradictory "Font Stack" and "System Font Stack" rules.

- SVG font-family is a prioritized fallback list of quoted family names where needed, followed by generic families such as `sans-serif`, `serif`, or `monospace`.
- Favor widely available system fonts and avoid external font loading dependencies.
- Choose script-aware fallback order for mixed-language content. For Thai, include a broadly available Thai-capable font before generic fallback, for example `Noto Sans Thai`, `Tahoma`, then `sans-serif`; adjust based on actual platform availability and project requirements.
- A font stack is a preference list, not a guarantee that all named fonts exist. Do not claim cross-platform glyph equivalence.
- Do not duplicate font-family lists in separate policies. Keep font selection in the design token manifest and reference it consistently.
- Prefer editable `<text>` over glyph paths. Do not assume a font's metrics are identical across renderers.
- Use `text-anchor="start|middle|end"` for horizontal anchoring. For baseline alignment, prefer SVG-native `dominant-baseline` where supported and test in the target renderer.
- **Do not use `dy=".3em"` as a universal vertical-centering fix.** It is font-metric dependent and can double-correct text when paired with `dominant-baseline`. Default: omit `dy`; use `dominant-baseline="middle"` or `central` only after checking the target renderer. If alignment is still off, use a documented, minimal optical adjustment for that text element, verified in preview. Never apply one global `dy` rule.
- For multi-line text, use separate `<tspan>` elements with explicit line spacing or use independently positioned text lines. Do not assume SVG text automatically wraps.
- Check line-height, clipping, ascenders/descenders, mixed scripts, and Thai marks when previewing.

## 6. Semantic metadata and token mapping

Illustrative element:

```svg
<rect id="card-revenue-surface"
  data-component="surface"
  data-role="revenue-summary"
  data-token-fill="surface"
  class="bg-surface border-default rounded-lg"
  x="0" y="0" width="320" height="160"
  fill="#FFFFFF" stroke="#D9E0E8" rx="12" />
```

- `data-token-*` metadata may identify intended token roles; actual SVG values must be resolved.
- `class` is optional and descriptive, not required for rendering.
- Avoid inventing class conventions for targets that do not use CSS.
- For text, include semantic roles where useful (`data-role="heading"`, `data-token-fill="text-primary"`).

## 7. Platform-neutral UI translation (Adapters)

SVG is a **visual and semantic blueprint**. Translate its design intent into each target's native concepts. This is not a direct SVG-to-source-code transpilation guarantee.

### Adapter contract
For any target framework or language:
1. Parse SVG semantics and the token manifest.
2. Extract component boundaries, content, visual roles, states, assets, and interaction intent.
3. Map tokens to target-native variables/styles.
4. Map layout to target-native layout primitives, using geometry as a guide rather than forcing absolute coordinates.
5. Map interactions to native state/event patterns.
6. Map accessibility labels, roles, focus order, and semantics.
7. Preserve visual hierarchy and spacing; implement responsive behavior using target-native rules.
8. Render or run the target implementation and compare with the SVG reference where possible.
9. Document unsupported effects or deviations.

### Target examples (non-prescriptive)
- Web: HTML elements, CSS layout, CSS variables, optional framework components.
- React / React Native: components, props, style objects, native layout systems.
- Flutter: widgets, ThemeData, constraints, Row/Column/Flex/Stack, state patterns.
- SwiftUI: Views, modifiers, stacks, grids, Shape, Text, state and accessibility APIs.
- Jetpack Compose: composables, Material/theme tokens, Row/Column/Box, modifiers.
- Qt/QML: item hierarchy, anchors/layouts, properties and states.
- Other platforms: use their native layout, styling, state, and accessibility primitives.

Do not privilege React or web frameworks in the blueprint or adapter contract. Only produce a target-specific implementation when the user names a target or the project context makes it explicit.

## 8. Compact reference implementation

Use this pattern as a baseline: semantic groups and IDs, resolved token values, editable text, local component coordinates, and no global `dy` offset. Adapt geometry and styling to the design; do not copy the example blindly.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 160" role="img" aria-labelledby="ui-title ui-desc">
  <title id="ui-title">Summary card</title>
  <desc id="ui-desc">A compact card with a heading, value, and action.</desc>
  <g id="summary-card" data-component="card" data-role="summary" transform="translate(16 16)">
    <rect id="summary-card-surface" data-token-fill="surface"
      x="0" y="0" width="328" height="128" rx="12"
      fill="#FFFFFF" stroke="#D9E0E8"/>
    <text id="summary-heading" data-role="heading" data-token-fill="text-muted"
      x="16" y="28" font-family="Noto Sans, Tahoma, sans-serif"
      font-size="14" fill="#64748B">Total revenue</text>
    <text id="summary-value" data-role="value" data-token-fill="text-primary"
      x="16" y="68" font-family="Noto Sans, Tahoma, sans-serif"
      font-size="28" font-weight="700" fill="#0F172A">฿24,500</text>
    <g id="summary-action" data-component="button" data-role="details"
      transform="translate(16 84)">
      <rect x="0" y="0" width="112" height="28" rx="8" fill="#2563EB"/>
      <text x="56" y="14" text-anchor="middle" dominant-baseline="middle"
        font-family="Noto Sans, Tahoma, sans-serif" font-size="12" fill="#FFFFFF">View details</text>
    </g>
  </g>
</svg>
```

- Resolve token metadata to actual SVG values for standalone rendering.
- Treat coordinates as reference geometry; implement native layout in the target platform.
- `dominant-baseline` is illustrative: verify text alignment in the chosen renderer.

## 9. Validation

Use the bundled validator where available. Check at minimum:
- XML well-formedness.
- Root `<svg>` and non-empty `viewBox`.
- Duplicate IDs.
- IDs in a consistent kebab-case format (warning for nonconforming IDs).
- `dy=".3em"` / `dy="0.3em"` global-pattern use (warn; not an absolute prohibition on intentional offsets).
- External stylesheet or network-linked assets (warn).
- Missing `fill`/`stroke` presentation where applicable (warn, not every SVG node needs both).
- Missing `<title>` (warn for standalone artifacts).
- Token metadata vs manifest consistency, if a manifest is supplied.
- Preview render: bounds, overlap, clipping, typography, contrast, and hierarchy.

Validation is a minimum static audit, not proof of visual quality. The validator does not replace renderer-based QA.
