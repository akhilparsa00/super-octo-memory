
import re
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="FraudGuard Awaaz",
    page_icon="🛡️",
    layout="centered"
)

SCAM_PATTERNS = {
    "OTP / PIN Fraud": {
        "weight": 45,
        "patterns": [
            r"\botp\b", r"\bpin\b", r"\bshare your otp\b",
            r"\btell me your otp\b", r"\bverification code\b",
            r"ఓటీపీ", r"ఓటిపి", r"పిన్", r"ఓటీపీ చెప్పండి",
            r"ఓటీపీ పంపండి",
            r"ओटीपी", r"ओटिपी", r"पिन", r"ओटीपी बताएं",
            r"ओटीपी भेजें"
        ]
    },
    "Bank / KYC Fraud": {
        "weight": 30,
        "patterns": [
            r"\bkyc\b", r"\bbank account\b", r"\baccount blocked\b",
            r"\baccount suspended\b", r"\bupdate your bank details\b",
            r"\bpan card\b", r"\baadhaar\b",
            r"బ్యాంక్ ఖాతా", r"ఖాతా బ్లాక్", r"కేవైసీ",
            r"ఆధార్", r"పాన్ కార్డ్",
            r"बैंक खाता", r"खाता बंद", r"खाता ब्लॉक",
            r"केवाईसी", r"आधार", r"पैन कार्ड"
        ]
    },
    "Digital Arrest / Police Threat": {
        "weight": 55,
        "patterns": [
            r"\bdigital arrest\b", r"\bpolice case\b",
            r"\barrest warrant\b", r"\bcbi\b",
            r"\bcourier parcel case\b", r"\byou are under arrest\b",
            r"డిజిటల్ అరెస్ట్", r"పోలీస్ కేసు",
            r"అరెస్ట్ వారెంట్", r"సీబీఐ", r"మీపై కేసు",
            r"डिजिटल अरेस्ट", r"पुलिस केस",
            r"गिरफ्तारी वारंट", r"सीबीआई", r"आपके खिलाफ केस"
        ]
    },
    "Suspicious Payment": {
        "weight": 30,
        "patterns": [
            r"\bpay immediately\b", r"\bsend money\b",
            r"\btransfer money\b", r"\bupi payment\b",
            r"\bcollect request\b", r"\bpayment pending\b",
            r"\brefund fee\b",
            r"డబ్బులు పంపండి", r"వెంటనే చెల్లించండి",
            r"యూపీఐ", r"డబ్బు బదిలీ", r"పేమెంట్ చేయండి",
            r"पैसे भेजें", r"तुरंत भुगतान", r"यूपीआई",
            r"पैसा ट्रांसफर", r"पेमेंट करें"
        ]
    },
    "Remote Access Fraud": {
        "weight": 35,
        "patterns": [
            r"\banydesk\b", r"\bteamviewer\b",
            r"\bremote access\b", r"\bscreen sharing\b",
            r"\binstall this app\b",
            r"రిమోట్ యాక్సెస్", r"స్క్రీన్ షేర్",
            r"యాప్ ఇన్‌స్టాల్", r"అనిడెస్క్",
            r"टीमव्यूअर", r"रिमोट एक्सेस",
            r"स्क्रीन शेयर", r"ऐप इंस्टॉल"
        ]
    },
    "Urgency / Threat": {
        "weight": 10,
        "patterns": [
            r"\bimmediately\b", r"\burgent\b",
            r"\bwithin 24 hours\b", r"\blast warning\b",
            r"\baccount will be blocked\b", r"\bact now\b",
            r"వెంటనే", r"అత్యవసరం", r"24 గంటల్లో",
            r"ఖాతా బ్లాక్ అవుతుంది", r"చివరి హెచ్చరిక",
            r"तुरंत", r"जल्दी करें", r"24 घंटे में",
            r"खाता बंद हो जाएगा", r"आखिरी चेतावनी"
        ]
    }
}


def detect_language(text):
    if re.search(r"[\u0C00-\u0C7F]", text):
        return "Telugu"
    if re.search(r"[\u0900-\u097F]", text):
        return "Hindi"
    return "English or Roman script"


def analyse_message(message):
    score = 0
    categories = []

    for category, details in SCAM_PATTERNS.items():
        for pattern in details["patterns"]:
            if re.search(pattern, message, re.IGNORECASE):
                score += details["weight"]
                categories.append(category)
                break

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return score, risk, categories


ADVICE = {
    "English": [
        "Never share your OTP, PIN or password.",
        "Do not click suspicious links.",
        "Never install unknown remote-access apps.",
        "Verify messages using your bank's official number.",
        "Report cyber fraud by calling 1930."
    ],
    "Hindi": [
        "अपना OTP, PIN या पासवर्ड किसी को न बताएं।",
        "संदिग्ध लिंक पर क्लिक न करें।",
        "अनजान रिमोट एक्सेस ऐप इंस्टॉल न करें।",
        "बैंक के आधिकारिक नंबर से जानकारी जांचें।",
        "साइबर धोखाधड़ी की शिकायत 1930 पर करें।"
    ],
    "Telugu": [
        "మీ OTP, PIN లేదా పాస్‌వర్డ్ ఎవరికీ చెప్పకండి.",
        "అనుమానాస్పద లింకులపై క్లిక్ చేయకండి.",
        "తెలియని రిమోట్ యాక్సెస్ యాప్‌లను ఇన్‌స్టాల్ చేయకండి.",
        "బ్యాంక్ అధికారిక నంబర్ ద్వారా వివరాలను తనిఖీ చేయండి.",
        "సైబర్ మోసాన్ని 1930 నంబర్‌కు ఫిర్యాదు చేయండి."
    ]
}


st.title("🛡️ FraudGuard Awaaz")
st.subheader("Voice-First Scam Detection for India")

st.write(
    "Check suspicious messages and identify common scam warning signs."
)

st.info(
    "Use Wispr Flow or your phone keyboard microphone "
    "to speak your message into the text box."
)

language = st.selectbox(
    "Choose your preferred language",
    ["English", "Telugu", "Hindi"]
)

st.markdown("### 🎙️ Enter a suspicious message")

message = st.text_area(
    "Speak or type the message here:",
    placeholder="Your bank account will be blocked. Tell me your OTP immediately.",
    height=150
)

st.caption(
    "Tip: Tap the microphone on your keyboard or use Wispr Flow "
    "to convert speech into text."
)

if st.button("🔍 Analyse Message", use_container_width=True):

    if not message.strip():
        st.warning("Please speak or enter a message first.")

    else:
        score, risk, categories = analyse_message(message)
        detected_language = detect_language(message)

        st.markdown("---")
        st.markdown("## Analysis Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Risk Score", f"{score}/100")

        with col2:
            st.metric("Risk Level", risk)

        if risk == "HIGH":
            st.error(
                "🚨 HIGH RISK: This message contains strong scam warning signs."
            )
        elif risk == "MEDIUM":
            st.warning(
                "⚠️ MEDIUM RISK: Be careful. Verify this message."
            )
        else:
            st.success(
                "✅ LOW RISK: No listed scam patterns were detected."
            )

        st.write("**Detected language:**", detected_language)
        st.write("**Possible scam categories:**")

        if categories:
            for category in categories:
                st.write(f"- {category}")
        else:
            st.write("No known scam patterns matched.")

        st.markdown("### 🛡️ Safety Recommendations")

        for advice in ADVICE[language]:
            st.write(f"- {advice}")

        st.markdown("### 📞 Report Cyber Fraud")
        st.write("**Cybercrime Helpline:** 1930")
        st.write(
            "[Official Cyber Crime Portal](https://cybercrime.gov.in/)"
        )

        report = f"""
FRAUDGUARD AWAAZ - ANALYSIS REPORT

Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Message:
{message}

Detected Language:
{detected_language}

Risk Score:
{score}/100

Risk Level:
{risk}

Detected Categories:
{', '.join(categories) if categories else 'No known patterns detected'}

Disclaimer:
This is a rule-based prototype. It does not guarantee
that a message is safe or fraudulent.
"""

        st.download_button(
            label="📥 Download Analysis Report",
            data=report,
            file_name="FraudGuard_Report.txt",
            mime="text/plain",
            use_container_width=True
        )


st.markdown("---")
st.markdown("### 🎧 Optional Audio Upload")

st.write(
    "Upload an audio file and play it here. "
    "Automatic audio transcription is not implemented."
)

audio_file = st.file_uploader(
    "Upload an audio file",
    type=["mp3", "wav", "m4a", "ogg"]
)

if audio_file is not None:
    st.audio(audio_file)


st.markdown("---")

st.caption(
    "Disclaimer: FraudGuard Awaaz is an experimental, "
    "rule-based scam detection prototype. It does not monitor "
    "live calls, connect to banks, or automatically transcribe "
    "uploaded audio. It may miss scams or flag genuine messages. "
    "A LOW risk score does not guarantee that a message is safe. "
    "Hindi and Telugu detection is limited to the listed phrases."
)

st.caption("Built with Python, Streamlit and Docker.")
