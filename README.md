# PantryIQ

**AI-powered client intake tool for food banks and social service organizations.**

PantryIQ helps food bank staff do in seconds what used to take 20 minutes. Describe a client's situation, and PantryIQ instantly identifies every assistance program they qualify for, flags urgency level, generates a professional case note, and saves a full visit history tied to each client record.

🌐 **Live App:** [pantryiq-three.vercel.app](https://pantryiq-three.vercel.app)

---

## The Problem

Food bank caseworkers spend enormous time on intake paperwork — manually checking eligibility across dozens of programs, writing case notes, and trying to remember returning clients. With high client volume and limited staff, critical programs get missed and people leave without the full help they qualify for.

PantryIQ solves this by letting staff describe a client's situation in plain language and receive an instant, prioritized list of programs with eligibility status, next steps, and a ready-to-file case note — all in under 30 seconds.

---

## Features

**AI-Powered Program Matching**
Claude analyzes the client's specific situation — household size, employment status, dependents, housing — and returns the most relevant assistance programs with eligibility scores and concrete next steps.

**Urgency Triage**
Every intake is automatically classified as Critical, High Priority, or Standard so caseworkers know where to focus first.

**Client Record Management**
Each client is saved with a unique ID and date of birth for accurate identification. Staff can return to any client and add new visits over time, building a full history of every interaction and program referral.

**Professional Case Note Generator**
One click generates a professional, ready-to-file case note using the client's name and situation — saving caseworkers 15+ minutes per intake.

**Program Directory**
A searchable, filterable reference library of 12 major assistance programs with phone numbers, eligibility summaries, and categories.

**Session Reports**
A live dashboard tracking total clients, visits, urgency breakdown, and programs found — with clickable rows that open individual client profiles.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React, TypeScript |
| Backend | Python, FastAPI |
| AI | Anthropic Claude API |
| Deployment | Vercel (frontend), Railway (backend) |

---

## How It Works

1. Caseworker enters client name, date of birth, situation, and location
2. FastAPI backend sends the situation to Claude with a structured prompt
3. Claude returns programs with urgency levels, eligibility, next steps, and a personalized reason for each match
4. Staff generates a case note with one click and saves the visit to the client's record
5. Client profiles persist across visits so returning clients are immediately recognized

---

## Running Locally

**Prerequisites:** Python 3.9+, Node.js 18+, Anthropic API key

**Backend**
```bash
cd backend
pip install -r requirements.txt
echo "ANTHROPIC_API_KEY=your_key_here" > .env
uvicorn main:app --reload
```

**Frontend**
```bash
cd frontend
npm install
npm start
```

App runs at `http://localhost:3000` · Backend at `http://localhost:8000`

---

## Project Structure

```
pantryiq/
├── backend/
│   ├── main.py           # FastAPI with /assess and /generate-note endpoints
│   └── requirements.txt
└── frontend/
    └── src/
        └── App.tsx       # Full React dashboard with client management
```

---

## Why I Built This

Food banks serve thousands of people but run on small staffs and tight budgets. Every minute a caseworker spends on paperwork is a minute not spent with a client. I built PantryIQ to eliminate that friction — so the people who show up needing help leave with every resource they actually qualify for, and the staff who serve them can focus on the human part of the work.

---

*Built with Claude AI by Dhara Patel*
