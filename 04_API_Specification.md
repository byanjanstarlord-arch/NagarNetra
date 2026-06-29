# NagarNetra

# API Specification

## Part 1 — Authentication APIs

---

## Document Information

**Document ID:** NN-API-001

**Version:** 1.0

**Status:** Approved

Base URL

```text
/api/v1
```

Authentication

Bearer Token

Session Authentication (Django Templates)

---

# API 1 — Register User

Endpoint

```http
POST /auth/register/
```

Authentication

Not Required

Purpose

Create Citizen Account

---

## Request

```json
{
  "first_name": "",
  "last_name": "",
  "email": "",
  "password": "",
  "confirm_password": ""
}
```

---

## Success

```http
201 Created
```

```json
{
  "success": true,
  "message": "Account created successfully."
}
```

---

## Errors

400

Validation Failed

409

Email Already Exists

500

Server Error

---

# API 2 — Login

Endpoint

```http
POST /auth/login/
```

Authentication

Not Required

---

## Request

```json
{
  "email":"",
  "password":""
}
```

---

## Success

```http
200 OK
```

```json
{
    "success": true,
    "role":"Citizen",
    "redirect":"/dashboard/"
}
```

---

## Errors

401

Invalid Credentials

403

Account Disabled

500

Server Error

---

# API 3 — Logout

Endpoint

```http
POST /auth/logout/
```

Authentication

Required

---

Success

```http
204 No Content
```

---

# API 4 — Google Login

Endpoint

```http
GET /auth/google/
```

Authentication

Not Required

Purpose

Redirect User To Google OAuth

---

# API 5 — Google Callback

Endpoint

```http
GET /auth/google/callback/
```

Purpose

Google Authentication Callback

---

Success

Redirect Dashboard

---

# API 6 — Forgot Password

Endpoint

```http
POST /auth/forgot-password/
```

---

Request

```json
{
    "email":""
}
```

---

Success

```http
200 OK
```

---

# API 7 — Reset Password

Endpoint

```http
POST /auth/reset-password/
```

---

Request

```json
{
    "token":"",
    "password":"",
    "confirm_password":""
}
```

---

Success

```http
200 OK
```

---

# API 8 — Current User

Endpoint

```http
GET /auth/me/
```

Authentication

Required

---

Success

```json
{
    "id":"",
    "name":"",
    "email":"",
    "role":"",
    "theme":""
}
```

---

# API 9 — Update Profile

Endpoint

```http
PUT /auth/profile/
```

Authentication

Required

---

Request

```json
{
    "phone":"",
    "theme":"dark",
    "language":"en"
}
```

---

Success

```http
200 OK
```

---

# API 10 — Change Password

Endpoint

```http
POST /auth/change-password/
```

Authentication

Required

---

Request

```json
{
    "current_password":"",
    "new_password":"",
    "confirm_password":""
}
```

---

Success

```http
200 OK
```

---

# Common Error Codes

400

Bad Request

401

Unauthorized

403

Forbidden

404

Not Found

409

Conflict

422

Validation Error

429

Rate Limited

500

Internal Server Error

---

# Validation Rules

Email Unique

Password

Minimum 8 Characters

Uppercase Required

Lowercase Required

Number Required

Special Character Required

Passwords Match

Email Format Valid

---

# Authentication Rules

Citizen

↓

Citizen Dashboard

Authority

↓

Authority Dashboard

Admin

↓

Admin Dashboard

---

# Deliverables

Register API

Login API

Logout API

Google OAuth

Password Reset

Profile API

Current User API

Password Change API

---

# Acceptance Criteria

✓ Register Works

✓ Login Works

✓ Logout Works

✓ Google Login Works

✓ Password Reset Works

✓ Profile Update Works

✓ Role Redirect Works

---

**End of Part 1**

**Next**

API Part 2

Citizen APIs

Dashboard APIs

Profile APIs

Notification APIs


# NagarNetra

# API Specification

## Part 3 — Authority APIs

---

## Document Information

**Document ID:** NN-API-003

**Version:** 1.0

**Status:** Approved

Authentication

Required

Roles

Authority

Admin

Base URL

```text
/api/v1
```

---

# API 1 — Authority Dashboard

Endpoint

```http
GET /authority/dashboard/
```

Purpose

Load Authority Dashboard

---

## Response

Dashboard Summary

Statistics

Priority Queue

Recent Issues

Notifications

Department Performance

---

# API 2 — Priority Queue

Endpoint

```http
GET /authority/issues/priority/
```

Query Parameters

```text
priority

severity

department

page

search
```

Returns

Priority Sorted Issues

---

# API 3 — All Assigned Issues

Endpoint

```http
GET /authority/issues/
```

Query Parameters

```text
status

priority

severity

category

assigned_officer

department

page

search
```

Returns

Paginated Issues

---

# API 4 — Issue Details

Endpoint

```http
GET /authority/issues/<issue_id>/
```

Returns

Issue Details

Images

Timeline

AI Analysis

Citizen Details

Location

Resolution

---

# API 5 — Assign Officer

Endpoint

```http
PATCH /authority/issues/<issue_id>/assign/
```

Request

```json
{
    "officer_id":"UUID"
}
```

---

Success

```http
200 OK
```

Citizen Notification Triggered

---

# API 6 — Update Status

Endpoint

```http
PATCH /authority/issues/<issue_id>/status/
```

Request

```json
{
    "status":"In Progress",
    "remarks":"Work has started."
}
```

Allowed Status

Submitted

AI Analysed

Assigned

In Progress

Resolved

Rejected

Closed

---

# API 7 — Update Priority

Endpoint

```http
PATCH /authority/issues/<issue_id>/priority/
```

Request

```json
{
    "priority":"High"
}
```

---

# API 8 — Upload Resolution

Endpoint

```http
POST /authority/issues/<issue_id>/resolution/
```

Content Type

```text
multipart/form-data
```

Fields

```text
resolution_notes

resolution_images[]

completion_time
```

---

# API 9 — Department Statistics

Endpoint

```http
GET /authority/departments/statistics/
```

Returns

Assigned

Pending

Resolved

Efficiency

Average Resolution Time

---

# API 10 — Analytics Summary

Endpoint

```http
GET /authority/analytics/
```

Returns

Charts

KPIs

Trends

Performance

---

# API 11 — Map Data

Endpoint

```http
GET /authority/map/
```

Query Parameters

```text
department

status

priority

category
```

Returns

GeoJSON Compatible Data

Issue Markers

---

# API 12 — Search Issues

Endpoint

```http
GET /authority/issues/search/
```

Query Parameters

```text
query
```

Search By

Issue Number

Title

Category

Citizen

Location

---

# API 13 — Notifications

Endpoint

```http
GET /authority/notifications/
```

Returns

Unread

Recent

Priority Alerts

---

# API 14 — Mark Notification Read

Endpoint

```http
PATCH /authority/notifications/<id>/read/
```

---

# API 15 — Officer Profile

Endpoint

```http
GET /authority/profile/
```

---

# API 16 — Update Profile

Endpoint

```http
PUT /authority/profile/
```

Fields

```text
phone

avatar

theme

language
```

---

# API 17 — Dashboard Refresh

Endpoint

```http
GET /authority/dashboard/refresh/
```

Returns

Dashboard

Queue

Notifications

Statistics

---

# API 18 — Export Department Report

Endpoint

```http
GET /authority/export/
```

Query Parameters

```text
format

date_from

date_to

department
```

Supported Formats

CSV

Excel

PDF

---

# Backend Flow

Authority Request

↓

Permission Validation

↓

Department Validation

↓

Business Logic

↓

Database

↓

Notification Trigger

↓

Response

---

# Permission Rules

Authority

↓

Assigned Department Only

Admin

↓

All Departments

Citizen

↓

No Access

---

# Common Responses

Success

```json
{
  "success": true,
  "message": "Operation completed successfully.",
  "data": {}
}
```

Validation Error

```json
{
  "success": false,
  "message": "Validation failed.",
  "errors": []
}
```

---

# Error Codes

400

Bad Request

401

Unauthorized

403

Forbidden

404

Issue Not Found

409

Conflict

422

Validation Failed

500

Internal Server Error

---

# Deliverables

Authority Dashboard APIs

Issue Management APIs

Assignment APIs

Status APIs

Resolution APIs

Department APIs

Map APIs

Analytics APIs

Notification APIs

Export APIs

---

# Acceptance Criteria

✓ Dashboard Loads

✓ Priority Queue Loads

✓ Issue Assignment Works

✓ Status Update Works

✓ Resolution Upload Works

✓ Notifications Work

✓ Department Analytics Load

✓ Map API Works

✓ Export Works

✓ Permission Validation Works

---

**End of Part 3**

**Next**

API Part 4

AI APIs

Admin APIs

Analytics APIs

System APIs

This will complete the API specification.


# NagarNetra

# API Specification

## Part 4 — AI, Analytics & Admin APIs

---

## Document Information

**Document ID:** NN-API-004

**Version:** 1.0

**Status:** Approved

Authentication

Required

Roles

Authority

Admin

Base URL

```text id="j1a8g2"
/api/v1
```

---

# SECTION A — AI APIs

---

# API 1 — Analyze Issue

Endpoint

```http id="h81kd0"
POST /ai/analyze/
```

Authentication

Required

Content Type

multipart/form-data

Purpose

Analyze uploaded issue images and metadata.

---

## Request

Fields

```text id="2f9p8m"
title

description

category

images[]

latitude

longitude

address
```

---

## Success

```json id="n0l8ab"
{
  "success": true,
  "message": "Analysis completed.",
  "data": {
    "category": "",
    "priority": "",
    "severity": "",
    "department": "",
    "confidence": 96.5,
    "provider": "",
    "summary": ""
  }
}
```

---

# API 2 — AI Provider Status

Endpoint

```http id="5a4mfd"
GET /ai/providers/
```

Returns

Provider

Health

Latency

Status

Priority

Current Model

---

# API 3 — AI Health Check

Endpoint

```http id="i8cjlwm"
GET /ai/health/
```

Returns

Overall AI Status

Provider Availability

Average Latency

---

# API 4 — AI Usage

Endpoint

```http id="ddxvdf"
GET /ai/usage/
```

Returns

Requests Today

Success Rate

Failure Rate

Provider Usage

---

# API 5 — Retry Analysis

Endpoint

```http id="m3m79z"
POST /ai/retry/<issue_id>/
```

Purpose

Re-run AI analysis using orchestration manager.

---

# API 6 — Provider Test

Endpoint

```http id="mymc7z"
POST /ai/provider/test/
```

Purpose

Test configured providers.

Admin Only

---

# SECTION B — Analytics APIs

---

# API 7 — Dashboard KPIs

Endpoint

```http id="w0skhd"
GET /analytics/dashboard/
```

Returns

Total Issues

Resolved

Pending

Critical

Resolution Rate

Average Resolution Time

---

# API 8 — Issue Analytics

Endpoint

```http id="5wr4wp"
GET /analytics/issues/
```

Query Parameters

```text id="k4pzv7"
date_from

date_to

department

category

priority
```

---

# API 9 — AI Analytics

Endpoint

```http id="50wjtl"
GET /analytics/ai/
```

Returns

Provider Usage

Latency

Failures

Success Rate

---

# API 10 — Department Analytics

Endpoint

```http id="tuhwh4"
GET /analytics/departments/
```

Returns

Department Performance

Pending

Resolved

Efficiency

---

# API 11 — Export Analytics

Endpoint

```http id="myn0d4"
GET /analytics/export/
```

Query Parameters

```text id="0eh7jk"
format

date_from

date_to
```

Supported

CSV

Excel

PDF

---

# SECTION C — Admin APIs

---

# API 12 — Users

Endpoint

```http id="dnyylw"
GET /admin/users/
```

Returns

Paginated User List

---

# API 13 — Create User

Endpoint

```http id="hnj6vo"
POST /admin/users/
```

Admin Only

---

# API 14 — Update User

Endpoint

```http id="7bzjlwm"
PUT /admin/users/<user_id>/
```

---

# API 15 — Suspend User

Endpoint

```http id="z3snlm"
PATCH /admin/users/<user_id>/suspend/
```

---

# API 16 — Departments

Endpoint

```http id="u5g7wz"
GET /admin/departments/
```

---

# API 17 — Create Department

Endpoint

```http id="q85aq8"
POST /admin/departments/
```

---

# API 18 — Update Department

Endpoint

```http id="zlwj9l"
PUT /admin/departments/<department_id>/
```

---

# API 19 — AI Provider Settings

Endpoint

```http id="m8j96d"
GET /admin/providers/
```

Returns

Priority

Status

Model

Limits

---

# API 20 — Update AI Provider

Endpoint

```http id="ev9w6j"
PATCH /admin/providers/<provider_id>/
```

Fields

```text id="czhg9o"
enabled

priority

current_model
```

---

# API 21 — System Settings

Endpoint

```http id="dcaes5"
GET /admin/settings/
```

---

# API 22 — Update Settings

Endpoint

```http id="xup12m"
PATCH /admin/settings/
```

---

# API 23 — Audit Logs

Endpoint

```http id="hjl9m1"
GET /admin/logs/
```

Query Parameters

```text id="l7y1wh"
user

module

action

date_from

date_to
```

---

# API 24 — System Health

Endpoint

```http id="vdy93r"
GET /admin/system/
```

Returns

CPU

Memory

Storage

Database

AI Providers

Application Version

---

# API 25 — Notification Broadcast

Endpoint

```http id="mpyw0l"
POST /admin/notifications/broadcast/
```

Purpose

Send platform-wide announcement.

Admin Only

---

# Response Format

Success

```json id="e53t5h"
{
  "success": true,
  "message": "",
  "data": {}
}
```

---

Validation Error

```json id="fdm3h9"
{
  "success": false,
  "message": "Validation failed.",
  "errors": []
}
```

---

# Error Codes

400

401

403

404

409

422

429

500

---

# Security Rules

Bearer Token

Session Authentication

CSRF Enabled

Role Validation

Permission Validation

Rate Limiting

Server-side AI Only

Environment Variables Only

Audit Logging

---

# Deliverables

AI APIs

Analytics APIs

Admin APIs

System APIs

Export APIs

Provider APIs

Audit APIs

---

# Acceptance Criteria

✓ AI Analysis API Works

✓ AI Provider Status Works

✓ Analytics APIs Work

✓ Export Works

✓ User Management Works

✓ Department Management Works

✓ Provider Management Works

✓ Audit Logs Work

✓ System Health API Works

✓ Broadcast Notifications Work

---

**End of API Specification**

**API Specification Status:** Complete

**Next Document**

**04_Technical_Architecture_Guide.md**
