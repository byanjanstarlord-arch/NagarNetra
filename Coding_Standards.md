# NagarNetra

# Coding Standards

---

# General

- Write clean, readable code.
- Follow PEP 8 for Python.
- Follow semantic HTML.
- Keep CSS modular.
- Keep JavaScript modular.
- Do not duplicate logic.
- Keep files small and maintainable.

---

# Python

- Follow PEP 8.
- Use snake_case for functions and variables.
- Use PascalCase for classes.
- Constants in UPPER_CASE.
- Maximum line length: 100.
- Use type hints where appropriate.
- Use docstrings for services and utilities.
- Avoid nested conditionals where possible.

---

# Django

Views

- Receive request
- Validate input
- Call service
- Return response

Services

- Business logic only.

Models

- Database logic only.

Forms

- Validation only.

Templates

- Presentation only.

---

# HTML

- HTML5 only.
- Semantic tags.
- One H1 per page.
- Proper heading hierarchy.
- Accessible forms.
- Accessible images.
- Unique IDs.
- Meaningful class names.

---

# CSS

Use

variables.css

Component based styling.

Naming

kebab-case

Example

```css
issue-card

dashboard-header

priority-badge
```

No inline CSS.

No !important unless absolutely necessary.

Use CSS variables.

---

# JavaScript

Use ES6.

Use modules.

Use camelCase.

Example

```javascript
loadDashboard()

updateTheme()

submitIssue()
```

Avoid global variables.

Separate business logic into modules.

No inline JavaScript.

---

# File Naming

Python

snake_case.py

Templates

snake_case.html

CSS

kebab-case.css

JavaScript

camelCase.js

Images

kebab-case.webp

---

# Folder Naming

snake_case

Example

authentication

citizen

authority

notifications

---

# Variables

Python

snake_case

JavaScript

camelCase

CSS

--primary-color

---

# Functions

Small.

Reusable.

Single responsibility.

Return early.

No deeply nested code.

---

# Classes

One responsibility.

Small methods.

Meaningful names.

---

# Comments

Explain why.

Do not explain obvious code.

Use TODO only when necessary.

Remove unused comments.

---

# Imports

Standard Library

↓

Third Party

↓

Project Imports

Separate with one blank line.

---

# Error Handling

Never ignore exceptions.

Catch specific exceptions.

Log errors.

Return user-friendly messages.

---

# Logging

Use Python logging.

Never use print() in production.

Never log passwords.

Never log API keys.

---

# Database

Use Django ORM.

No raw SQL.

Optimize queries.

Use

select_related()

prefetch_related()

when appropriate.

---

# APIs

RESTful.

Return JSON.

Use proper HTTP status codes.

Validate input.

Return consistent responses.

---

# Security

Validate every request.

Escape output.

Sanitize input.

CSRF enabled.

Environment variables only.

No secrets in code.

---

# Performance

Optimize database queries.

Lazy load images.

Compress uploads.

Paginate lists.

Cache expensive operations.

---

# Accessibility

Keyboard navigation.

ARIA labels.

Visible focus.

WCAG AA.

---

# Responsive

Desktop

Laptop

Tablet

Mobile

Test every page.

---

# Git Commit Format

feat:

fix:

refactor:

docs:

style:

test:

chore:

---

# Pull Request Checklist

✓ Builds successfully

✓ No lint errors

✓ Responsive

✓ Theme compatible

✓ No console errors

✓ No duplicate code

✓ Services used correctly

✓ Documentation updated

---

# Code Review Checklist

✓ Naming follows standards

✓ Services used

✓ Validation present

✓ Security checked

✓ Responsive

✓ Accessible

✓ Performance considered

✓ No hardcoded values

✓ No duplicate logic

---

# End of Document