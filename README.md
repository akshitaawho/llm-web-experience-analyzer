# LLM-Based Web Experience Analyzer

A lightweight research-oriented prototype that analyzes real-world websites using experience-driven metrics and generates actionable optimization insights using a Large Language Model (LLM).

This project explores how automated web performance and accessibility signals can be translated into meaningful, human-understandable recommendations — a key challenge in experience-driven software optimization.

---

## 🔍 Project Overview

Improving real-world web experiences requires more than fixing predefined bugs — it involves understanding *how users experience a website* and prioritizing optimizations accordingly.

This tool:
- Runs Google Lighthouse audits to collect **performance and accessibility metrics**
- Uses an LLM as a **reasoning layer** to interpret these metrics
- Generates **prioritized UX improvement suggestions**
- Adapts explanations based on the **target audience** (non-technical vs developer)

The goal is not to build a chatbot, but to explore **LLM-assisted reasoning over real environment signals**.

---

## ✨ Features

- 🌐 **Real Website Analysis**  
  Accepts live website URLs as input.

- 📊 **Experience-Driven Metrics**  
  Uses Lighthouse performance and accessibility scores as proxies for user experience.

- 🧠 **LLM-Based Reasoning**  
  Converts low-level metrics into structured insights:
  - Top UX problems
  - Why they matter for users
  - What should be prioritized first

- 👥 **Audience-Aware Explanations**  
  Two modes:
  - **User-friendly mode**: Plain-English explanations for non-technical site owners  
  - **Developer mode**: Technical insights referencing web performance and accessibility concepts

- 🚀 **Interactive Web Demo**  
  Built using Streamlit for rapid prototyping and exploration.

---

## 🛠️ Tech Stack

- **Python 3.9**
- **Google Lighthouse** (Node.js-based web auditing tool)
- **Groq API** (LLaMA 3.1 for fast, cost-free LLM inference)
- **Streamlit** (interactive UI)
- **dotenv** (secret management)

---

## ⚙️ How It Works

1. User enters a website URL
2. Lighthouse audits the site to collect experience metrics
3. Key signals (performance & accessibility) are summarized
4. The LLM reasons over these signals to generate insights
5. Output is tailored based on the selected explanation mode

---

## 🚧 Deployment Note (Important)

Due to platform constraints, **live Lighthouse audits require Node.js and Chrome**, which are not available in some free hosting environments.

- **Local / full environment**:  
  Runs complete end-to-end analysis (Lighthouse + LLM)

- **Deployed demo (Streamlit Cloud)**:  
  Demonstrates the LLM reasoning and explanation pipeline using mock metrics, with a clear notice to users

This mirrors real research workflows where heavy environment-dependent tools run locally or in containerized setups.

---

## 🔮 Future Work

This prototype can be extended in several directions:
- Iterative or agent-based optimization loops
- Repo-level or multi-page experience analysis
- Benchmarking experience-driven improvements across websites
- Containerized deployment for fully automated audits

---

## 👩‍💻 Author

**Akshitaa Sahoo**  
B.Tech Computer Science and Design  
IIIT Delhi  

This project was built as a learning and exploration exercise in applied LLM systems and experience-driven software optimization.
