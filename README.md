https://www.agensi.io/r/AYUSHIKOUL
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
