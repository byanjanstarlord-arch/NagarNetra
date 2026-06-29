# NagarNetra

# Software Design Specification

# SDS-011 – Notifications & Real-Time Updates

---

## Document Information

**Document ID:** NN-SDS-011

**Version:** 1.0

**Status:** Approved

**Module:** Notifications & Real-Time Updates

Dependencies

* SDS-001
* SDS-005
* SDS-006
* SDS-007
* SDS-008
* SDS-009
* SDS-010

---

# 1. Django App

```text
notifications
```

---

# 2. Routes

```text
/notifications/

/notifications/all/

/notifications/read/<id>/

/notifications/read-all/

/notifications/settings/
```

Authentication Required

---

# 3. Templates

```text
templates/notifications/

notifications.html

notification_settings.html
```

---

# 4. CSS

```text
notifications.css

toast.css

responsive.css
```

---

# 5. JavaScript

```text
notifications.js

toast.js

realtime.js

settings.js
```

---

# 6. Notification Types

System

Issue Created

AI Analysis Completed

Issue Assigned

Issue In Progress

Issue Resolved

Issue Rejected

New Comment (Future)

Critical Alert

Authority Announcement

Security Alert

---

# 7. Delivery Channels

In-App

Toast

Database

Email (Optional)

Push Notification (Future)

---

# 8. Notification Model

Fields

Notification ID

Recipient

Title

Message

Type

Priority

Related Issue

Read Status

Created At

Read At

---

# 9. Notification Priority

Low

Medium

High

Critical

---

# 10. Notification Center

Unread Counter

Notification List

Mark Read

Mark All Read

Delete (Soft Delete)

Filter

Search

Pagination

---

# 11. Notification Cards

Icon

Title

Short Message

Timestamp

Priority Badge

Read Indicator

Action Button

---

# 12. Trigger Events

User Registered

Issue Submitted

AI Analysis Completed

Issue Assigned

Status Updated

Resolution Uploaded

Feedback Submitted

Provider Failure

Provider Recovery

---

# 13. Citizen Notifications

Report Submitted

AI Analysis Ready

Issue Assigned

Status Changed

Issue Resolved

Feedback Request

---

# 14. Authority Notifications

New Issue

Critical Issue

Assignment Updated

Citizen Feedback

Department Alert

---

# 15. Admin Notifications

Provider Down

Provider Restored

System Error

Authentication Failure

Server Warning

---

# 16. Backend Flow

Event Trigger

↓

Create Notification

↓

Save Database

↓

Send Real-Time Event (Future)

↓

Show Toast

↓

Update Notification Counter

---

# 17. Services

```text
notifications/services/

notification_service.py

toast_service.py

email_service.py

event_service.py
```

---

# 18. Views

```text
notification_list_view

notification_detail_view

mark_read_view

mark_all_read_view

notification_settings_view
```

---

# 19. URLs

```text
/notifications/

/notifications/read/<id>

/notifications/read-all/

/notifications/settings/
```

---

# 20. Database Models

Notification

NotificationPreference

NotificationLog

---

# 21. Notification Preferences

Issue Updates

AI Updates

Authority Messages

Email Alerts

System Alerts

Future Push Notifications

---

# 22. Toast Notifications

Position

Top Right

Auto Hide

5 Seconds

Manual Close

Progress Bar

Theme Aware

---

# 23. Real-Time Architecture

Current

Database Polling

Future

Django Channels

WebSockets

No frontend redesign required

---

# 24. Polling Interval

Dashboard

30 Seconds

Authority Dashboard

15 Seconds

Notification Bell

20 Seconds

Configurable

---

# 25. Notification Bell

Navbar Component

Unread Badge

Dropdown Preview

Latest Five Notifications

View All Button

---

# 26. Loading States

Skeleton List

Toast Loader

Notification Counter Loader

---

# 27. Empty States

No Notifications

↓

Illustration

Friendly Message

---

# 28. Error States

Failed To Load

↓

Retry

Notification Not Found

↓

404

---

# 29. Security

Authenticated User Only

Owner Validation

CSRF Protection

Rate Limit Notification Requests

---

# 30. Theme Support

Light

Dark

Toast

Notification Cards

Dropdown

Settings

---

# 31. Responsive

Desktop

Dropdown Panel

Tablet

Slide Panel

Mobile

Full Screen Notification Page

---

# 32. Performance

Pagination

Lazy Loading

Database Indexing

Notification Caching

---

# 33. Deliverables

Notification Center

Notification Bell

Toast System

Notification Preferences

Notification Services

Notification Models

Notification APIs

Future WebSocket Ready Architecture

---

# 34. Acceptance Criteria

✓ Notification Created

✓ Notification Stored

✓ Toast Displayed

✓ Notification Counter Updated

✓ Read Status Updated

✓ Mark All Read Works

✓ Responsive

✓ Theme Compatible

✓ Future WebSocket Ready

---

## Future Scope

Firebase Push Notifications

Browser Notifications

SMS Alerts

WhatsApp Alerts

Real-Time WebSockets

Notification Groups

Smart Notification Scheduling

---

**End of Document**

**Next**

**SDS-012 – Analytics & Insights Dashboard**
