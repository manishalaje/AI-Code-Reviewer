# AI Code Review Assistant by Manish A M

🚀 AI Code Review Assistant

A modern AI-powered tool that analyzes code, detects issues, and suggests improvements — built using FastAPI, React, Tailwind, Framer Motion & Groq LLM.

⭐ Overview
The AI Code Review Assistant allows developers to upload any source code file and instantly receive:
🔍 Code Summary
🐞 Bug Detection
🛡 Security & Performance Suggestions
🎨 Cleanliness & Style Feedback
📊 Code Quality Score (0–10)
Built with a fully responsive neon UI, drag-and-drop upload area, real-time animations, and a powerful backend powered by Groq’s Llama-3.3 70B model.

🏗 Tech Stack
Frontend
⚛️ React + Vite
🎨 TailwindCSS
🎭 Framer Motion animations
🔥 Modern neon-themed UI
📦 Lucide React Icons

Backend
🚀 FastAPI
🤖 Groq LLM (Llama-3.3-70B)
🔒 Secret redaction system
📁 File streaming + async handling

⚡ Features
🖱️ Modern Upload UI
Drag & drop
File type validation
Automatic secret key redaction

🧠 AI-Powered Code Review
Detects bugs, vulnerabilities & code smells
Gives line-by-line suggestions
Security, performance, structure & readability checks
Stable, deterministic results

🎨 Smooth UX
Neon blue theme
Motion animations
Responsive on all devices


## Run locally

### Backend

From the repository root, create `backend/.env` with your own Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Then run:

```bash
cd backend
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The backend listens on `http://127.0.0.1:8000`.

### Frontend

In a second terminal:

```bash
cd frontend
npm ci
npm run dev
```

Open the Vite URL shown in the terminal (normally `http://localhost:5173`). The browser calls the backend at `http://127.0.0.1:8000` by default. Set `VITE_API_BASE_URL` before starting Vite to override it.

### Docker Compose

Set `GROQ_API_KEY` in your shell or in a project-root `.env` file, then run:

```bash
docker compose up --build
```

Never commit your real API key. The AI review endpoint requires a valid key and a working provider connection.
