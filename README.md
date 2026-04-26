# 🇰🇿 Kazakhstan Job Market Analysis with Claude AI

> Final Project — AI & Prompt Engineering Course

A Python-based tool that analyzes Kazakhstan's job market data using the **Claude AI API** to extract trends, identify top skills, and compare salaries across industries.

---

## 📊 Project Overview

This project collects vacancy data from hh.kz, processes it with Python, and uses **Claude AI (Anthropic API)** with structured prompts to generate actionable insights about Kazakhstan's job market.

**Key findings:**
- IT sector accounts for **60%** of all vacancies
- **Python + SQL** are the most in-demand skills
- Cloud/DevOps engineers earn up to **1,000,000 ₸/month** — the highest in the market
- **75%** of vacancies are in Almaty

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| pandas | Data processing |
| Anthropic Claude API | AI-powered insight generation |
| matplotlib | Data visualization |
| CSV (hh.kz) | Data source |

---

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/kazakhstan-job-market-ai.git
cd kazakhstan-job-market-ai
```

### 2. Install dependencies
```bash
pip install anthropic pandas matplotlib
```

### 3. Add your Claude API key
```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```
Get your free API key at: https://console.anthropic.com

### 4. Run the analysis
```bash
python analysis.py
```

---

## 📁 Project Structure

```
kazakhstan-job-market-ai/
│
├── analysis.py          # Main analysis script
├── data/
│   └── vacancies.csv    # Job vacancy dataset (hh.kz)
├── results.json         # Output: structured insights
├── README.md            # This file
└── presentation/
    └── slides.pptx      # Final presentation
```

---

## 💡 How Prompt Engineering Was Applied

The core of this project is a **structured prompt** sent to Claude API:

```python
prompt = """
You are a labor market analyst for Kazakhstan.
Analyze the following job vacancy data and provide exactly 3 insights
that would be most useful for a student choosing a career path.

Data: {job_data}

Format your response as:
1. [Insight title]: [2-3 sentence explanation]
2. ...
3. ...
"""
```

**Why this prompt works:**
- Assigns a clear **role** to the model
- Specifies the **audience** (students)
- Defines exact **output format**
- Constrains the **number of insights** to avoid vague answers

---

## 📈 Sample Output

```
============================================================
🇰🇿 KAZAKHSTAN JOB MARKET ANALYSIS
============================================================

Total vacancies: 20
IT share: 60.0%

Salary by category (tenge):
   Management      580,000 ₸  █████
   IT              558,333 ₸  █████
   Analytics       475,000 ₸  ████
   Finance         400,000 ₸  ████

Top skills:
    1. Python      (6 vacancies)
    2. SQL         (6 vacancies)
    3. Excel       (6 vacancies)
    4. Docker      (3 vacancies)
    5. AWS         (3 vacancies)

Claude AI Insights:
1. IT Dominance: 60% of vacancies are in IT...
2. Python is universal: appears in finance, analytics, ML...
3. Cloud = highest salary: AWS/DevOps roles earn 2× average...
```

---

## 👤 Author

**[Your Name]**
AI & Prompt Engineering — Final Project
SDU University, 2024

---

## 📄 License

MIT License — free to use and modify.
