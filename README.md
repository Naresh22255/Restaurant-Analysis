# 🍔 AI Operations Assistant

An AI-powered tool that helps restaurant managers analyze daily operations notes and get instant structured reports, powered by OpenAI and built with Python + Gradio.

---

## 🎯 What It Does

This app takes a plain-text daily operations note and converts it into a structured report with:
- Summary
- Problems identified
- Recommendations

**Input example:**

```
Today sales were lower than expected. Only 2 staff during peak hours. Customers complained about long wait times.
```

**Output example:**

```
📋 SUMMARY:
- Sales were below expectations
- Understaffing occurred during peak hours

⚠️ PROBLEMS:
- Insufficient staff during busy period
- Customer dissatisfaction with wait times

✅ RECOMMENDATIONS:
- Increase staffing during peak hours
- Create a backup staff call-in plan
- Monitor order queue times daily
```

---

## 🧱 Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| OpenAI API | AI analysis |
| Gradio | Web UI |
| Pydantic | Structured output validation |
| python-dotenv | Secure API key loading |
| GitHub | Version control |
| Hugging Face Spaces | Free deployment |

---

## 💻 Local Setup

### 1) Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/ai-operations-assistant.git
cd ai-operations-assistant
```

### 2) Create and activate a virtual environment

```bash
python -m venv venv
```

Activate on **Mac/Linux**:

```bash
source venv/bin/activate
```

Activate on **Windows (PowerShell)**:

```powershell
venv\Scripts\Activate.ps1
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Add your OpenAI API key

Copy `.env.example` to `.env`, then edit the value:

```bash
cp .env.example .env
```

If you are on Windows and `cp` does not work, use:

```powershell
copy .env.example .env
```

Then open `.env` and replace `your-openai-api-key-here` with your real key from [platform.openai.com](https://platform.openai.com).

### 5) Run the app

```bash
python app.py
```

Open your browser at `http://localhost:7860`.

---

## 🚀 Deploy on Hugging Face Spaces

1. Create a free account at [huggingface.co](https://huggingface.co)
2. Click **New Space**
3. Configure the Space:
   - **SDK**: Gradio
   - **Visibility**: Public (or Private if preferred)
4. Upload these files:
   - `app.py`
   - `requirements.txt`
5. Go to **Settings -> Variables and Secrets**
6. Add this secret:
   - `OPENAI_API_KEY` = your real OpenAI API key
7. Hugging Face will build and launch the app automatically
8. Your app URL will look like:
   - `https://huggingface.co/spaces/YOUR_USERNAME/ai-operations-assistant`

   ACTUAL URL: https://huggingface.co/spaces/naresh22255/RestaurantAnalysis

---

## 📤 Push to GitHub (Beginner Friendly)

From your project folder:

```bash
git init
git add .
git commit -m "Initial commit - AI Operations Assistant"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-operations-assistant.git
git push -u origin main
```

Important: never commit your `.env` file. It is already excluded via `.gitignore`.

---

## 🔮 Future Features

- [ ] Email reports to manager automatically
- [ ] Save analysis history to a log file
- [ ] Multi-language support
- [ ] PDF export of report
- [ ] Weekly trend summaries

---

## 📄 License

MIT — free to use, modify, and build on.
