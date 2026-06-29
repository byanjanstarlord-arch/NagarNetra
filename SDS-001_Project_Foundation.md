# NagarNetra

# Software Design Specification

# SDS-001 – Project Foundation

---

## Document Information

**Document ID:** NN-SDS-001

**Version:** 1.0

**Status:** Approved

**Module:** Project Foundation

**Dependencies**

* NN-MASTER-000
* NN-VISION-001
* NN-PRD-002

---

# 1. Technology Stack

## Backend

* Django
* Django REST Framework

---

## Frontend

* Django Templates
* HTML5
* CSS3
* Vanilla JavaScript
* GSAP
* Chart.js

---

## Database

Development

SQLite

Production

PostgreSQL (Supabase)

---

## Authentication

* Django Authentication
* Google OAuth

---

## AI Providers

* Gemini
* OpenRouter
* Groq

---

## Maps

Google Maps JavaScript API

---

## Storage

Development

MEDIA_ROOT

Production

Cloudinary / Supabase Storage

---

# 2. Project Structure

```text
nagarnetra/

manage.py

requirements.txt

.env

.gitignore

README.md

logs/

media/

static/

templates/

apps/

config/
```

---

# 3. Django Apps

Create the following apps.

```text
authentication

landing

citizen

authority

admin_panel

analytics

notifications

maps

issues

ai_core

common
```

Each app must remain independent.

No cross-app business logic.

---

# 4. Static Structure

```text
static/

css/

js/

images/

icons/

fonts/

animations/

vendor/
```

---

# 5. Template Structure

```text
templates/

base/

components/

landing/

authentication/

citizen/

authority/

admin/

analytics/

errors/
```

---

# 6. Component Structure

Reusable components only.

```text
navbar

sidebar

footer

buttons

cards

tables

forms

modals

toast

loader

theme_toggle

netra_eye

breadcrumbs

pagination

searchbar
```

No duplicate components.

---

# 7. CSS Structure

```text
base.css

variables.css

typography.css

layout.css

buttons.css

cards.css

forms.css

tables.css

animations.css

utilities.css

responsive.css
```

Every page imports only required files.

---

# 8. JavaScript Structure

```text
theme.js

animations.js

navbar.js

sidebar.js

modal.js

toast.js

loader.js

charts.js

maps.js

notifications.js

common.js
```

Feature-specific JavaScript stays inside feature folders.

---

# 9. Base Template

Every page extends

```text
base.html
```

Base template contains

* Meta Tags
* Navbar
* Sidebar Placeholder
* Theme Engine
* Toast Container
* Loader
* Footer
* Global Scripts
* Global Styles

No page duplicates these components.

---

# 10. Theme System

Supported Themes

* Light
* Dark

Theme stored using

Local Storage

Attribute

```text
data-theme="light"

data-theme="dark"
```

No separate CSS files for themes.

Only CSS variables.

---

# 11. Netra Theme Toggle

Global component.

Visible on every authenticated page.

Optional on Landing Page.

Features

* Eye Animation
* Theme Switch
* Local Storage
* Smooth Transition
* GSAP Animation

---

# 12. Configuration

All secrets stored in

```text
.env
```

Required Variables

```text
SECRET_KEY

DEBUG

ALLOWED_HOSTS

DATABASE_URL

GOOGLE_CLIENT_ID

GOOGLE_CLIENT_SECRET

GOOGLE_MAPS_KEY

GEMINI_API_KEY

OPENROUTER_API_KEY

GROQ_API_KEY

MEDIA_URL

MEDIA_ROOT
```

No hardcoded secrets.

---

# 13. Logging

Create

```text
logs/

application.log

ai.log

security.log

errors.log
```

---

# 14. Media Structure

```text
media/

issues/

profiles/

resolutions/

temp/
```

Uploaded files must never be stored inside static.

---

# 15. Services Structure

Business logic must not exist inside Views.

Create

```text
services/

issue_service.py

user_service.py

notification_service.py

analytics_service.py

map_service.py

theme_service.py
```

AI services remain inside ai_core.

---

# 16. AI Core Structure

```text
ai_core/

providers/

manager.py

router.py

validator.py

health.py

prompts.py

cache.py

utils.py
```

Providers

```text
gemini.py

openrouter.py

groq.py

base_provider.py
```

No direct provider calls outside ai_core.

---

# 17. URL Structure

Each app owns its own urls.py

Main urls.py only includes app routes.

Example

```text
/

login/

dashboard/

report/

authority/

analytics/

admin/

settings/

profile/
```

---

# 18. Naming Rules

Models

PascalCase

Views

snake_case

Templates

snake_case

JavaScript

camelCase

CSS Classes

kebab-case

IDs

kebab-case

Environment Variables

UPPER_CASE

---

# 19. Build Rules

Every page must

* Extend base.html
* Support Light Theme
* Support Dark Theme
* Be Responsive
* Use reusable components
* Use shared CSS variables

No inline CSS.

No inline JavaScript.

---

# 20. Architecture Rules

Views

↓

Services

↓

Models

↓

AI Manager

↓

Provider

No exceptions.

---

# 21. Performance Rules

* Lazy load images
* Compress uploads
* Minimize JavaScript
* Cache static files
* Optimize database queries
* Paginate large tables

---

# 22. Security Rules

* CSRF Enabled
* Django Authentication
* Google OAuth
* Secure Media Upload
* Validate Images
* Environment Variables
* Role-Based Permissions

---

# 23. Deliverables

After implementing this specification, the project must contain

* Complete Django structure
* All apps
* Base template
* Static architecture
* Template architecture
* Service layer
* AI Core
* Theme engine placeholder
* Logging
* Media handling
* Environment configuration

No feature pages are implemented yet.

This specification establishes the project foundation only.

---

# Acceptance Criteria

✓ Django project created

✓ Folder structure completed

✓ Apps created

✓ Base template available

✓ Static structure completed

✓ Theme engine ready

✓ AI Core initialized

✓ Services initialized

✓ Logging configured

✓ Media configured

✓ Environment variables configured

---

**End of Document**

**Next Document**

**SDS-002 – Design System**
