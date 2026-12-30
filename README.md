<div align="center">
  <h1>🔐 Django Register &amp; Login System (RLS)</h1>
  <p>A secure, modern Django authentication system with registration, email activation tokens, login/logout flows, and a responsive Bootstrap 5 UI.</p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Django-5.1-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
    <img src="https://img.shields.io/badge/Bootstrap-5.3.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Bootstrap 5" />
    <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="MIT License" />
  </p>
</div>

---

## ✨ Features

- **User Registration** — Server-side validation for username format, case-insensitive uniqueness, email format, password strength (min 8 chars), and password confirmation
- **One-Time Email Activation** — `uidb64` + `PasswordResetTokenGenerator` tokens invalidated automatically after activation (`user.is_active`)
- **Modern Auth UI** — Unified Bootstrap 5.3.3 glassmorphic cards with grid/radial background, inline password matching feedback, and password visibility toggle
- **Secure Sessions & Sign-Out** — Inactive-account detection on login and CSRF-protected `POST` sign-out
- **Developer-Friendly Email** — Automatically falls back to Django's console email backend when SMTP env vars are unset
- **Environment Configuration** — Reads `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, and SMTP credentials from `.env`

---

## 🗂️ Project Structure

```text
Django-Register-Login-System/
├── RLS/                      # Django project settings & root URLs
├── authentication/           # Views, URLs, activation token generator & tests
├── Templates/authentication/ # Bootstrap 5.3.3 templates (index, register, signin)
├── .env.example              # Environment variable template
├── requirements.txt          # Python dependencies
└── manage.py
```

---

## 🚀 Quick Start

```bash
git clone https://github.com/MohannadBassem/Django-Register-Login-System.git
cd Django-Register-Login-System

python -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env           # On Windows: copy .env.example .env

python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`. When SMTP settings are omitted, activation links are printed straight to your terminal.

---

## 🧪 Running Tests

```bash
python manage.py test
```

Includes automated coverage for mismatched password rejection and the full `register → blocked inactive login → email activate → signin → signout` flow.

---

## 📄 License

Distributed under the **MIT License** — see [LICENSE](LICENSE).
