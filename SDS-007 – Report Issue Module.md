# NagarNetra

# Software Design Specification

# SDS-007 – Report Issue Module

---

## Document Information

**Document ID:** NN-SDS-007

**Version:** 1.0

**Status:** Approved

**Module:** Report Issue

Dependencies

* SDS-001
* SDS-002
* SDS-003
* SDS-005
* SDS-006

---

# 1. Django App

```text
issues
```

---

# 2. Routes

```text
/report/

/report/new/

/report/success/
```

Citizen Authentication Required

---

# 3. Templates

```text
templates/issues/

report_issue.html

report_success.html
```

---

# 4. CSS

```text
report.css

upload.css

forms.css

responsive.css
```

---

# 5. JavaScript

```text
report.js

upload.js

camera.js

location.js

preview.js

validation.js

ai_analysis.js
```

---

# 6. Layout

Navbar

↓

Sidebar

↓

Page Header

↓

Issue Report Form

↓

AI Analysis Preview

↓

Submit Button

↓

Footer

---

# 7. Report Form Fields

Issue Title

Issue Category

Issue Description

Upload Images

Location

GPS Coordinates

Manual Address

Priority (AI Generated)

Department (AI Generated)

AI Summary (Read Only)

Submit Button

Reset Button

---

# 8. Image Upload

Supported

JPEG

PNG

WEBP

Maximum Images

5

Maximum Size

10 MB per image

Features

Drag & Drop

Browse Files

Camera Capture (Mobile)

Image Preview

Remove Image

Replace Image

Compression Before Upload

---

# 9. Location

Automatic GPS

Manual Pin Selection

Google Map Picker

Manual Address Input

Reverse Geocoding

Store

Latitude

Longitude

Address

Ward (Future)

---

# 10. Categories

Road Damage

Garbage

Street Light

Water Leakage

Drainage

Electric Pole

Illegal Dumping

Public Property Damage

Traffic Signal

Others

---

# 11. AI Workflow

Upload Image

↓

Compress Image

↓

Validate Image

↓

Send To AI Orchestration Core

↓

Provider Selection

↓

AI Analysis

↓

Structured JSON Response

↓

Display Preview

↓

Citizen Reviews

↓

Submit Report

---

# 12. AI Analysis Output

Issue Classification

Issue Summary

Severity

Priority

Suggested Department

Confidence Score

Possible Duplicate

Recommended Action

Estimated Resolution Type

---

# 13. AI Preview Card

Issue Type

Severity Badge

Priority Badge

Department

Summary

Confidence

Provider Used

Reanalyze Button

---

# 14. Backend Flow

Validate Form

↓

Validate Images

↓

Validate Location

↓

Call AI Manager

↓

Receive JSON

↓

Store AI Analysis

↓

Create Issue

↓

Create Issue History

↓

Notify Authority

↓

Redirect Success Page

---

# 15. Database Models

Issue

IssueImage

IssueHistory

AIAnalysis

Location

Notification

---

# 16. Issue Model Fields

Issue ID

Citizen

Title

Description

Category

Status

Priority

Severity

Department

Latitude

Longitude

Address

Created At

Updated At

---

# 17. AIAnalysis Model Fields

Issue

Provider

Model

Summary

Classification

Severity

Priority

Confidence

Department

Raw Response

Latency

Created At

---

# 18. Issue Status

Submitted

AI Analysed

Assigned

In Progress

Resolved

Rejected

Closed

---

# 19. Services

```text
issues/services/

issue_service.py

upload_service.py

location_service.py

ai_service.py

duplicate_service.py
```

---

# 20. Views

```text
report_issue_view

submit_issue_view

report_success_view
```

---

# 21. URLs

```text
/report/

/report/new/

/report/success/
```

---

# 22. Validation

Title Required

Description Required

Minimum Description Length

Image Required

Valid GPS

Supported Image Type

Maximum Upload Limit

Maximum File Size

AI Response Required

---

# 23. Error Handling

Invalid Image

↓

Show Error

Location Permission Denied

↓

Use Manual Selection

AI Timeout

↓

Automatic Provider Switch

All Providers Failed

↓

Show

"AI analysis is temporarily unavailable. Please try again."

Do NOT create report without AI analysis.

---

# 24. Success Flow

Citizen Submits

↓

Issue Saved

↓

AI Saved

↓

Authority Notified

↓

Citizen Redirected

↓

Success Screen

---

# 25. Notifications

Citizen

Report Submitted

Authority

New Report Assigned

Admin

Log Entry

---

# 26. Components

Upload Card

Location Picker

AI Preview Card

Status Badge

Priority Badge

Buttons

Toast

Loader

---

# 27. Loading States

Uploading Images

Compressing

AI Analysis

Submitting

Success

---

# 28. Empty States

No Image Selected

No Location

No AI Result

---

# 29. Animations

Upload Drop Zone

Card Fade

Image Preview

AI Scan Animation

Progress Loader

Success Checkmark

---

# 30. Security

Authenticated User

CSRF

Validate Upload

Strip Metadata

Sanitize Inputs

Rate Limit Uploads

---

# 31. Theme Support

Light

Dark

Upload Zone

Preview Cards

Map

Buttons

Forms

AI Card

---

# 32. Responsive

Desktop

Two Column Layout

Tablet

Stacked Layout

Mobile

Single Column

Camera First

---

# 33. Acceptance Criteria

✓ Citizen Can Upload Images

✓ GPS Captured

✓ Manual Location Works

✓ AI Analysis Returned

✓ Provider Failover Works

✓ AI Summary Displayed

✓ Report Saved

✓ Authority Notified

✓ Success Screen Displayed

✓ Responsive

✓ Theme Compatible

---

# Deliverables

Report Issue Page

Image Upload Component

Location Picker

Google Map Integration

AI Preview Card

Issue Models

Issue Services

Issue Views

Issue URLs

Notification Trigger

AI Integration

---

**Next Document**

**SDS-008 – Issue Details & Tracking**
