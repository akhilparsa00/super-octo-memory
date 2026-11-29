
import re
import streamlit as st
from datetime import datetime

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FraudGuard Awaaz",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# 2. DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    max-width: 850px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #073b35, #087e68);
    padding: 28px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
.hero h1 {
    color: white;
    font-size: 32px;
}
.hero p {
    color: #e0f2ef;
}
.result {
    padding: 18px;
    border-radius: 12px;
    margin: 12px 0;
    border: 1px solid #dddddd;
}
.safe {
    background: #e5f7ed;
    border-left: 6px solid #16834a;
}
.warning {
    background: #fff3d6;
    border-left: 6px solid #e49b13;
}
.danger {
    background: #ffe5e5;
    border-left: 6px solid #d62929;
}
div.stButton > button {
    width: 100%;
    border-radius: 10px;
    min-height: 48px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 3. SCAM DETECTION PATTERNS
# --------------------------------------------------

SCAM_PATTERNS = {
    "OTP or PIN request": [
        r"\botp\b",
        r"\bshare.*pin\b",
        r"\bpin.*share\b",
        r"\bverification code\b",
        r"\bsecret code\b",
        r"\bupi pin\b"
    ],

    "Bank account or KYC threat": [
        r"\bkyc.*block\b",
        r"\baccount.*block\b",
        r"\baccount.*suspend\b",
        r"\bbank.*details\b",
        r"\baccount.*close\b",
        r"\bupdate.*kyc\b"
    ],

    "Digital arrest or police threat": [
        r"\bdigital arrest\b",
        r"\bpolice.*arrest\b",
        r"\bcbi\b",
        r"\bcustoms officer\b",
        r"\bcourt.*case\b",
        r"\barrest warrant\b"
    ],

    "Suspicious payment request": [
        r"\bscan.*qr\b",
        r"\bqr code.*payment\b",
        r"\bpay.*processing fee\b",
        r"\brefund.*fee\b",
        r"\btransfer.*money\b",
        r"\bsend.*money.*now\b"
    ],

    "Remote access or screen sharing": [
        r"\bscreen share\b",
        r"\bshare your screen\b",
        r"\bremote access\b",
        r"\binstall.*anydesk\b",
        r"\binstall.*teamviewer\b",
        r"\bdownload.*app.*support\b"
    ],

    "Urgency and pressure": [
        r"\bimmediately\b",
        r"\bright now\b",
        r"\burgent\b",
        r"\blast warning\b",
        r"\bwithin.*minutes\b",
        r"\bdo not tell anyone\b"
    ]
}

# --------------------------------------------------
# 4. LANGUAGE MESSAGES
# --------------------------------------------------

MESSAGES = {
    "English": {
        "danger": "WARNING! This may be a scam. Do not share OTPs, PINs or bank details.",
        "warning": "Be careful. This message contains suspicious signs. Verify independently.",
        "safe": "No common scam phrases were detected. This does not guarantee safety."
    },

    "Hindi": {
        "danger": "सावधान! यह धोखाधड़ी हो सकती है। OTP, PIN या बैंक की जानकारी साझा न करें।",
        "warning": "सावधान रहें। इस संदेश में संदिग्ध संकेत हैं। पहले सत्यापन करें।",
        "safe": "कोई सामान्य धोखाधड़ी वाला वाक्य नहीं मिला। फिर भी सावधान रहें।"
    },

    "Telugu": {
        "danger": "జాగ్రత్త! ఇది మోసం కావచ్చు. OTP, PIN లేదా బ్యాంక్ వివరాలు చెప్పకండి.",
        "warning": "జాగ్రత్తగా ఉండండి. ఈ సందేశంలో అనుమానాస్పద లక్షణాలు ఉన్నాయి.",
        "safe": "సాధారణ మోసపూరిత పదాలు గుర్తించబడలేదు. అయినా జాగ్రత్తగా ఉండండి."
    }
}

# --------------------------------------------------
# 5. DETECTION FUNCTION
# --------------------------------------------------

def analyse_message(message):

    text = message.lower()

    detected_categories = []
    matched_phrases = []

    for category, patterns in SCAM_PATTERNS.items():

        category_found = False

        for pattern in patterns:

            matches = re.findall(pattern, text)

            if matches:
                category_found = True
                matched_phrases.extend(matches)

        if category_found:
            detected_categories.append(category)

    score = min(len(detected_categories) * 25, 100)

    if "OTP or PIN request" in detected_categories:
        score = min(score + 20, 100)

    if "Digital arrest or police threat" in detected_categories:
        score = min(score + 15, 100)

    if score >= 60:
        risk = "HIGH"
        css_class = "danger"

    elif score >= 25:
        risk = "MEDIUM"
        css_class = "warning"

    else:
        risk = "LOW"
        css_class = "safe"

    return {
        "score": score,
        "risk": risk,
        "class": css_class,
        "categories": detected_categories,
        "phrases": matched_phrases
    }

# --------------------------------------------------
# 6. SAFETY RECOMMENDATIONS
# --------------------------------------------------

def get_recommendations(result):

    recommendations = []

    categories = result["categories"]

    if "OTP or PIN request" in categories:
        recommendations.append(
            "Never share your OTP, UPI PIN or password."
        )

    if "Bank account or KYC threat" in categories:
        recommendations.append(
            "Contact your bank using its official website or app."
        )

    if "Digital arrest or police threat" in categories:
        recommendations.append(
            "Do not transfer money because someone threatens arrest."
        )

    if "Suspicious payment request" in categories:
        recommendations.append(
            "Do not scan unknown QR codes or pay unexpected fees."
        )

    if "Remote access or screen sharing" in categories:
        recommendations.append(
            "Do not install remote-access apps at a caller's request."
        )

    if "Urgency and pressure" in categories:
        recommendations.append(
            "Pause. Scammers often pressure people into quick decisions."
        )

    if not recommendations:
        recommendations.append(
            "Never share private banking information with unknown callers."
        )

    recommendations.append(
        "If money has been lost to cyber fraud in India, contact 1930 "
        "and report it at cybercrime.gov.in as soon as possible."
    )

    return recommendations

# --------------------------------------------------
# 7. APPLICATION HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🛡️ FraudGuard Awaaz</h1>
    <p>Your voice-first scam safety assistant</p>
    <p>Helping people in India recognise suspicious messages.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 8. LANGUAGE SELECTION
# --------------------------------------------------

st.subheader("🌐 Choose your language")

language = st.selectbox(
    "Select a language for safety messages",
    ["English", "Telugu", "Hindi"]
)

# --------------------------------------------------
# 9. USER INPUT
# --------------------------------------------------

st.subheader("🎙️ What did the caller say?")

st.write(
    "Use your phone keyboard microphone to speak. "
    "Your spoken words will appear in the text box."
)

caller_message = st.text_area(
    "Enter or dictate the caller's words",
    placeholder=(
        "Example: Your bank account will be blocked. "
        "Tell me your OTP immediately."
    ),
    height=150,
    max_chars=3000
)

# --------------------------------------------------
# 10. OPTIONAL AUDIO UPLOAD
# --------------------------------------------------

st.subheader("🎧 Optional audio evidence")

st.caption(
    "Upload a recording if you have one. "
    "This prototype does not automatically transcribe audio."
)

audio_file = st.file_uploader(
    "Upload an audio recording",
    type=["wav", "mp3", "m4a", "ogg"]
)

if audio_file is not None:
    st.audio(audio_file)
    st.success("Audio uploaded for this demo session.")

# --------------------------------------------------
# 11. ANALYSE BUTTON
# --------------------------------------------------

st.divider()

analyse_button = st.button(
    "🛡️ Analyse for Scam",
    type="primary"
)

if analyse_button:

    if not caller_message.strip():

        st.warning(
            "Please speak or enter the caller's words first."
        )

    else:

        result = analyse_message(caller_message)

        st.session_state["last_result"] = result
        st.session_state["last_message"] = caller_message
        st.session_state["last_language"] = language
        st.session_state["analysis_time"] = datetime.now()

# --------------------------------------------------
# 12. DISPLAY RESULTS
# --------------------------------------------------

if "last_result" in st.session_state:

    result = st.session_state["last_result"]
    selected_language = st.session_state["last_language"]

    st.divider()
    st.subheader("📊 Scam analysis result")

    st.markdown(
        f"""
        <div class="result {result['class']}">
            <h2>{result['risk']} RISK</h2>
            <h3>Risk indicator: {result['score']} / 100</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.progress(result["score"])

    st.info(
        MESSAGES[selected_language][result["class"]]
    )

    st.subheader("🔍 Suspicious signs detected")

    if result["categories"]:

        for category in result["categories"]:
            st.write("⚠️ " + category)

    else:

        st.write(
            "No matching scam patterns were found in the submitted text."
        )

    st.subheader("✅ What should you do?")

    recommendations = get_recommendations(result)

    for recommendation in recommendations:
        st.write("• " + recommendation)

    with st.expander("View analysed message"):
        st.write(st.session_state["last_message"])

    st.caption(
        "Analysis time: "
        + st.session_state["analysis_time"].strftime(
            "%d-%m-%Y %H:%M:%S"
        )
    )

    report = f"""
FRAUDGUARD AWAAZ - DEMO REPORT

Date: {st.session_state['analysis_time']}

Risk level: {result['risk']}
Risk indicator: {result['score']}/100

Submitted message:
{st.session_state['last_message']}

Detected categories:
{', '.join(result['categories'])}

Recommendations:
{chr(10).join(recommendations)}

DISCLAIMER:
This is a rule-based prototype, not a confirmed fraud detector.
A low risk score does not mean a caller is trustworthy.
"""

    st.download_button(
        "📄 Download analysis report",
        data=report,
        file_name="fraudguard_report.txt",
        mime="text/plain"
    )

# --------------------------------------------------
# 13. INDIAN CYBER FRAUD HELP
# --------------------------------------------------

st.divider()

st.subheader("🇮🇳 Indian cyber fraud help")

st.markdown("""
- **Cyber fraud helpline:** 1930
- **Online reporting:** https://cybercrime.gov.in
- Never share OTPs, passwords or UPI PINs.
- Contact your bank through its official contact details.
""")

# --------------------------------------------------
# 14. PRIVACY AND LIMITATIONS
# --------------------------------------------------

with st.expander("Privacy and prototype limitations"):

    st.write(
        "This demo uses local rule-based text matching. "
        "It does not connect to your bank, monitor calls, "
        "or automatically listen to your microphone."
    )

    st.write(
        "Uploaded audio is not automatically converted into text. "
        "The app does not send your audio to an external AI service."
    )

    st.write(
        "The risk score is an experimental indicator, not a "
        "probability that fraud has occurred."
    )

    st.write(
        "Do not upload private recordings without the necessary "
        "consent and permission."
    )

# --------------------------------------------------
# 15. FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <p style="text-align:center; color:grey;">
        FraudGuard Awaaz | Student Hackathon Prototype<br>
        Built for a safer digital India 🇮🇳
    </p>
    """,
    unsafe_allow_html=True
)
