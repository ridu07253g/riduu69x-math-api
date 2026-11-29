# 🧮 Flask Math Expression API

A lightweight, fast, and serverless **Flask** API built to evaluate math expressions (`+`, `-`, `*`, `/`, `x`, `÷`, parentheses) via simple HTTP requests, ready to deploy on **Vercel**.

---

## ✨ Features

- **Expression Evaluation:** Pass full math expressions like `1+1`, `2*2`, `2x2`, `10-4/2`, or `(5+3)*2`.
- **Multiple Operator Formats:** Supports `*`, `x`, `X`, `×` for multiplication and `/`, `÷` for division.
- **GET & POST Support:** Test directly from a browser/URL or send JSON payloads via POST requests.
- **Vercel Serverless Ready:** Configured with `api/index.py` and `vercel.json` for zero-hassle hosting.

---

## 📁 Project Structure

```text
flask-math-api/
├── api/
│   └── index.py
├── requirements.txt
├── vercel.json
└── README.md

🚀 Deploy on Vercel
 * Upload to GitHub: Create a repository on GitHub and upload api/index.py, requirements.txt, vercel.json, and README.md.
 * Import to Vercel: Go to Vercel, click Add New → Project, and select your GitHub repository.
 * Deploy: Click Deploy (no extra environment variables required). Once complete, you will get your live *.vercel.app URL.
📖 API Usage
Base Endpoint
GET /api/calc?math=<expression>

Examples
 * Addition:
   [https://your-project-name.vercel.app/api/calc?math=1+1](https://your-project-name.vercel.app/api/calc?math=1+1)

 * Multiplication (*):
   [https://your-project-name.vercel.app/api/calc?math=2*2](https://your-project-name.vercel.app/api/calc?math=2*2)

 * Multiplication (x):
   [https://your-project-name.vercel.app/api/calc?math=2x2](https://your-project-name.vercel.app/api/calc?math=2x2)

 * Mixed Expression:
   [https://your-project-name.vercel.app/api/calc?math=(10+5)*2-6](https://your-project-name.vercel.app/api/calc?math=(10+5)*2-6)

Sample JSON Response
{
  "credit": "RIDOY CODEXZZ",
  "math": "2*2",
  "result": 4,
  "status": "success"
}

👨‍💻 Credits & Channels
 * Credit: RIDOY CODEXZZ
 * Telegram Channel: @riduu69x
 * YouTube Channel: @riduu69x
 * TikTok Channel: @riduu69x

