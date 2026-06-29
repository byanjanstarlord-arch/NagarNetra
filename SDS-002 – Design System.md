# NagarNetra

# Software Design Specification

# SDS-002 – Design System

---

## Document Information

**Document ID:** NN-SDS-002

**Version:** 1.0

**Status:** Approved

**Module:** Design System

---

# 1. Fonts

Primary

```
Plus Jakarta Sans
```

Fallback

```
Inter

Segoe UI

sans-serif
```

---

# 2. Font Sizes

```text
10px

12px

14px

16px

18px

20px

24px

28px

32px

40px

48px

56px
```

---

# 3. Font Weights

```text
400

500

600

700

800
```

---

# 4. Border Radius

```text
Small

8px

Medium

12px

Large

16px

Extra Large

24px

Pill

999px
```

---

# 5. Spacing System

```text
4px

8px

12px

16px

20px

24px

32px

40px

48px

64px

80px

96px
```

Use spacing values only from this list.

---

# 6. Container Width

Desktop

```
1440px
```

Content

```
1280px
```

Tablet

```
100%
```

Mobile

```
100%
```

---

# 7. Grid System

Desktop

```
12 Columns
```

Tablet

```
8 Columns
```

Mobile

```
4 Columns
```

---

# 8. Color Tokens

Primary

```
#2563EB
```

Primary Hover

```
#1D4ED8
```

Success

```
#10B981
```

Warning

```
#F59E0B
```

Danger

```
#EF4444
```

Info

```
#06B6D4
```

Purple Accent

```
#7C3AED
```

---

# 9. Light Theme

Background

```
#F8FAFC
```

Surface

```
#FFFFFF
```

Border

```
#E5E7EB
```

Text Primary

```
#111827
```

Text Secondary

```
#6B7280
```

---

# 10. Dark Theme

Background

```
#081120
```

Surface

```
#111827
```

Border

```
#374151
```

Text Primary

```
#F9FAFB
```

Text Secondary

```
#D1D5DB
```

---

# 11. Shadows

Small

```
0 2px 8px rgba(0,0,0,.08)
```

Medium

```
0 8px 24px rgba(0,0,0,.12)
```

Large

```
0 20px 60px rgba(0,0,0,.18)
```

Glass

```
0 8px 32px rgba(31,38,135,.18)
```

---

# 12. Glass Effect

```css
backdrop-filter: blur(16px);

background: rgba(255,255,255,.08);

border:1px solid rgba(255,255,255,.12);
```

---

# 13. Button Variants

Primary

Secondary

Outline

Ghost

Danger

Success

Icon Button

Floating Action Button

---

# 14. Button Sizes

Small

Medium

Large

Icon

---

# 15. Input Components

Text

Password

Email

Textarea

Dropdown

Checkbox

Radio

Toggle

Search

Upload

---

# 16. Card Types

Statistic Card

Glass Card

Issue Card

Profile Card

Analytics Card

Map Card

Notification Card

AI Status Card

Feature Card

---

# 17. Badge Types

Open

In Progress

Assigned

Resolved

Critical

High

Medium

Low

AI Verified

---

# 18. Alert Types

Success

Info

Warning

Error

AI Alert

---

# 19. Tables

Sticky Header

Pagination

Sorting

Filtering

Search

Responsive Collapse

---

# 20. Modals

Small

Medium

Large

Fullscreen

Confirmation

Image Preview

AI Analysis

---

# 21. Navigation

Top Navbar

Left Sidebar

Breadcrumb

Page Header

Quick Actions

---

# 22. Sidebar

Collapsible

Icons

Labels

Active Indicator

Hover Animation

Grouped Sections

---

# 23. Charts

Chart.js

Supported

Bar

Line

Area

Pie

Doughnut

Radar

Progress

---

# 24. Icons

Library

Lucide Icons

No mixed icon libraries.

---

# 25. Loader Types

Page Loader

Card Loader

Button Loader

Skeleton Loader

AI Processing Loader

---

# 26. Animation Duration

Fast

```
150ms
```

Normal

```
300ms
```

Slow

```
600ms
```

Theme Transition

```
700ms
```

---

# 27. Animation Library

GSAP

Only.

No Anime.js.

No WOW.js.

No jQuery animations.

---

# 28. Hover Effects

Cards Lift

Buttons Scale

Icons Rotate Slightly

Map Pins Pulse

Navbar Blur

Sidebar Highlight

---

# 29. Scroll Effects

Fade

Slide Up

Counter

Scale

Parallax (Landing Only)

---

# 30. Forms

Label Above

Helper Text

Required Indicator

Inline Validation

Success State

Error State

Disabled State

---

# 31. Empty States

Illustration

Message

Action Button

---

# 32. Error States

Illustration

Title

Description

Retry Button

---

# 33. Success States

Success Icon

Confirmation Message

Next Action

---

# 34. Toast Notifications

Top Right

Auto Close

Action Button

Progress Bar

---

# 35. Responsive Breakpoints

Desktop

```
1200+
```

Laptop

```
992+
```

Tablet

```
768+
```

Mobile

```
576+
```

Small Mobile

```
360+
```

---

# 36. Accessibility

Keyboard Navigation

Visible Focus

ARIA Labels

High Contrast

Minimum Touch Target 44px

---

# 37. Page Layout

Navbar

↓

Sidebar

↓

Page Header

↓

Content

↓

Footer

---

# 38. Dashboard Layout

Sidebar

Content

Widgets

Analytics

Tables

Footer

---

# 39. Component Rules

Reusable Only

No Duplicate Components

No Inline CSS

No Inline JS

Use CSS Variables

Use Shared Components

---

# 40. Deliverables

After implementing SDS-002

Project must have

* Typography System

* Color System

* Component Library

* Grid System

* Buttons

* Cards

* Forms

* Tables

* Modals

* Navigation

* Sidebar

* Dashboard Components

* Animation Rules

* Responsive Rules

* Accessibility Rules

---

# Acceptance Criteria

✓ Every page uses the same design tokens

✓ Every button follows one system

✓ Every card follows one system

✓ Every spacing uses defined scale

✓ Every component is reusable

✓ No custom styles outside the design system

---

**End of Document**

**Next**

**SDS-003 – Theme Engine**
