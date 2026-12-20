# Public AI Chat01 (no sign-in)

## Run locally
1. Install Node.js 18+
2. `npm install`
3. Mac/Linux: `ANTHROPIC_API_KEY=your_key npm start`
   Windows (PowerShell): `$env:ANTHROPIC_API_KEY="your_key"; npm start`
4. Open http://localhost:3000

## Put it online worldwide (free options)
1. Upload this folder to a GitHub repo.
2. Create an account on Render.com (or Railway / Fly.io).
3. New > Web Service > connect the repo.
   Build command: `npm install`   Start command: `npm start`
4. Add environment variable `ANTHROPIC_API_KEY` = your key
   (get one at console.anthropic.com).
5. Deploy. You get a public https link anyone can open.

## Important
- Never put your API key in index.html or GitHub.
- Visitors use YOUR API credits. Set a spending limit in the Anthropic console.
- Rate limit is 20 messages/min per visitor (edit in server.js).
