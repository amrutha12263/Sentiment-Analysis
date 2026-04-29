import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from sentiment_model import analyze

st.set_page_config("AI Sentiment SaaS", "🚀", layout="wide")

# ----------------- LANGUAGE -----------------
LANG = {
    "English": {
        "title": "AI Sentiment Intelligence",
        "input": "Enter statements (one per line)",
        "analyze": "Analyze",
    },
    "Hindi": {
        "title": "एआई भावना विश्लेषण",
        "input": "वाक्य दर्ज करें (प्रत्येक पंक्ति में एक)",
        "analyze": "विश्लेषण करें",
    },
    "French": {
        "title": "Analyse de Sentiment IA",
        "input": "Entrez des phrases (une par ligne)",
        "analyze": "Analyser",
    }
}

language = st.sidebar.selectbox("🌍 Language", LANG.keys())
T = LANG[language]

# ----------------- THEME TOGGLE -----------------
theme = st.sidebar.toggle("🌙 Dark Mode", value=True)

bg = "#0f172a" if theme else "#f8fafc"
card = "rgba(255,255,255,0.12)" if theme else "rgba(0,0,0,0.05)"
text = "white" if theme else "black"

# ----------------- CSS -----------------
st.markdown(f"""
<style>
body {{
    background-color: {bg};
}}
.card {{
    background: {card};
    padding: 20px;
    border-radius: 20px;
    transition: transform 0.3s;
}}
.card:hover {{
    transform: scale(1.03);
}}
.title {{
    text-align:center;
    font-size:40px;
    color:{text};
}}
</style>
""", unsafe_allow_html=True)

# ----------------- HEADER -----------------
st.markdown(f"<div class='title'>🚀 {T['title']}</div>", unsafe_allow_html=True)
st.caption("Enterprise SaaS • Voice Enabled • Multilingual • Responsive")

# ----------------- VOICE INPUT -----------------
st.markdown("### 🔊 Voice Input")
st.components.v1.html("""
<script>
const rec = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
rec.lang = 'en-US';
function start(){
  rec.start();
}
rec.onresult = e => {
  document.getElementById("voice").value = e.results[0][0].transcript;
}
</script>
<button onclick="start()">🎙️ Speak</button>
<textarea id="voice" style="width:100%;height:80px;"></textarea>
""", height=200)

# ----------------- TEXT INPUT -----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
text_input = st.text_area(T["input"], height=180)
analyze_btn = st.button(f"🚀 {T['analyze']}", use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ----------------- ANALYSIS -----------------
if analyze_btn and text_input.strip():
    sentences = [s for s in text_input.split("\n") if s.strip()]
    df = pd.DataFrame(analyze(sentences))

    pos = (df["Sentiment"] == "Positive").sum()
    neu = (df["Sentiment"] == "Neutral").sum()
    neg = (df["Sentiment"] == "Negative").sum()

    # ----------------- GAUGES -----------------
    st.subheader("🎯 Sentiment Gauges")

    def gauge(title, value, color):
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=value,
            title={'text': title},
            gauge={'axis': {'range': [0, len(df)]},
                   'bar': {'color': color}}
        ))
        fig.update_layout(height=250)
        return fig

    c1, c2, c3 = st.columns(3)
    c1.plotly_chart(gauge("😊 Positive", pos, "green"), use_container_width=True)
    c2.plotly_chart(gauge("😐 Neutral", neu, "orange"), use_container_width=True)
    c3.plotly_chart(gauge("😡 Negative", neg, "red"), use_container_width=True)

    # ----------------- TABLE -----------------
    st.subheader("📊 Detailed Results")
    st.dataframe(df, use_container_width=True)

# ----------------- FOOTER -----------------
st.markdown(
    "<p style='text-align:center;color:gray;'>© 2026 AI Sentiment SaaS • Built like a product company</p>",
    unsafe_allow_html=True
)
