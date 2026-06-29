# NagarNetra

# Software Design Specification

# SDS-003 – Theme Engine

---

## Document Information

**Document ID:** NN-SDS-003

**Version:** 1.0

**Status:** Approved

**Module:** Theme Engine

---

# 1. Supported Themes

* Light
* Dark

Only these two themes.

---

# 2. Theme Storage

Store user preference using

```text
Local Storage

Key

nagarnetra-theme
```

Default

```text
light
```

---

# 3. HTML Attribute

Root HTML element

```html
<html data-theme="light">
```

Supported

```text
light

dark
```

---

# 4. CSS Architecture

Only one stylesheet.

Use CSS Variables.

```css
:root{}

[data-theme="dark"]{}
```

Never create

```text
light.css

dark.css
```

---

# 5. Variables

Background

Surface

Card

Glass

Border

Primary

Secondary

Danger

Success

Warning

Info

Text Primary

Text Secondary

Shadow

Overlay

Sidebar

Navbar

Footer

Chart Colors

Map Colors

Scrollbar

Selection

Focus Ring

Hover

Active

Disabled

---

# 6. Theme Switching

Trigger

Netra Toggle

↓

Animation

↓

Update data-theme

↓

Save Local Storage

↓

Update Charts

↓

Update Maps

↓

Complete

---

# 7. Netra Toggle

Global Component

Visible on

Landing

Login

Citizen

Authority

Admin

Analytics

Settings

Profile

Every Page

---

# 8. Netra Toggle States

Idle

Hover

Pressed

Opening Eye

Closing Eye

Theme Switching

Completed

---

# 9. Netra Eye Animation

Default

Eye Open

↓

Click

↓

Eye Closes

↓

Blue Scan Line

↓

Theme Variables Update

↓

Eye Opens

↓

Completed

Total Duration

```text
700ms
```

---

# 10. Animation Timeline

0ms

Eye Starts Closing

150ms

Eye Closed

250ms

Blue Scan Starts

450ms

Theme Variables Change

600ms

Eye Opens

700ms

Transition Complete

---

# 11. Animation Library

GSAP

Only.

---

# 12. Transition Rules

Animate

Background

Cards

Navbar

Sidebar

Buttons

Charts

Icons

Logo

Map

Forms

Tables

Border

Shadow

Glass

Do NOT animate

Text Position

Layout

Width

Height

---

# 13. Logo Behaviour

Light

Standard Logo

Dark

Glow Effect

AI Processing

Pulse

Provider Switch

Blink Once

---

# 14. Navbar Theme

Background

Logo

Icons

Search

Notifications

Profile

Dropdown

All update automatically.

---

# 15. Sidebar Theme

Background

Icons

Labels

Hover

Active

Collapsed

---

# 16. Card Theme

Background

Border

Glass

Shadow

Text

Badges

Buttons

Charts

---

# 17. Form Theme

Input

Textarea

Dropdown

Checkbox

Radio

Toggle

Validation

Placeholder

Focus

Disabled

---

# 18. Table Theme

Header

Rows

Hover

Pagination

Sorting

Filters

---

# 19. Chart Theme

Update Automatically

Grid

Labels

Legend

Tooltips

Dataset Colors

---

# 20. Google Maps Theme

Light Theme

Standard Google Style

Dark Theme

Dark Styled Map

Markers remain unchanged.

---

# 21. Marker Theme

Open

Blue

Assigned

Orange

Resolved

Green

Critical

Red Pulse

AI Suggested

Purple

---

# 22. AI Processing Animation

User Clicks Analyze

↓

Eye Expands

↓

Overlay Appears

↓

Image Scan

↓

AI Status

↓

Results

↓

Eye Returns

---

# 23. Theme Persistence

Remember Theme

Across

Refresh

Logout

Login

Browser Restart

---

# 24. Local Storage

Key

```text
nagarnetra-theme
```

Values

```text
light

dark
```

---

# 25. System Preference

On first visit

Check

```javascript
prefers-color-scheme
```

If unavailable

Use

Light Theme

---

# 26. Theme Events

themeLoaded

themeChanged

themeSaved

themeRestored

---

# 27. Components Updated

Navbar

Sidebar

Footer

Buttons

Cards

Tables

Charts

Forms

Maps

Toast

Loader

Modals

Dropdown

Profile Menu

Analytics

Everything

---

# 28. Loader Theme

Light

White Background

Dark

Dark Background

AI Loader

Always Blue

---

# 29. Scrollbar

Theme Aware

Light

Gray

Dark

Blue Accent

---

# 30. Selection

Theme Aware

Use Primary Color

---

# 31. Skeleton Loader

Theme Aware

Background changes

Animation remains same

---

# 32. Toast Theme

Success

Warning

Error

Info

AI

Support both themes

---

# 33. Modal Theme

Background

Glass

Buttons

Header

Footer

Backdrop

---

# 34. Accessibility

Minimum Contrast

WCAG AA

Visible Focus

Keyboard Accessible

---

# 35. Performance

Theme Change

<700ms

No Page Reload

No Flash

No Layout Shift

---

# 36. Error Handling

Invalid Theme

↓

Fallback

Light

Missing Local Storage

↓

Default

Light

Animation Failure

↓

Instant Theme Switch

---

# 37. JavaScript Files

theme.js

netra_toggle.js

animations.js

---

# 38. CSS Files

variables.css

animations.css

theme.css

---

# 39. Deliverables

Implement

Theme Manager

Theme Storage

Theme Toggle

Netra Eye

Map Themes

Chart Themes

CSS Variables

GSAP Animation

Persistence

Accessibility

---

# Acceptance Criteria

✓ Theme available on every page

✓ No page reload

✓ Stored in Local Storage

✓ Eye animation works

✓ Maps update

✓ Charts update

✓ Cards update

✓ Forms update

✓ Navbar updates

✓ Sidebar updates

✓ Logo updates

✓ Responsive

✓ Accessible

---

**End of Document**

**Next**

**SDS-004 – Landing Experience**
