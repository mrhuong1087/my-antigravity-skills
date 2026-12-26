---
name: ui-apple-clean
description: Minimalist, content-first layout and visual hierarchy inspired by Apple Human Interface Guidelines (HIG). Ideal for consumer apps, landing pages, and macOS/iOS-style interfaces.
trigger: Apply when building clean, spacious, consumer-facing UIs, marketing pages, or Apple-inspired web/desktop apps.
---

# Apple Clean UI Layout Skill (Apple HIG)

Extend `ui-layout-core` with Apple's content-first philosophy: maximize breathing room, minimize chrome, and let content take center stage.

## 1. Content-First & Negative Space
- **Generous Whitespace:** Use larger spacing tiers by default (`20px–24px` card padding, `24px–32px` element gaps, `48px–64px` section breaks).
- **Group Without Boxes:** Prefer whitespace, subtle typography weight shifts, and alignment to group related items instead of wrapping everything in heavy borders or drop shadows.
- **Edge-to-Edge Media:** Allow hero visuals, covers, and galleries to bleed cleanly into containers or extend behind translucent headers.

## 2. Separating Controls from Content
- **Translucent Chrome:** Use frosted glass / backdrop blur (`backdrop-blur-md bg-white/75 dark:bg-neutral-900/75`) with a subtle `1px` hairline border for sticky headers, sidebars, and floating toolbars so scrolling content remains softly visible beneath.
- **Floating Action Surfaces:** Keep navigation bars and toolbars lightweight; avoid heavy solid-color header blocks that compete with the main content.

## 3. Size-Class Adaptability
Design for **available container space** rather than fixed device names:
- **Compact Width (`< 640px`):** Single-column flow, bottom tab bar or minimal top navigation, large bold page titles that collapse into a compact sticky bar on scroll.
- **Regular Width (`≥ 640px`):** Centered content containers (`max-w-3xl` to `max-w-5xl` for reading/settings), clean translucent sidebar (`240px–260px`) for navigation, and generous outer margins (`32px+`).

## 4. Signature Layout Details
- **Rounded Geometry:** Use concentric border radii (inner element radius = outer container radius minus padding) for a cohesive, hardware-inspired feel.
- **Grouped Inset Lists:** For settings or menus, use soft-background rounded groups with hairline inset dividers (`inset-x-4`) rather than full-width harsh borders.