# Django Register & Login System (RLS)

A clean, secure Django authentication system featuring user registration, email verification tokens, login/logout flows, and a responsive Bootstrap 5 UI.

## Features

- User registration with server-side validation (username format, uniqueness, email validation, password strength, confirmation check)
- One-time email activation tokens (`uidb64` + `PasswordResetTokenGenerator`)
- Secure sign-in with inactive-account detection and password visibility toggle
- CSRF-protected sign-out
- Automatic console email backend fallback for local development when SMTP is not configured
- Environment-based configuration via `.env`

## Quick Start

```bash
git clone https://github.com/MohannadBassem/Django-Register-Login-System.git
cd Django-Register-Login-System
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env       # On Windows: copy .env.example .env
python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`. When SMTP credentials are unset, activation links are printed directly to the terminal console.

## Running Tests

```bash
python manage.py test
```

## License

MIT License — see [LICENSE](LICENSE).
