# NagarNetra

# Software Design Specification

# SDS-009 – Authority Dashboard

---

## Document Information

**Document ID:** NN-SDS-009

**Version:** 1.0

**Status:** Approved

**Module:** Authority Dashboard

Dependencies

* SDS-001
* SDS-002
* SDS-003
* SDS-005
* SDS-007
* SDS-008

---

# 1. Django App

```text
authority
```

---

# 2. Routes

```text
/authority/

/authority/issues/

/authority/issue/<issue_id>/

/authority/analytics/
```

Authentication Required

Authority Role Only

---

# 3. Templates

```text
templates/authority/

dashboard.html

issue_details.html

analytics.html
```

---

# 4. CSS

```text
authority.css

dashboard.css

cards.css

tables.css

responsive.css
```

---

# 5. JavaScript

```text
authority.js

dashboard.js

charts.js

maps.js

filters.js

issue_actions.js

theme.js
```

---

# 6. Layout

Navbar

↓

Collapsible Sidebar

↓

Dashboard Header

↓

Statistics Cards

↓

Priority Queue

↓

Interactive City Map

↓

Recent Reports

↓

Department Performance

↓

AI Recommendations

↓

Footer

---

# 7. Sidebar Menu

Dashboard

Issues

Priority Queue

Map

Departments

Analytics

Notifications

Profile

Settings

Logout

---

# 8. Dashboard Header

Authority Name

Department

Today's Date

Quick Search

Notification Bell

Theme Toggle

---

# 9. Statistics Cards

Total Reports

Open Issues

Critical Issues

Resolved Today

Average Resolution Time

Department Efficiency

Animated Counters

---

# 10. Priority Queue

Display

Highest Priority First

Columns

Issue ID

Title

Category

Severity

Priority

Department

Created Time

Assigned Officer

Status

Actions

---

# 11. Filters

Status

Priority

Severity

Department

Category

Date Range

Assigned Officer

Search

Reset Filters

---

# 12. Interactive Map

Google Maps

Cluster Markers

Issue Pins

Current Location

Heatmap (Future)

Marker Click

↓

Open Issue Details

---

# 13. Recent Reports

Latest Reports

Image Preview

Category

Status

Priority

View Details

Assign

Resolve

---

# 14. Issue Action Panel

Assign Officer

Update Status

Add Internal Notes

Upload Resolution Images

Send Notification

Close Issue

---

# 15. Department Performance

Cards

Assigned

In Progress

Resolved

Average Time

Pending

Completion Rate

---

# 16. AI Recommendation Panel

Issue Summary

Suggested Priority

Suggested Department

Duplicate Warning

Recommended Action

Confidence Score

Provider Used

---

# 17. Database Models

Issue

IssueHistory

Department

Officer

Resolution

Notification

AIAnalysis

---

# 18. Services

```text
authority/services/

dashboard_service.py

assignment_service.py

resolution_service.py

analytics_service.py

```

---

# 19. Views

```text
authority_dashboard_view

authority_issue_view

update_status_view

assign_officer_view

analytics_view
```

---

# 20. URLs

```text
/authority/

/authority/issues/

/authority/issue/<id>/

/authority/analytics/
```

---

# 21. Backend Flow

Authority Login

↓

Load Assigned Department

↓

Load Dashboard Statistics

↓

Load Priority Queue

↓

Load Map Data

↓

Load Notifications

↓

Render Dashboard

---

# 22. Issue Update Flow

Open Issue

↓

Review AI Analysis

↓

Assign Officer

↓

Update Status

↓

Save Timeline

↓

Notify Citizen

↓

Refresh Dashboard

---

# 23. Permissions

Authority Only

Department-Based Access

Cannot View Unauthorized Departments

Cannot Access Admin Pages

---

# 24. Loading States

Statistics Skeleton

Queue Skeleton

Map Loader

Table Loader

Analytics Loader

---

# 25. Empty States

No Issues

↓

Show Empty Illustration

No Critical Reports

↓

Success Message

No Assignments

↓

Idle State

---

# 26. Error States

Dashboard Load Failed

↓

Retry

Map Failed

↓

Reload

Assignment Failed

↓

Show Error

---

# 27. Notifications

New Report

Assignment Updated

Citizen Feedback

Critical Alert

Resolution Confirmed

---

# 28. Components

Statistics Cards

Issue Table

Priority Badge

Severity Badge

Map

AI Card

Department Card

Filter Panel

Search Bar

Timeline

---

# 29. Animations

Counter

Card Reveal

Map Fade

Table Row Animation

Status Badge Pulse

Sidebar Expand

Notification Slide

---

# 30. Theme Support

Light

Dark

Dashboard

Map

Charts

Cards

Tables

Sidebar

---

# 31. Responsive

Desktop

Full Dashboard

Tablet

Collapsible Sidebar

Mobile

Stack Layout

Bottom Navigation

---

# 32. Security

Authority Authentication

Department Validation

Role Validation

CSRF

Secure Status Updates

Audit Logging

---

# 33. Acceptance Criteria

✓ Authority Login

✓ Dashboard Loads

✓ Statistics Display

✓ Priority Queue Works

✓ Map Displays Issues

✓ Issue Assignment Works

✓ Status Updates Work

✓ Notifications Sent

✓ Responsive

✓ Theme Compatible

---

# Deliverables

Authority Dashboard

Priority Queue

Issue Management

Assignment Module

Department Analytics

Interactive Map

AI Recommendation Panel

Notification Integration

---

**Next Document**

**SDS-010 – AI Orchestration Core**
