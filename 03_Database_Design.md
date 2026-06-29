# NagarNetra

# Database Design Document

## Part 1 — Core Database Foundation

---

## Document Information

**Document ID:** NN-DB-001

**Version:** 1.0

**Status:** Approved

Dependencies

* PRD
* SDS-001 → SDS-013

---

# 1. Database Engine

Development

```text
SQLite
```

Production

```text
PostgreSQL (Supabase)
```

ORM

```text
Django ORM
```

---

# 2. Database Naming Rules

Tables

snake_case

Fields

snake_case

Primary Keys

UUID

Foreign Keys

<model_name>_id

Indexes

idx_<table>_<field>

Unique Constraints

uq_<table>_<field>

---

# 3. Common Fields

Every major table must contain

```text
id (UUID)

created_at

updated_at
```

Optional

```text
created_by

updated_by

is_active
```

---

# 4. Authentication

Authentication uses

```text
Django User Model
```

No custom authentication model.

Extend using Profile model.

---

# 5. Table 1 — User

Model

```python
User
```

Provided by Django

---

Primary Key

UUID

---

Fields

```text
id

username

email

password

first_name

last_name

is_staff

is_superuser

is_active

last_login

date_joined
```

---

Indexes

```text
email

username
```

---

Relationships

```text
One User

↓

One Profile

One User

↓

Many Issues

One User

↓

Many Notifications

One User

↓

Many AI Conversations
```

---

# 6. Table 2 — Profile

Purpose

Store user information outside Django User model.

---

Model

```python
Profile
```

---

Primary Key

UUID

---

Fields

```text
id

user (OneToOne)

phone_number

profile_picture

role

theme

city

state

country

language

last_activity

created_at

updated_at
```

---

Role Enum

```text
Citizen

Authority

Admin
```

---

Theme Enum

```text
Light

Dark
```

---

Relationships

```text
Profile

↓

User

OneToOne
```

---

Indexes

```text
role

city

theme
```

---

Validation

```text
Phone Optional

Theme Default

Light

Role Required
```

---

# 7. Table 3 — Department

Purpose

Municipal departments responsible for resolving issues.

---

Model

```python
Department
```

---

Primary Key

UUID

---

Fields

```text
id

name

code

description

email

phone

is_active

created_at

updated_at
```

---

Example Departments

```text
Roads

Sanitation

Water Supply

Electricity

Drainage

Traffic

Parks

Public Works
```

---

Relationships

```text
Department

↓

Many Issues

Department

↓

Many Authorities
```

---

Indexes

```text
name

code
```

---

Validation

```text
Department Name Unique

Department Code Unique
```

---

# 8. User Role Mapping

Citizen

↓

Profile

↓

Role

Citizen

Authority

↓

Profile

↓

Role

Authority

Admin

↓

Profile

↓

Role

Admin

---

# 9. UUID Rules

Every application table

Uses UUID

Do NOT use AutoField

---

# 10. Timezone

Store

UTC

Convert

Frontend

Local Time

---

# 11. Cascade Rules

User Deleted

↓

Profile Deleted

Department Deleted

↓

Not Allowed

Issue Deleted

↓

Images Deleted

AI Analysis Deleted

History Deleted

Notifications Preserved

---

# 12. Database Constraints

Email Unique

Department Name Unique

Department Code Unique

One Profile Per User

UUID Required

---

# 13. Deliverables

After this section

Database contains

✓ User

✓ Profile

✓ Department

✓ UUID Structure

✓ Naming Convention

✓ Relationships

✓ Constraints

---

# End of Part 1

Next

Database Part 2

Issue

Issue Image

Location

AI Analysis

Issue History



# NagarNetra

# Database Design Document

## Part 2 — Issue Management Database

---

## Document Information

**Document ID:** NN-DB-002

**Version:** 1.0

**Status:** Approved

Dependencies

* NN-DB-001

---

# 1. Table 4 — Location

Purpose

Store geographical information for issues.

---

Model

```python
Location
```

---

Primary Key

UUID

---

Fields

```text
id

latitude

longitude

formatted_address

landmark

city

state

country

postal_code

created_at

updated_at
```

---

Relationships

```text
One Location

↓

Many Issues
```

---

Indexes

```text
city

state

postal_code
```

---

Validation

```text
Latitude

-90 → +90

Longitude

-180 → +180

Address Required
```

---

# 2. Table 5 — Issue

Purpose

Main civic issue table.

---

Model

```python
Issue
```

---

Primary Key

UUID

---

Fields

```text
id

issue_number

citizen

location

department

title

description

category

status

priority

severity

visibility

is_duplicate

duplicate_of

reported_at

resolved_at

created_at

updated_at
```

---

Issue Number Format

```text
NN-2026-000001
```

Automatically Generated

---

Category Enum

```text
Road Damage

Garbage

Street Light

Water Leakage

Drainage

Electric Pole

Illegal Dumping

Traffic Signal

Public Property Damage

Others
```

---

Status Enum

```text
Submitted

AI Analysed

Assigned

In Progress

Resolved

Rejected

Closed
```

---

Priority Enum

```text
Critical

High

Medium

Low
```

---

Severity Enum

```text
Critical

High

Medium

Low
```

---

Visibility Enum

```text
Public

Private
```

---

Relationships

```text
Issue

↓

Citizen

ManyToOne

Issue

↓

Department

ManyToOne

Issue

↓

Location

ManyToOne

Issue

↓

Many Images

Issue

↓

One AI Analysis

Issue

↓

Many Timeline Entries

Issue

↓

One Resolution

Issue

↓

Many Notifications
```

---

Indexes

```text
status

category

priority

severity

department

reported_at

issue_number
```

---

Validation

```text
Title Required

Description Required

Category Required

Location Required

Citizen Required
```

---

# 3. Table 6 — IssueImage

Purpose

Store uploaded issue images.

---

Model

```python
IssueImage
```

---

Primary Key

UUID

---

Fields

```text
id

issue

image

thumbnail

image_hash

mime_type

file_size

width

height

uploaded_at
```

---

Relationships

```text
Many Images

↓

One Issue
```

---

Indexes

```text
issue

image_hash
```

---

Validation

```text
JPEG

PNG

WEBP

Maximum 10 MB

Maximum 5 Images
```

---

# 4. Table 7 — AIAnalysis

Purpose

Store structured AI analysis.

---

Model

```python
AIAnalysis
```

---

Primary Key

UUID

---

Fields

```text
id

issue

provider

model

summary

classification

severity

priority

department

confidence

recommended_action

possible_duplicate

duplicate_issue

raw_response

latency_ms

token_usage

created_at
```

---

Relationships

```text
One Analysis

↓

One Issue
```

---

Indexes

```text
provider

classification

priority

severity

confidence
```

---

Validation

```text
Confidence

0 → 100

Provider Required

Summary Required
```

---

# 5. Table 8 — IssueHistory

Purpose

Maintain complete issue lifecycle.

---

Model

```python
IssueHistory
```

---

Primary Key

UUID

---

Fields

```text
id

issue

performed_by

old_status

new_status

remarks

attachment

created_at
```

---

Relationships

```text
Many History Entries

↓

One Issue
```

---

Indexes

```text
issue

new_status

created_at
```

---

Validation

```text
Status Required

User Required
```

---

# 6. Duplicate Detection

If AI identifies duplicate

```text
Current Issue

↓

duplicate_of

↓

Existing Issue UUID
```

Citizen sees

```text
Similar issue already exists nearby.

Do you still want to continue?
```

---

# 7. Soft Delete Rules

Issue

No

IssueImage

No

AIAnalysis

No

IssueHistory

No

Location

No

History must remain immutable.

---

# 8. Deliverables

After this section

Database contains

✓ Location

✓ Issue

✓ IssueImage

✓ AIAnalysis

✓ IssueHistory

✓ Issue Relationships

✓ Duplicate Support

✓ Lifecycle Tracking

---

# End of Part 2

Next

Database Part 3

Resolution

Notifications

AI Providers

AI Health

AI Requests

AI Responses

Audit Logs

System Settings


# NagarNetra

# Database Design Document

## Part 3 — AI, Notifications & Administration Database

---

## Document Information

**Document ID:** NN-DB-003

**Version:** 1.0

**Status:** Approved

Dependencies

* NN-DB-001
* NN-DB-002

---

# 1. Table 9 — Resolution

Purpose

Store final issue resolution details.

---

Model

```python
Resolution
```

---

Primary Key

UUID

---

Fields

```text
id

issue

resolved_by

resolution_notes

resolution_images

completion_time

citizen_feedback

feedback_rating

feedback_comment

created_at

updated_at
```

---

Relationships

```text
One Resolution

↓

One Issue
```

---

Indexes

```text
resolved_by

completion_time

feedback_rating
```

---

Validation

```text
Issue Required

Resolved By Required
```

---

# 2. Table 10 — Notification

Purpose

Store all notifications.

---

Model

```python
Notification
```

---

Primary Key

UUID

---

Fields

```text
id

recipient

issue

title

message

type

priority

is_read

read_at

created_at
```

---

Notification Types

```text
Issue Created

AI Completed

Assigned

Status Updated

Resolved

Rejected

System

Security
```

---

Relationships

```text
Many Notifications

↓

One User
```

---

Indexes

```text
recipient

is_read

type

priority

created_at
```

---

# 3. Table 11 — AIProvider

Purpose

Maintain registered AI providers.

---

Model

```python
AIProvider
```

---

Primary Key

UUID

---

Fields

```text
id

provider_name

provider_key

current_model

priority

enabled

status

daily_limit

hourly_limit

created_at

updated_at
```

---

Provider Status

```text
Healthy

Warning

Offline

Maintenance
```

---

Relationships

```text
One Provider

↓

Many Requests
```

---

Indexes

```text
provider_name

enabled

priority

status
```

---

# 4. Table 12 — AIHealth

Purpose

Monitor provider health.

---

Model

```python
AIHealth
```

---

Primary Key

UUID

---

Fields

```text
id

provider

average_latency

success_rate

failure_rate

last_success

last_failure

last_checked

status
```

---

Indexes

```text
provider

status
```

---

# 5. Table 13 — AIRequest

Purpose

Track every AI request.

---

Model

```python
AIRequest
```

---

Primary Key

UUID

---

Fields

```text
id

provider

issue

task

prompt_hash

image_hash

request_time

status

retry_count
```

---

Task Types

```text
Issue Analysis

Classification

Priority

Severity

Department

Duplicate Detection

Citizen Chat

Authority Chat
```

---

Indexes

```text
provider

task

status

request_time
```

---

# 6. Table 14 — AIResponse

Purpose

Store every AI response.

---

Model

```python
AIResponse
```

---

Primary Key

UUID

---

Fields

```text
id

request

provider

model

response_json

confidence

latency_ms

token_usage

status

created_at
```

---

Relationships

```text
One Response

↓

One Request
```

---

Indexes

```text
provider

status

created_at
```

---

# 7. Table 15 — AuditLog

Purpose

Track important system actions.

---

Model

```python
AuditLog
```

---

Primary Key

UUID

---

Fields

```text
id

user

action

module

target_id

ip_address

user_agent

status

created_at
```

---

Action Examples

```text
Login

Logout

Issue Created

Issue Updated

Issue Deleted

Provider Changed

Settings Updated

Role Changed
```

---

Indexes

```text
user

module

action

created_at
```

---

# 8. Table 16 — SystemSetting

Purpose

Store configurable platform settings.

---

Model

```python
SystemSetting
```

---

Primary Key

UUID

---

Fields

```text
id

setting_key

setting_value

description

updated_by

updated_at
```

---

Examples

```text
default_theme

maintenance_mode

default_provider

max_upload_size

max_images

dashboard_refresh_interval
```

---

# 9. Database Relationships

```text
User
│
├── Profile
├── Issue
├── Notification
├── AuditLog
│
Issue
│
├── Location
├── Department
├── IssueImage
├── AIAnalysis
├── IssueHistory
├── Resolution
│
AIProvider
│
├── AIHealth
├── AIRequest
├── AIResponse
```

---

# 10. Index Strategy

Create indexes for

```text
Foreign Keys

Status

Priority

Category

Department

Created At

Updated At

Issue Number

Provider

Task

Recipient
```

---

# 11. Migration Strategy

Development

```text
SQLite
```

Production

```text
Supabase PostgreSQL
```

Migration

```text
makemigrations

migrate

pg_dump

restore
```

---

# 12. Backup Strategy

Daily Database Backup

Weekly Full Backup

Monthly Archive

Audit Logs Never Deleted

---

# 13. Database Performance

UUID Primary Keys

Indexed Foreign Keys

Pagination

Optimized Queries

select_related()

prefetch_related()

Connection Pooling (Production)

---

# 14. Database Security

Parameterized Queries

Django ORM Only

No Raw SQL

Encrypted Environment Variables

Restricted Admin Access

Audit Logging

---

# 15. Database Deliverables

Complete Schema

16 Core Tables

UUID Primary Keys

Relationships

Indexes

Constraints

Production Ready

SQLite Compatible

PostgreSQL Compatible

---

# Acceptance Criteria

✓ All Tables Defined

✓ Relationships Complete

✓ UUID Used

✓ Indexes Planned

✓ Audit Logging Supported

✓ AI Tables Ready

✓ Notification Tables Ready

✓ Production Migration Ready

---

**End of Database Design**

**Next Document**

**06_API_Specification.md**
