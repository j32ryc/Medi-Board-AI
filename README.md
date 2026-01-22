# 🏥 Medi-Board AI (Offline Medical Expert System)

> **Red Team Ops Ready** | **Offline & Air-Gapped** | **360k+ Database**

**Medi-Board AI** is a lightweight, secure, and retrieval-based AI expert system designed for high-security environments. It enables instant medical knowledge retrieval without internet access.

## 🚀 Features

* **Massive Knowledge Base:** Contains **360,960** expert-level medical Q&A entries.
* **Offline & Secure:** Runs entirely on local SQLite. Zero data leakage.
* **Dual Interface:** * 🖥️ **CLI Mode:** For raw terminal access via SSH/Kali.
    * 🌐 **Web Mode:** Modern Streamlit GUI for visual interaction.

## 🛠️ Installation & Usage

### 1. Clone the Repository
```bash
git clone [https://github.com/j32ryc/Medi-Board-AI.git](https://github.com/j32ryc/Medi-Board-AI.git)
cd Medi-Board-AI
2. Unzip the Database (Important!) ⚠️
Due to GitHub file size limits, the database is compressed. You must unzip it first:

Bash
unzip medical_exam.zip
# This will extract medical_exam.db
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Run the AI
Option A: Web Interface (Recommended)

Bash
streamlit run app.py
Option B: Terminal Mode (CLI)

Bash
python3 medical_bot.py
⚠️ Disclaimer
This tool is for educational and research purposes (Red Team/CTF scenarios). It does not replace professional medical advice.

Created by j32ryc 