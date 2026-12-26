---
name: ui-adaptive-workspace
description: Multi-pane canonical layouts and responsive window adaptation synthesized from Material Design 3 and Microsoft Fluent 2. Ideal for productivity apps, editors, AI chats, and cross-device workspaces.
trigger: Apply when building productivity tools, email/messaging apps, editors, AI chat interfaces, or multi-pane responsive web apps.
---

# Adaptive Workspace UI Skill (Material 3 / Fluent 2)

Extend `ui-layout-core` with canonical multi-pane architectures that transition smoothly from mobile to ultrawide desktop.

## 1. Canonical Multi-Pane Archetypes
Select the exact structural pattern that fits the user's workflow:

1. **List-Detail (Master-Detail)**
   - *Use for:* Inbox, messaging, notes, settings, ticket queues.
   - *Desktop:* Fixed-width list pane (`280px–360px`) beside a fluid detail pane.
   - *Mobile:* Collapses into a single-pane stack (list view navigates to detail view).
2. **Supporting Pane (Workspace + Inspector)**
   - *Use for:* Code/document editors, AI chat + artifact preview, design tools, analytics.
   - *Desktop:* Primary focus pane (`65%–75%`) + secondary supporting/inspector pane (`25%–35%` or fixed `320px–380px`).
   - *Tablet/Mobile:* Supporting pane collapses into a toggleable slide-over drawer or bottom sheet.
3. **Feed (Responsive Card Grid)**
   - *Use for:* Media hubs, project galleries, social feeds, knowledge bases.
   - *Adaptation:* `1 col` (Compact) → `2 cols` (Medium) → `3–4 cols` (Expanded/Large) with consistent `16px–24px` gutters.

## 2. Window Size Classes & Navigation Adaptation
Adapt navigation chrome automatically based on viewport width:

| Window Class | Breakpoint | Navigation Pattern | Pane Strategy |
| :--- | :--- | :--- | :--- |
| **Compact** | `< 600px` | Bottom Navigation Bar (3–5 items) or Top Bar + Drawer | 1 pane |
| **Medium** | `600px – 839px` | Compact Navigation Rail (`64px–80px`) | 1 pane + slide-over drawer |
| **Expanded** | `840px – 1199px` | Navigation Rail or Collapsible Sidebar | 2 panes side-by-side |
| **Large+** | `≥ 1200px` | Persistent Expanded Sidebar (`240px–260px`) | 2–3 panes (Nav + Primary + Supporting) |

## 3. Surface Separation & Focus
- **Tonal Surface Hierarchy:** Differentiate adjacent panes using subtle tonal shifts (e.g., muted neutral background for the outer shell/sidebar, elevated crisp surface for the primary active workspace) rather than heavy dark borders.
- **Independent Scrolling:** In multi-pane desktop layouts, lock the outer viewport (`h-screen overflow-hidden`) and give each pane its own independent vertical scroll container (`overflow-y-auto`) so scrolling a list never scrolls the detail view.