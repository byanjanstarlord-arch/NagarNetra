# NagarNetra

# Software Design Specification

# SDS-005 – Authentication System

---

## Document Information

**Document ID:** NN-SDS-005

**Version:** 1.0

**Status:** Approved

**Module:** Authentication

Dependencies

* SDS-001
* SDS-002
* SDS-003

---

# 1. Django App

```text
authentication
```

---

# 2. Routes

```text
/login/

/register/

/logout/

/forgot-password/

/reset-password/

/google/login/

/google/callback/
```

---

# 3. Templates

```text
templates/authentication/

login.html

register.html

forgot_password.html

reset_password.html
```

---

# 4. CSS

```text
authentication.css

forms.css

responsive.css
```

---

# 5. JavaScript

```text
authentication.js

validation.js

theme.js
```

---

# 6. Authentication Methods

* Email + Password

* Google OAuth

---

# 7. User Roles

Citizen

Authority

Admin

Default

Citizen

---

# 8. Registration Form

Fields

Full Name

Email

Password

Confirm Password

Accept Terms

Register Button

Google Sign In Button

Already Have Account

---

# 9. Login Form

Fields

Email

Password

Remember Me

Forgot Password

Login Button

Google Sign In

Register Link

---

# 10. Forgot Password

Fields

Email

Submit

Success Message

---

# 11. Reset Password

Fields

New Password

Confirm Password

Reset Button

---

# 12. Password Rules

Minimum

8 Characters

Require

Uppercase

Lowercase

Number

Special Character

Passwords Must Match

---

# 13. Google Login

Google OAuth

Role

Citizen

If Email Exists

Login

Else

Create Account

---

# 14. Database Models

Use

Django User

Create

```text
Profile
```

Fields

User

Avatar

Phone

Role

Theme

Created At

Updated At

---

# 15. Theme

Remember Theme

From Profile

Fallback

Local Storage

---

# 16. Services

```text
authentication/services/

auth_service.py

google_service.py

profile_service.py
```

---

# 17. Views

```text
login_view

register_view

logout_view

forgot_password_view

reset_password_view

google_login_view

google_callback_view
```

---

# 18. URLs

```python
/login/

/register/

/logout/

/forgot-password/

/reset-password/

/google/login/

/google/callback/
```

---

# 19. Forms

```text
LoginForm

RegistrationForm

ForgotPasswordForm

ResetPasswordForm
```

---

# 20. Validation

Email Required

Unique Email

Strong Password

Password Match

Terms Accepted

---

# 21. Success Flow

Register

↓

Create User

↓

Create Profile

↓

Login

↓

Redirect Dashboard

---

# 22. Login Flow

Email

↓

Validate

↓

Authenticate

↓

Load Profile

↓

Redirect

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

# 23. Error Flow

Invalid Email

↓

Show Error

Wrong Password

↓

Show Error

Google Failure

↓

Retry

Server Error

↓

Toast Notification

---

# 24. Components

Navbar

Theme Toggle

Card

Input

Password Toggle

Buttons

Toast

Loader

---

# 25. Animations

Card Fade

Input Focus

Button Hover

Form Transition

Netra Toggle

---

# 26. Security

CSRF

Django Session

Password Hashing

Rate Limit Login

Secure Cookies

Validate Redirect URLs

---

# 27. Notifications

Registration Success

Password Changed

Login Failed

Logout Success

---

# 28. Responsive

Desktop

Tablet

Mobile

Single Column Layout

---

# 29. Acceptance Criteria

✓ Register User

✓ Google Login

✓ Email Login

✓ Logout

✓ Password Reset

✓ Role Redirect

✓ Theme Loaded

✓ Responsive

✓ Secure Authentication

---

# Deliverables

Authentication App

Authentication Templates

Authentication Forms

Authentication Services

Profile Model

Google OAuth

Theme Integration

---

**End of Document**

**Next**

**SDS-006 – Citizen Dashboard**
