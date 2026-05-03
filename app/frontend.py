import streamlit as st
import requests

st.set_page_config(page_title="💖 InsightBloom AI", layout="centered")

# ---------- 💖 PINTEREST STYLE ----------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #ffe4ec, #fff0f5);
    color: #4b2e2e;
    font-family: 'Segoe UI', sans-serif;
}

.title {
    text-align: center;
    font-size: 44px;
    font-weight: 700;
    color: #d63384;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #a0616a;
    margin-bottom: 30px;
}

.card {
    background: rgba(255, 255, 255, 0.7);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 30px rgba(255, 182, 193, 0.4);
}

button[kind="primary"] {
    background: linear-gradient(90deg, #ff4d6d, #ff85a2);
    border: none;
    border-radius: 12px;
    height: 45px;
    font-size: 16px;
    color: white;
    font-weight: bold;
}

button[kind="primary"]:hover {
    background: linear-gradient(90deg, #ff85a2, #ff4d6d);
}

.answer-box {
    background: #ffe4ec;
    padding: 15px;
    border-radius: 12px;
    color: #4b2e2e;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown('<div class="title">RAG Intelligence System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Ask anything from your documents ✨</div>', unsafe_allow_html=True)

# ---------- CARD ----------
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    question = st.text_input("💬 Ask your question")

    department = st.selectbox(
        "🏢 Department",
        ["None", "HR", "Finance", "Tech", "IT"]
    )

    if st.button("✨ Ask"):
        if not question.strip():
            st.warning("Please enter a question 💬")
        else:
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={
                        "question": question.strip(),
                        "department": None if department == "None" else department
                    }
                )

                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer found")

                    st.markdown("### 💬 Answer")
                    st.markdown(f"""
                    <div class="answer-box">
                        {answer}
                    </div>
                    """, unsafe_allow_html=True)

                else:
                    st.error("❌ Something went wrong")

            except:
                st.error("⚠️ Backend not running")

    st.markdown('</div>', unsafe_allow_html=True)