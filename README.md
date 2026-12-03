Universal SVG UI Architect

Semantic UI Blueprint Engine — a portable AI agent skill for designing structured, editable SVG interfaces and translating their design intent into native implementations across multiple platforms.

SVG serves as a visual and semantic blueprint, combining component identity, design tokens, geometry, and resolved presentation values. It provides a framework-neutral foundation for UI development across React, Flutter, SwiftUI, React Native, Jetpack Compose, QML, and other platforms.

⸻

Highlights

* Semantic UI Architecture: Uses meaningful Kebab-case IDs, component groups, roles, and token metadata to make SVG structures readable and reusable by AI agents.
* Portable Dual Representation: Combines semantic design metadata with resolved inline SVG attributes (fill, stroke, rx), allowing standalone rendering without external stylesheets.
* Token-First Design: Uses DESIGN.md as the source of truth for brand colors, typography, spacing, and component styles. Supports contextual token generation when no design system exists.
* Modular Geometry: Uses local coordinate systems, component groups, and an 8-unit spacing rhythm to improve layout consistency and reusability.
* Universal UI Adapter: Translates SVG design intent into target-native components and layouts instead of locking the implementation to a single framework.
* Built-in Validation: Includes a lightweight Python SVG validator for structural checks, naming conventions, and common portability issues.
* Compact Reference: Provides a practical SVG example to guide AI generation while keeping prompt overhead low for local LLMs.

⸻

Installation

Method 1. Local LLMs (Ollama, LM Studio, Rapid-MLX, MLX-Serve)

Copy SKILL.md into your model runner’s system prompt or agent instruction configuration.

For local LLM workflows, the core instructions are intentionally compact. Optional validation scripts and adapter references can be used when needed.

Method 2. Skills CLI (Recommended)

Install across supported agent environments:

npx -y skills add https://github.com/songwut/universal-svg-ui-architect

Method 3. Direct Workspace Installation

Clone the repository and copy the complete skill directory:

git clone https://github.com/songwut/universal-svg-ui-architect.git
mkdir -p .agents/skills
cp -R universal-svg-ui-architect/skills/universal-svg-ui-architect \
  .agents/skills/

Copy optional references if platform-neutral adapter guidance is needed:

mkdir -p .agents/skills/universal-svg-ui-architect/references
cp universal-svg-ui-architect/references/adapter-contract.md \
  .agents/skills/universal-svg-ui-architect/references/

Target Directory Configuration

Replace .agents/skills/ with your agent’s supported skill directory when necessary:

Agent	Directory
Claude Code	.claude/skills/
Cursor	.cursor/skills/
OpenCode	.agents/skills/
Cline / Roo Code	.agents/skills/
Codex	.agents/skills/
Other agents	Follow their skill directory convention

⸻

Workflow

User Request
     ↓
Design Analysis
     ↓
Design Tokens (DESIGN.md / Auto-Generated)
     ↓
Layout & Component Planning
     ↓
Semantic SVG Blueprint
     ↓
SVG Validation & Visual QA
     ↓
Platform-Neutral UI Adapter
     ↓
Native Implementation

SVG is the canonical visual blueprint. Target implementations should preserve design intent while using their own native layout, styling, state, and accessibility systems.

⸻

Diverse Prompt Examples

1. Data Analytics & Telemetry Widget

Create a compact SVG analytics widget for server telemetry showing CPU and memory load, an inline sparkline, min/max metadata, and a healthy status badge. Use semantic component IDs and an 8-unit spacing rhythm.

Best for: Dashboards, monitoring systems, operational status widgets.

2. Marketing & Bento-Grid Feature Card

Generate a bento-grid feature card highlighting “End-to-End Encryption”, featuring a geometric vector lock icon, high-contrast headline, feature description, and outlined action button.

Best for: Landing pages, product showcases, pitch decks.

3. Cloud Architecture & Technical Diagram

Design a modular SVG architecture node representing an API Gateway, including TLS termination labels, connection ports, semantic IDs, and component metadata.

Best for: System topology, Kubernetes, infrastructure documentation.

4. Circular Progress Gauge

Create an SVG circular gauge showing 75% capacity with centered percentage text and semantic status tokens.

Best for: Dashboard metrics, analytics, infographics.

5. Promo Tag Badge

Generate an SVG promotional badge reading “50% OFF” with an accent star icon and rounded pill container.

Best for: E-commerce, marketing assets, product labels.

⸻

Dual-Layer Semantic Standard

Each meaningful SVG element can carry semantic metadata alongside resolved presentation values.

UI Role	Semantic ID	Metadata	Rendered SVG
Card Surface	card-surface	data-token-fill="surface"	fill="#0F172A"
Primary Button	btn-primary	data-token-fill="primary"	fill="#38BDF8"
Heading	text-title	data-role="heading"	fill="#F8FAFC"
Muted Text	text-meta	data-token-fill="text-muted"	fill="#64748B"
Status Badge	badge-success	data-role="status"	fill="#10B981"

Optional CSS-style classes can provide additional metadata for downstream consumers:

<rect
  id="card-surface"
  data-component="surface"
  data-role="summary"
  data-token-fill="surface"
  class="bg-surface border-default rounded-lg"
  x="0" y="0"
  width="320" height="160"
  rx="12"
  fill="#0F172A"
  stroke="#1E293B"
/>

Important: Inline presentation values are authoritative for standalone SVG rendering. Semantic metadata and classes describe design intent and must be resolved consistently from the token source.

⸻

Design Token Resolution

1. Custom Design System

Provide a DESIGN.md in the workspace to define:

* Brand color palette
* Typography and font fallbacks
* Spacing scale
* Border radius
* Stroke and elevation styles
* Component appearance

2. Contextual Auto-Generation

If DESIGN.md is unavailable, the skill creates a compact design-token system based on the requested product, domain, and visual direction.

Generated token values should be recorded for downstream reuse.

Example notification:

<!-- Token Mode: Auto-Generated for Analytics Dashboard -->

Custom design tokens always take priority over generated defaults.

⸻

Universal UI Adapter

The SVG blueprint is not locked to React, HTML, or any specific implementation framework.

Adapters translate semantic design intent into platform-native UI structures.

Target	Native Implementation
React / Web	Components, CSS variables, Flexbox, Grid
React Native	Components, StyleSheet, Flexbox
Flutter	Widgets, ThemeData, Row, Column, Stack
SwiftUI	Views, HStack, VStack, ZStack, modifiers
Jetpack Compose	Composables, MaterialTheme, Row, Column
Qt / QML	Items, anchors, layouts, properties
Other platforms	Native layout and styling systems

Adapter principles:

1. Extract component hierarchy and semantic roles.
2. Resolve design tokens into native theme variables.
3. Translate layout intent into native layout primitives.
4. Map interaction states and accessibility semantics.
5. Preserve visual hierarchy and spacing.
6. Render and compare against the SVG reference when possible.

SVG coordinates are reference geometry, not mandatory absolute-positioning instructions.

See references/adapter-contract.md for the adapter specification.

⸻

Validation & Visual QA

The package includes a lightweight Python validator.

Run Validation

python3 skills/universal-svg-ui-architect/scripts/svg_validator.py \
  --svg ./design.svg

Generate a JSON report:

python3 skills/universal-svg-ui-architect/scripts/svg_validator.py \
  --svg ./design.svg --json

Validation Coverage

* XML well-formedness
* SVG root and viewBox
* Duplicate IDs
* Kebab-case ID conventions
* Common dy=".3em" alignment patterns
* External stylesheets and linked assets
* Missing presentation attributes
* Missing SVG title
* Token metadata consistency when a manifest is supplied

Validation is a static structural audit, not proof of visual correctness.

For final quality assurance:

Render → Inspect → Fix → Render Again

Check text alignment, clipping, component bounds, contrast, spacing, and overall visual hierarchy.

⸻

Package Structure

universal-svg-ui-architect/
├── README.md
├── CHANGELOG.md
├── LICENSE
│
├── references/
│   └── adapter-contract.md
│
└── skills/
    └── universal-svg-ui-architect/
        ├── SKILL.md
        └── scripts/
            └── svg_validator.py

⸻

Design Philosophy

Design once. Describe semantically. Implement anywhere.

Universal SVG UI Architect treats SVG as an intermediate visual blueprint between AI design reasoning and platform-specific development.

The goal is not to force every platform to use SVG, but to provide AI agents with a consistent, portable representation of UI structure and design intent.

⸻

License

MIT License. See LICENSE.
