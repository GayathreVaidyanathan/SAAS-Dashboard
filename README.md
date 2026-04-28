# 📊 SaaS Analytics Dashboard

A production-grade SaaS analytics dashboard built with Next.js 14, TypeScript, FastAPI, and MongoDB. Features real-time metrics, interactive charts, user management, and activity tracking.

## Features
- 📈 Revenue overview with area charts (revenue, expenses, profit)
- 👥 User growth bar charts
- 🌍 Traffic sources pie chart
- 💰 Stats cards with growth indicators
- 📋 User management table with plan and status badges
- 🔔 Recent activity feed
- 🎨 Clean modern UI with shadcn/ui components
- 📱 Fully responsive layout

## Tech Stack
| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14 + TypeScript |
| Styling | Tailwind CSS + shadcn/ui |
| Charts | Recharts |
| Backend | FastAPI + Uvicorn |
| Database | MongoDB + Motor (async) |
| Data Generation | Faker |

## Getting Started

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Seed the database with fake data
python seed.py

# Start the API server
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000` in your browser.

### Environment Variables
Create a `.env` file in the backend folder:
MONGO_URI=mongodb://localhost:27017
DB_NAME=saas_dashboard

## Project Structure
saas-dashboard/
├── backend/
│   ├── main.py        # FastAPI routes
│   ├── seed.py        # Database seeder
│   └── requirements.txt
└── frontend/
├── app/
│   ├── dashboard/
│   │   └── page.tsx    # Main dashboard page
│   └── layout.tsx
├── components/
│   ├── charts/
│   │   ├── RevenueChart.tsx
│   │   ├── UserGrowthChart.tsx
│   │   └── TrafficChart.tsx
│   ├── Navbar.tsx
│   ├── StatsCard.tsx
│   ├── RecentActivity.tsx
│   └── UsersTable.tsx
└── lib/
├── api.ts      # API calls
└── types.ts    # TypeScript types

## API Endpoints
| Endpoint | Description |
|----------|-------------|
| GET /api/stats | Overall stats (revenue, users, orders) |
| GET /api/revenue | Monthly revenue data |
| GET /api/user-growth | Monthly user growth |
| GET /api/traffic | Traffic sources |
| GET /api/users | User list |
| GET /api/activity | Recent activity feed |