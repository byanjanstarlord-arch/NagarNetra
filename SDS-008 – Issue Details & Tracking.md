# NagarNetra

# Software Design Specification

# SDS-008 – Issue Details & Tracking

---

## Document Information

**Document ID:** NN-SDS-008

**Version:** 1.0

**Status:** Approved

**Module:** Issue Details & Tracking

Dependencies

* SDS-001
* SDS-005
* SDS-006
* SDS-007

---

# 1. Django App

```text
issues
```

---

# 2. Routes

```text
/report/<issue_id>/

/report/<issue_id>/timeline/

/report/<issue_id>/history/
```

Authentication Required

---

# 3. Templates

```text
templates/issues/

issue_details.html

issue_timeline.html
```

---

# 4. CSS

```text
issue_details.css

timeline.css

responsive.css
```

---

# 5. JavaScript

```text
issue_details.js

timeline.js

gallery.js

maps.js
```

---

# 6. Page Layout

Navbar

↓

Sidebar

↓

Issue Header

↓

Issue Summary

↓

Image Gallery

↓

Map

↓

AI Analysis

↓

Timeline

↓

Assigned Department

↓

Resolution Details

↓

Comments (Future)

↓

Footer

---

# 7. Header

Issue ID

Status Badge

Priority Badge

Severity Badge

Created Date

Last Updated

Share Button

Download Report Button

---

# 8. Issue Summary

Title

Description

Category

Address

Coordinates

Citizen Name

Report Time

---

# 9. Image Gallery

Grid Layout

Image Preview

Fullscreen Viewer

Zoom

Next

Previous

---

# 10. Google Map

Location Marker

Issue Radius

Current Status Marker

Open Google Maps Button

---

# 11. AI Analysis Card

Issue Classification

Summary

Priority

Severity

Suggested Department

Confidence

Provider Used

Model Used

Analysis Time

---

# 12. Issue Timeline

Submitted

↓

AI Analysed

↓

Assigned

↓

In Progress

↓

Resolved

↓

Closed

Each Stage

Timestamp

Officer

Remarks

Images (if available)

---

# 13. Assigned Department

Department Name

Assigned Officer

Assignment Date

Contact (Optional)

---

# 14. Resolution Section

Resolution Notes

Resolution Images

Completion Date

Resolved By

Citizen Feedback Button

---

# 15. Citizen Actions

Refresh Status

Share

Download PDF

Give Feedback

Report Incorrect Status

---

# 16. Database Models

Issue

IssueImage

IssueHistory

AIAnalysis

Department

Resolution

Notification

---

# 17. Services

```text
issues/services/

issue_details_service.py

timeline_service.py

resolution_service.py
```

---

# 18. Views

```text
issue_details_view

issue_timeline_view

issue_history_view
```

---

# 19. URLs

```text
/report/<id>/

/report/<id>/timeline/

/report/<id>/history/
```

---

# 20. Backend Flow

Receive Issue ID

↓

Validate Ownership

↓

Load Issue

↓

Load Images

↓

Load AI Analysis

↓

Load Timeline

↓

Load Resolution

↓

Render Page

---

# 21. Permissions

Citizen

Own Reports Only

Authority

Assigned Reports

Admin

All Reports

---

# 22. Loading States

Skeleton Header

Skeleton Timeline

Map Loader

Gallery Loader

AI Card Loader

---

# 23. Empty States

No Images

No Timeline

No Resolution

No AI Analysis

---

# 24. Error States

Issue Not Found

↓

404 Page

Unauthorized

↓

403 Page

Map Failed

↓

Retry

---

# 25. Notifications

Status Updated

↓

Citizen Notification

Issue Resolved

↓

Citizen Notification

Feedback Submitted

↓

Authority Notification

---

# 26. Components

Status Badge

Timeline Card

Gallery

Map

AI Card

Resolution Card

Feedback Modal

Download Button

---

# 27. Animations

Timeline Draw

Status Pulse

Gallery Fade

Card Reveal

Map Fade

---

# 28. Security

Role Validation

Issue Ownership Check

Secure Downloads

CSRF

Input Sanitization

---

# 29. Theme Support

Light

Dark

Timeline

Cards

Gallery

Map

Badges

---

# 30. Responsive

Desktop

2 Column Layout

Tablet

Stack Layout

Mobile

Single Column

Sticky Action Buttons

---

# 31. Acceptance Criteria

✓ Citizen Can View Issue

✓ Timeline Displays

✓ AI Analysis Displays

✓ Gallery Works

✓ Map Works

✓ Resolution Details Display

✓ PDF Download Works

✓ Responsive

✓ Theme Compatible

---

# Deliverables

Issue Details Page

Timeline Component

Gallery Component

Map Integration

AI Summary Card

Resolution Card

Feedback Module

PDF Download

---

**Next Document**

**SDS-009 – Authority Dashboard**
