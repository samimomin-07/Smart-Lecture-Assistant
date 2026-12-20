# 🎓 Smart-Lecture-Assistant

An AI-powered lecture assistant built with **Streamlit** and the **Google Gemini API**. It processes lecture audio, slide photos and whiteboard snapshots to generate structured summaries, core conceptual breakdowns, and interactive revision quizzes.

---

## ✨ Features

- **Executive Summary:** Concise overview of the core lecture topic.
- **Key Concepts & Definitions:** Important formulas, terms, and theories.
- **Detailed Notes:** Well-formatted study notes with clear topic headings, including approximate timestamps when audio is provided.
- **Interactive Revision Quiz:** 5 multiple-choice practice questions, with answers listed separately at the end.
- **Export & Download:** Save generated notes directly as a Markdown file.

Upload audio, a photo, or both — at least one is required, and each file should be under 20 MB.

---

## 🛠️ Tech Stack

- **Frontend / App Framework:** Streamlit
- **AI Model:** Google Gemini API (`gemini-3.6-flash`)
- **Language:** Python 3.10+

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/samimomin-07/Smart-Lecture-Assistant.git
cd Smart-Lecture-Assistant
```

### 2. Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add your Gemini API key

Get a key from [Google AI Studio](https://aistudio.google.com/), then either:

- Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your key in, **or**
- Set it as an environment variable: `export GEMINI_API_KEY="your-key-here"`

Never commit a real key — `.streamlit/secrets.toml` and `.env` are already covered by `.gitignore`.

### 4. Run the app

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints (usually http://localhost:8501).

### Deploying on Streamlit Community Cloud

Point the deployment at `app.py`, then add `GEMINI_API_KEY` under the app's **Settings → Secrets** in the same format as `.streamlit/secrets.toml.example`.

---

## 📁 Project Structure

```text
.
├── app.py                              # Streamlit app + Gemini prompt
├── requirements.txt                    # Python dependencies
└── .streamlit/
    └── secrets.toml.example            # Template for your API key
```

---

## 💡 Roadmap Ideas

- Support PDF slides and handwritten notes
- Save note history per subject
- Export to PDF as well as Markdown
- Flashcard generation from key concepts
