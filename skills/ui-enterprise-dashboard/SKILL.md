---
name: ui-enterprise-dashboard
description: High-density, structured layout and grid system synthesized from Ant Design, IBM Carbon, and Atlassian Design System. Ideal for B2B SaaS, admin panels, CRMs, and data-heavy tables.
trigger: Apply when building enterprise dashboards, admin consoles, complex forms, or data-intensive B2B interfaces.
---

# Enterprise Dashboard UI Skill (Ant Design / Carbon / Atlassian)

Extend `ui-layout-core` with structured, high-density patterns optimized for scanning, data comparison, and rapid workflows.

## 1. Application Shell Structure
Use a predictable, persistent enterprise frame:
- **Left Navigation Sidebar:** Fixed width `220px–256px`, collapsible to a `56px–64px` icon rail to maximize horizontal workspace for tables.
- **Top Utility Bar:** Compact height (`48px–56px`) housing breadcrumbs, global search, quick actions, and user profile.
- **Workspace Header:** Dedicated page header strip with Page Title, status badges, and primary/secondary action buttons aligned to the top-right.

## 2. High-Density Spacing & Grid
- **Compact Density Scale:** Favor `8px–12px` internal control/cell padding, `16px` card padding, and `16px` grid gutters so users can view more data without excessive scrolling.
- **12 / 24-Column Fluid Grid:** Use a 12-column (Carbon/Atlassian) or 24-column (Ant Design) grid for asymmetrical dashboard KPI rows (e.g., 4 KPI cards across, followed by an 8-col chart + 4-col activity feed).
- **Fluid Width with Smart Caps:** Allow data tables and dashboards to expand up to `1440px–1600px` (or full-width on ultrawide monitors with a centered container option).

## 3. Data Tables & Complex Forms
- **Scannable Tables:**
  - Right-align numerical columns and use tabular numerals (`tabular-nums`).
  - Left-align text columns; keep row heights compact (`36px–44px`).
  - Use sticky table headers (`sticky top-0`) and sticky first/action columns when horizontal scrolling is required.
- **Structured Forms:**
  - Group related fields into logical sections with clear subheadings and `24px–32px` gaps between sections.
  - Keep vertical gaps between form fields tight (`16px`), and label-to-input gaps micro (`4px–8px`).
  - Constrain single-column form widths to `480px–640px` to maintain fast eye-scanning.