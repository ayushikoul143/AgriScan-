https://www.agensi.io/r/AYUSHIKOUL
[![Agensi Skill](https://img.shields.io/badge/Agensi-AI%20Agent%20Skill-10b981?style=flat&logo=robot)](https://www.agensi.io/r/AYUSHIKOUL)

## 🤖 Run AgriScan Inside Your AI Agent (No API Keys Required)

Prefer running AgriScan directly from **Claude Code**, **Cursor**, **Codex CLI**, **VS Code Copilot**, or **Gemini CLI** without setting up a local server or Groq API key?

Get the packaged **AgriScan Agent Skill** on Agensi:
👉 **[Install AgriScan on Agensi](https://www.agensi.io/r/AYUSHIKOUL)**

### What's Included in the Agent Skill
* **Leaf Pathology Diagnosis:** Structured visual symptom grading (`mild`, `moderate`, `severe`) with confidence scoring and cultural/organic/chemical protocols.
* **Live Meteorological Spray Advisor:** Real-time temperature, wind speed, and rainfall safety checks via Open-Meteo before spraying.
* **Deterministic Dilution Calculator:** Exact water volume (`200 L/acre` / `500 L/hectare`) and active chemical mixing math.
* **Standardized Field Prescription:** Printable diagnostic and dosage summary ready for agricultural supply stores.
# 🌿 AgriScan — AI-Powered Plant Disease Diagnostic System

**AgriScan** is an end-to-end AI diagnostic web application designed to help farmers and agricultural workers identify crop diseases early, receive localized treatment advisories, and calculate accurate pesticide/fertilizer dilutions.

---

## ✨ Key Features

* **AI Visual Disease Diagnosis:** Upload leaf or crop images for instant disease identification powered by **Meta Llama Vision** via the **Groq API**.
* **Soil & Treatment Recommendations:** Provides actionable guidance on soil moisture management, organic/chemical remedies, and preventive care.
* **Live Weather Advisories:** Integrates real-time forecasts via the **Open-Meteo API** to warn against spraying or irrigation during unfavorable weather conditions.
* **Smart Chemical-Mix Calculator:** Computes exact pesticide/fertilizer quantities and water dilution ratios based on crop area and dosage requirements.
* **Multilingual & Voice Accessibility:** Translates advisories into regional languages (`deep-translator`) and reads results aloud using Text-to-Speech (`gTTS`) for hands-free field use.

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** FastAPI, Python
* **AI & Vision:** Groq API, Meta Llama Vision (`Llama-4-Scout-17B-Vision-Instruct` / `Llama-3.2-90B-Vision`)
* **Utilities & APIs:** Open-Meteo API (Weather), `deep-translator` (Localization), `gTTS` (Voice Output)

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/ayushi-koul/AgriScan.git](https://github.com/ayushi-koul/AgriScan.git)
cd AgriScan
.
