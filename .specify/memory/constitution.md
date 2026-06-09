# ⚖️ speckit.constitution — MediBridge Project Principles

> **Step 2 of the 7-Step Workflow**
> This document defines HOW we build MediBridge. It governs every technical and design decision made in this project. All contributors must read and follow this constitution before writing a single line of code.

---

## 1. Mission Statement

MediBridge exists to save lives by making critical health information instantly accessible in emergencies — while giving patients full control over their own data.

Every decision made in this project must answer yes to: **"Does this make the emergency case faster, safer, or clearer?"**

---

## 2. Core Principles

### P-01 — Emergency First
The emergency view (`/emergency/<token>`) is the most important page in the system. It must:
- Load in under 2 seconds on 4G
- Require zero authentication
- Never crash, regardless of DB state
- Degrade gracefully: partial data is better than no page

### P-02 — Privacy by Default
- No PII is ever placed in a URL, query string, or log that is publicly visible
- QR tokens are cryptographically random — never guessable
- Scan logs are visible only to the owning patient
- Privacy toggles default to ON — the patient must explicitly choose to hide data, not show it

### P-03 — Patient Ownership
- Patients control what their QR shows, for how long, and who can generate records
- Doctors can read and add — they cannot delete patient profiles
- No field is mandatory except email + password at registration

### P-04 — Simplicity Over Cleverness
- A new patient must complete setup in under 5 minutes
- No feature should require reading a manual to use
- Error messages say what went wrong and how to fix it — never just "Error 500"

### P-05 — Advisory Warnings, Never Blockers
- Allergy conflict warnings are shown prominently but never prevent saving
- Expired QR shows the expiry message — it does not silently fail or show wrong data
- The system informs; the human decides

---

## 3. Coding Standards

### 3.1 Python / FastAPI

```python
# ✅ Good — clear name, type hint, docstring
async def get_patient_by_token(token: str, db: Session) -> Patient | None:
    """Return the patient linked to this QR token, or None if expired/missing."""
    ...

# ❌ Bad — abbreviations, no types
async def get_pt(t, d):
    ...
```

- Use `async def` for all FastAPI route handlers
- Type-hint every function signature
- One router per module: `routers/auth.py`, `routers/patient.py`, `routers/doctor.py`, `routers/emergency.py`
- No business logic in route handlers — extract into service functions or utilities
- Use SQLAlchemy ORM; no raw SQL strings
- Wrap all DB calls that could fail in `try/except` with meaningful error handling
- Never store secrets in source code — use environment variables

### 3.2 File & Folder Naming

```
routers/          snake_case.py
templates/        snake_case.html
static/css/       kebab-case.css
static/js/        kebab-case.js
specs/            NNN-feature-name/
```

### 3.3 HTML / Jinja2 Templates

- All templates extend `base.html`
- Exception: standalone pages that must work without a logged-in user (`login.html`, `register.html`, `emergency_view.html`)
- No inline `style=` attributes for layout — use CSS classes
- Every `<form>` has `novalidate` + server-side validation
- Every interactive element has an `aria-label` or meaningful text
- Images have `alt` attributes

### 3.4 CSS

- Single stylesheet: `static/css/style.css`
- CSS custom properties (variables) for all colours, radii, and shadows — defined in `:root`
- Mobile-first: base styles are mobile, `@media (min-width: 640px)` adds desktop layout
- No `!important` except for utility overrides
- BEM-adjacent naming: `.timeline-card`, `.timeline-card__meta`, `.timeline-card--alert`

### 3.5 JavaScript

- Vanilla JS only — no jQuery, no framework in templates
- All JS in `static/js/main.js` unless a page needs isolated logic
- No `document.write()`
- Use `addEventListener`, not `onclick="..."` attributes (except `onclick` for simple one-liners in templates)
- All DOM queries guarded: `const el = document.getElementById('x'); if (el) { ... }`

---

## 4. Security Rules

| Rule | Enforcement |
|---|---|
| Passwords hashed with bcrypt | `passlib[bcrypt]` — never use `md5` or `sha1` |
| QR tokens use `secrets.token_urlsafe(16)` | Never use `uuid4()` or sequential IDs |
| No PII in URLs | Tokens only — no `?patient_id=42` in public routes |
| Parameterised queries only | SQLAlchemy ORM enforces this |
| JWT signed with `HS256` + secret from env | Never hardcode `SECRET_KEY` in committed code |
| Session cookies: `httponly=True` | Set in every `set_cookie()` call |
| Emergency page: no auth required | But every access is logged |

---

## 5. Quality Rules

### 5.1 Definition of Done

A feature is complete when:
- [ ] It matches its acceptance criteria in `specs/001-medibridge-core/spec.md`
- [ ] It works on mobile (375px viewport)
- [ ] Error states are handled and user-facing messages are clear
- [ ] No `print()` debug statements left in code
- [ ] No hardcoded secrets, credentials, or absolute paths

### 5.2 Commit Quality

```
feat: generate time-limited QR token on demand
fix: prevent duplicate scan_log inserts on retry
docs: add privacy toggle explanation to user manual
refactor: extract allergy check into allergy_checker.py
test: add edge case for expired QR token lookup
```

- Conventional Commits format (type: short description)
- One logical change per commit
- No "WIP" or "misc" commit messages in main branch

### 5.3 Code Review Checklist

Before merging any PR:
- [ ] No business logic in route handler
- [ ] DB session closed properly (use `Depends(get_db)`)
- [ ] All new routes have a corresponding template
- [ ] Privacy-sensitive routes check `user.role` before proceeding
- [ ] Emergency view gracefully handles expired token and DB failure

---

## 6. Design System Rules

- **Palette**: Teal (`#0d9488`) primary, Slate greys for text/borders, Red for alerts/blood group, Amber for warnings
- **Typography**: `DM Sans` for display/headings, `Inter` for body
- **Spacing**: 4px base unit — use multiples: `4, 8, 12, 16, 24, 32, 48px`
- **Border radius**: `6px` small, `10px` medium, `16px` large, `24px` card
- **No Bootstrap** — custom CSS only (keeps bundle lean for emergency page speed)
- **Icons**: Unicode emoji for hackathon speed — no icon font CDN required

---

## 7. What We Don't Build (v1 Constraints)

These are not failures — they are deliberate scope boundaries:

| Not in scope | Why |
|---|---|
| SMS/push notifications | Requires paid API; out of scope |
| Drug interaction API | String matching is good enough for v1 |
| Two-factor authentication | Adds complexity beyond hackathon scope |
| FHIR / HL7 compliance | Enterprise requirement, v3+ |
| Native mobile app | PWA behaviour from responsive web is sufficient |
| Admin panel | No multi-tenant management needed in v1 |
| Rate limiting | Logged but not blocked in v1; v2 feature |

---

## 8. Revision History

| Version | Date | Change |
|---|---|---|
| 1.0 | Jun 2026 | Initial constitution — established for hackathon sprint |
