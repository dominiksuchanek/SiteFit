SiteFit — Deploy Steps (quick)

1. Create a GitHub repo and push this project.
2. Deploy backend (Flask) to Render using backend/Dockerfile (or any host).
3. Deploy frontend (Next.js) to Vercel — set build command to `cd frontend && npm install && npm run build` and output dir to `frontend/.next` (Vercel auto-detects Next.js). 
4. Set environment variable on Vercel: BACKEND_URL = https://<your-backend-url>
5. After both deployed, frontend will call backend via /api/generate proxy to the backend.
