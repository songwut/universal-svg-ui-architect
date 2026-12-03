# Platform-neutral adapter contract

SVG is a visual and semantic blueprint, not an implementation lock-in. An adapter maps the blueprint to a chosen target.

## Input signals
- Component/group IDs and hierarchy
- `data-component`, `data-role`, `data-state`, `data-token-*`
- Text and labels
- Geometry and viewBox
- Resolved visual values and token manifest
- Accessibility metadata
- Layout and responsive notes

## Mapping steps
1. Parse component boundaries and semantic roles.
2. Build a target-neutral UI tree describing content, components, layout intent, states, and accessibility.
3. Resolve tokens to target-native theme/style variables.
4. Map layout intent to target-native layout primitives (constraint-based or flow layouts preferred over fixed coordinates where suitable).
5. Implement states, actions, and navigation using target conventions.
6. Preserve content, visual hierarchy, spacing, and typography intent; document divergences.
7. Render/test in the target runtime and compare against the SVG reference.

## Example target mappings (conceptual)
| Blueprint intent | Flutter | SwiftUI | React / Web | Compose |
|---|---|---|---|---|
| Horizontal group | Row / Flex | HStack | flex row | Row |
| Vertical group | Column | VStack | flex column | Column |
| Overlay / stack | Stack | ZStack | positioned/stacking context | Box |
| Token palette | ThemeData | custom Color/Theme | CSS vars/theme | MaterialTheme/custom |
| Text | Text | Text | text elements | Text |
| State | state/notifier | `@State` / observable | state/hooks | state |

These are conceptual correspondences, not a one-to-one transpilation rule. Native layout behavior and accessibility should be preferred over reproducing every SVG coordinate literally.
