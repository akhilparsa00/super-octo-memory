FraudGuard Awaaz 🇮🇳

Voice-First Scam Detection Prototype for India

FraudGuard Awaaz is a prototype designed to help people identify potential digital scams by analysing suspicious messages from callers.

Features

- Scam message analysis
- Risk score from 0–100
- LOW, MEDIUM and HIGH risk classification
- Detection of suspicious OTP, KYC, UPI and digital arrest messages
- English, Telugu and Hindi safety messages
- Safety recommendations
- Downloadable analysis report
- Optional audio upload and playback

Technology Stack

- Python
- Streamlit
- Docker
- Regular expression-based rule detection

Run Locally

Install dependencies:

pip install -r requirements.txt

Start the application:

streamlit run app.py

Run with Docker

Build the Docker image:

docker compose build

Start the application:

docker compose up -d

Open:

"http://localhost:8501"

Stop the application:

docker compose down

Project Limitations

This is an early prototype. Scam detection currently uses rule-based text analysis. Uploaded audio is not automatically transcribed or analysed. It does not intercept live phone calls or guarantee detection of every scam.

Cybercrime Support in India

- Helpline: 1930
- Website: https://cybercrime.gov.in/

Project

Name: FraudGuard Awaaz
Developer: Akhil Parsa
Repository: https://github.com/akhilparsa00/super-octo-memory
