# NagarNetra

# Software Design Specification

# SDS-006 – Citizen Dashboard

---

## Document Information

**Document ID:** NN-SDS-006

**Version:** 1.0

**Status:** Approved

**Module:** Citizen Dashboard

Dependencies

* SDS-001
* SDS-002
* SDS-003
* SDS-005

---

# 1. Django App

```text
citizen
```

---

# 2. Route

```text
/dashboard/
```

Authentication Required

Citizen Role Only

---

# 3. Templates

```text
templates/citizen/

dashboard.html
```

---

# 4. CSS

```text
dashboard.css

cards.css

sidebar.css

responsive.css
```

---

# 5. JavaScript

```text
dashboard.js

charts.js

notifications.js

maps.js

theme.js
```

---

# 6. Layout

Navbar

↓

Left Sidebar

↓

Dashboard Header

↓

Quick Action Cards

↓

Statistics

↓

Recent Reports

↓

Nearby Issues Map

↓

Notifications

↓

AI Assistant Widget

↓

Footer

---

# 7. Sidebar Menu

Dashboard

Report Issue

My Reports

Nearby Issues

Notifications

AI Assistant

Profile

Settings

Logout

---

# 8. Dashboard Header

Welcome Message

Current Date

User Avatar

Quick Search

Theme Toggle

Notification Icon

---

# 9. Quick Actions

Large Action Cards

Report New Issue

View My Reports

Nearby Issues

Open AI Assistant

Each card contains

Icon

Title

Short Description

Hover Animation

Click Action

---

# 10. Statistics Cards

My Reports

Open Reports

Resolved Reports

Community Impact Score

Animated Counter

---

# 11. Recent Reports Section

Display

Latest Five Reports

Each Card

Issue Image

Issue Title

Category

Priority Badge

Status Badge

Created Date

View Details Button

---

# 12. Nearby Issues Map

Google Maps

Current Location

Issue Markers

Marker Click

↓

Issue Popup

Show

Title

Status

Distance

View Details

---

# 13. Notifications Widget

Latest Five Notifications

Unread Count

Mark All Read

View All

---

# 14. AI Assistant Widget

Floating Chat Button

Expandable Chat Window

Suggested Prompts

Chat History

New Chat

Minimize

Close

---

# 15. Search

Search Own Reports

Search Notifications

Search Categories

---

# 16. Database Models

Uses

User

Profile

Issue

Notification

AIConversation

AIMessage

---

# 17. Services

```text
citizen/services/

dashboard_service.py

report_service.py

notification_service.py

profile_service.py
```

---

# 18. Views

```text
dashboard_view

my_reports_view

nearby_issues_view

notification_view
```

---

# 19. URLs

```text
/dashboard/

/reports/

/nearby/

/notifications/
```

---

# 20. APIs Used

Dashboard Summary

Recent Reports

Nearby Issues

Notifications

AI Chat

---

# 21. Backend Logic

Load User

↓

Load Dashboard Summary

↓

Load Reports

↓

Load Notifications

↓

Load Map Data

↓

Render Dashboard

---

# 22. Permissions

Citizen Only

Redirect Unauthorized Users

---

# 23. Loading States

Dashboard Skeleton

Statistics Skeleton

Map Loader

Notification Loader

AI Widget Loader

---

# 24. Empty States

No Reports

↓

Show Illustration

Create First Report Button

No Notifications

↓

Friendly Message

No Nearby Issues

↓

Display Empty Map

---

# 25. Error States

Dashboard Load Failed

↓

Retry Button

Map Failed

↓

Reload Map

Notifications Failed

↓

Retry

---

# 26. Theme Support

Light

Dark

Charts Update

Map Theme Update

Cards Update

Sidebar Update

---

# 27. Animations

Dashboard Fade In

Statistics Counter

Cards Lift

Map Fade

Notification Slide

Sidebar Expand

AI Widget Expand

---

# 28. Responsive

Desktop

Sidebar Fixed

Tablet

Collapsible Sidebar

Mobile

Bottom Navigation

Stacked Cards

Responsive Tables

---

# 29. Security

Authenticated User Only

Citizen Role Validation

Own Data Only

No Cross User Access

---

# 30. Acceptance Criteria

✓ Dashboard Loads Successfully

✓ Statistics Display

✓ Reports Display

✓ Map Displays Issues

✓ Notifications Display

✓ AI Widget Works

✓ Responsive Layout

✓ Theme Switching Works

---

# Deliverables

Citizen Dashboard

Dashboard Services

Dashboard Views

Dashboard URLs

Dashboard Templates

Dashboard JavaScript

Dashboard CSS

Map Widget

Notification Widget

AI Assistant Widget

---

**Next Document**

**SDS-007 – Report Issue Module**
