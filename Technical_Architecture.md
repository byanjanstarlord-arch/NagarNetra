# NagarNetra

# Technical Architecture

---

## Technology Stack

Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- GSAP
- Chart.js

Backend
- Django
- Django REST Framework

Database
- SQLite (Development)
- PostgreSQL / Supabase (Production)

Authentication
- Django Authentication
- Google OAuth

Maps
- Google Maps JavaScript API

AI
- Gemini
- OpenRouter
- Groq

Storage
- Local Media
- Cloudinary (Production)

---

## Project Structure

nagarnetra/

config/

apps/
    authentication/
    landing/
    citizen/
    authority/
    issues/
    analytics/
    notifications/
    ai_core/
    admin_panel/
    common/

templates/

static/
    css/
    js/
    images/
    icons/
    fonts/

media/

services/

logs/

requirements.txt

manage.py

---

## Request Flow

Browser

↓

URL

↓

View

↓

Service

↓

Model

↓

Database

↓

Response

Never place business logic inside Views.

---

## AI Request Flow

Citizen Upload

↓

Validation

↓

AI Manager

↓

Provider Selector

↓

Gemini

↓

Fail

↓

OpenRouter

↓

Fail

↓

Groq

↓

Response Validator

↓

Save Database

↓

Return Result

---

## Authentication Flow

Login

↓

Django Authentication

↓

Profile

↓

Role

↓

Citizen Dashboard

Authority Dashboard

Admin Dashboard

---

## Issue Flow

Citizen Reports Issue

↓

Upload Images

↓

Location

↓

AI Analysis

↓

Issue Created

↓

Authority Assigned

↓

Status Updates

↓

Resolution

↓

Citizen Feedback

---

## Notification Flow

System Event

↓

Notification Service

↓

Database

↓

Toast

↓

Notification Center

↓

Future WebSocket

---

## Service Layer

authentication_service

issue_service

dashboard_service

notification_service

analytics_service

ai_service

provider_service

system_service

No business logic in Views.

---

## AI Core

AIManager

↓

Provider Selector

↓

Health Monitor

↓

Prompt Manager

↓

Response Validator

↓

Logger

↓

Cache

---

## Database

User

↓

Profile

↓

Issue

↓

Location

↓

Department

↓

IssueImage

↓

AIAnalysis

↓

IssueHistory

↓

Resolution

↓

Notification

↓

AIProvider

↓

AIHealth

↓

AIRequest

↓

AIResponse

↓

AuditLog

---

## Static Architecture

CSS

JS

Images

Fonts

Icons

Animations

---

## Templates

base.html

components/

landing/

authentication/

citizen/

authority/

issues/

analytics/

admin/

notifications/

---

## Security

CSRF

Role Validation

Permission Validation

Input Validation

Secure Uploads

Environment Variables

Audit Logs

---

## Performance

Lazy Loading

Pagination

Caching

Optimized Queries

Image Compression

Async Ready

---

## Deployment

Development

SQLite

↓

Production

Supabase PostgreSQL

Cloudinary

Railway

Custom Domain

HTTPS

---

## Coding Rules

Views → Services → Models

Reusable Components

Reusable CSS

Reusable JS

No Inline CSS

No Inline JavaScript

No Hardcoded API Keys

Server-side AI Calls Only

---

## Deliverables

✓ Modular Django Architecture

✓ Service Layer

✓ AI Architecture

✓ Authentication Flow

✓ Notification Flow

✓ Production Ready Structure