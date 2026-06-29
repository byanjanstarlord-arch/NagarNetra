# NagarNetra

# Development Rules

---

# Project Rules

- Follow all PRD, SDS, Database, API and Architecture documents.
- Do not create new features unless specified.
- Do not remove existing functionality.
- Keep the codebase modular.

---

# Architecture Rules

Views → Services → Models

Never bypass the service layer.

Business logic must never exist inside Views.

AI providers must never be called directly outside AI Manager.

One responsibility per module.

No circular imports.

---

# Django Rules

One app = One responsibility.

Every app must contain

models.py

views.py

urls.py

services.py

forms.py

admin.py

tests.py

apps.py

---

# Database Rules

Use Django ORM only.

No Raw SQL.

UUID primary keys.

Foreign keys for relationships.

Indexes on searchable fields.

Migrations required for every schema change.

---

# Service Layer Rules

Business logic belongs only inside services.

Views only

Receive Request

↓

Validate

↓

Call Service

↓

Return Response

Never access models directly from templates.

---

# Authentication Rules

Use Django Authentication.

Google OAuth only.

Role based access.

Citizen

Authority

Admin

Never trust frontend permissions.

Always validate permissions in backend.

---

# AI Rules

All AI requests must pass through AI Manager.

Never call Gemini directly.

Never call OpenRouter directly.

Never call Groq directly.

Never hardcode AI responses.

Never fake AI output.

Validate every AI response.

Retry failed requests.

Switch provider automatically.

Log every AI request.

---

# API Rules

REST API only.

Use Versioning

/api/v1/

Standard response format

{
success,
message,
data,
errors
}

Validate every request.

Return proper HTTP status codes.

---

# UI Rules

Every page must support

Light Theme

Dark Theme

Use CSS Variables.

No duplicate components.

Responsive by default.

Use reusable layouts.

---

# CSS Rules

No inline CSS.

No duplicated styles.

Use variables.css.

Component based styling.

Responsive first.

---

# JavaScript Rules

No inline JavaScript.

Use ES6 modules.

Separate files by feature.

No duplicated code.

---

# HTML Rules

Semantic HTML.

Accessible forms.

ARIA labels where required.

Unique IDs.

---

# Component Rules

Reusable.

Independent.

No duplicated implementation.

Shared components only.

---

# Animation Rules

GSAP only.

Smooth transitions.

Do not over animate.

Maximum animation

700ms

---

# Forms

Frontend validation.

Backend validation.

Never trust frontend.

Display validation messages.

---

# Upload Rules

Validate image type.

Validate image size.

Compress before upload.

Store in media/.

Never store uploads in static/.

---

# Security Rules

CSRF enabled.

Environment variables only.

Sanitize inputs.

Escape output.

Validate uploads.

Role validation.

Permission validation.

Audit important actions.

---

# Logging Rules

Log

Authentication

AI

Errors

System

Admin Actions

Never log passwords.

Never log API keys.

---

# Error Handling

Never expose stack traces.

Friendly error messages.

Log detailed errors internally.

---

# Performance Rules

Lazy loading.

Pagination.

Caching.

Image optimization.

Database optimization.

Use select_related().

Use prefetch_related().

---

# Maps

Google Maps only.

Load lazily.

Cluster markers.

---

# Charts

Chart.js only.

Theme aware.

Responsive.

---

# Notifications

Store in database.

Toast for UI.

Future ready for WebSockets.

---

# File Naming

snake_case

Python files

snake_case

Templates

kebab-case

CSS classes

camelCase

JavaScript variables

PascalCase

Python classes

UPPER_CASE

Constants

---

# Git Rules

Meaningful commits.

Feature branches.

No direct commits to main.

---

# Testing Rules

Test every service.

Test every API.

Test authentication.

Test permissions.

Test AI failover.

---

# Code Quality

Readable.

Modular.

Reusable.

Documented.

No dead code.

No commented-out code.

No duplicate logic.

---

# Deployment Rules

Development

SQLite

Production

PostgreSQL

Cloudinary

Railway

HTTPS

Environment Variables

---

# Project Completion Checklist

✓ Responsive

✓ Accessible

✓ Theme Support

✓ AI Working

✓ Authentication Working

✓ APIs Working

✓ Database Optimized

✓ Secure

✓ Production Ready

---

# Non-Negotiable Rules

❌ No React

❌ No TypeScript

❌ No Bootstrap

❌ No jQuery

❌ No Inline CSS

❌ No Inline JS

❌ No Hardcoded Secrets

❌ No Business Logic in Views

❌ No Direct AI Provider Calls

❌ No Fake AI Responses

❌ No Duplicate Components

❌ No Duplicate CSS

❌ No Duplicate JavaScript

---

# End of Document