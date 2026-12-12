# Borakai — Backend API & Admin Panel

Backend REST API and staff admin dashboard for **Borakai**, a full-stack restaurant ordering platform.

- **Live Storefront:** https://borakai-react.vercel.app
- **Frontend Repository:** https://github.com/Khasanov01/borakai-react

## What It Does
- **Customer REST API:** User signup/login with JWT `HttpOnly` cookies (`bcrypt` password hashing), menu browsing with search/category filtering, unique per-user product view tracking, and order creation/status updates.
- **Staff Admin Dashboard (`/admin`):** Server-rendered admin panel (Jinja2) with session authentication for managing dishes, media uploads, customer accounts, and orders.
- **Relational Data Layer:** MySQL database managed through Prisma Client Python with structured models for members, products, orders, order items, and views.

## Tech Stack
- **Backend:** Python 3.11, FastAPI, Uvicorn
- **Database & ORM:** MySQL (Aiven Cloud), Prisma Client Python
- **Auth & Security:** JWT (`HttpOnly` cookies), Starlette SessionMiddleware, `bcrypt`, env-driven CORS
- **Admin UI:** Jinja2 templates + static assets
- **Hosting:** Render (backend) + Vercel (React frontend)

## Project Structure
```text
borakai/
├── app/
│   ├── controllers/      # Route handlers (member, product, order, restaurant)
│   ├── services/         # Business logic & auth helpers
│   ├── schemas/          # Pydantic request/response models
│   ├── prisma/           # Prisma schema & client setup
│   ├── router.py         # Customer API routes
│   ├── router_admin.py   # Admin SSR routes (/admin)
│   └── main.py           # FastAPI entry point & middleware
├── templates/            # Admin dashboard HTML templates
├── static/               # Admin dashboard CSS/JS assets
└── requirements.txt
```

## Local Setup

1. **Create environment & install dependencies**
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure environment variables**
   Copy `.env.example` to `.env` and fill in your MySQL `DATABASE_URL` and secrets:
   ```bash
   cp .env.example .env
   ```

3. **Generate Prisma client & run migrations**
   ```bash
   prisma generate --schema=app/prisma/schema.prisma
   prisma migrate deploy --schema=app/prisma/schema.prisma
   ```

4. **Start the server**
   ```bash
   uvicorn app.main:app --reload --port 5000
   ```
   Interactive API docs will be available at `http://localhost:5000/docs`.
