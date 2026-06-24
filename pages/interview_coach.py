import streamlit as st

st.set_page_config(page_title="Interview Coach", page_icon="🎤", layout="wide")
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""<div class="sidebar-logo"><div class="logo-icon">💼</div><span class="logo-text">InternAI</span></div>""", unsafe_allow_html=True)
    st.markdown('<p class="nav-section">MAIN</p>', unsafe_allow_html=True)
    st.page_link("app.py",                        label="🏠  Dashboard")
    st.page_link("pages/internship_finder.py",    label="🔍  Find Internships")
    st.page_link("pages/resume_analyzer.py",      label="📄  Resume Analyzer")
    st.page_link("pages/career_roadmap.py",       label="🗺️  Career Roadmap")
    st.markdown('<p class="nav-section">PREPARE</p>', unsafe_allow_html=True)
    st.page_link("pages/interview_coach.py",      label="🎤  Interview Coach")
    st.page_link("pages/skill_gap.py",            label="📊  Skill Gap")
    st.page_link("pages/learning_recommender.py", label="💡  Learning Paths")

st.markdown("""
<div class="page-header">
    <h1 class="page-title">🎤 Interview Coach</h1>
    <p class="page-subtitle">Practice with AI-powered mock interviews and get instant feedback.</p>
</div>
""", unsafe_allow_html=True)

# Session state for chat
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "👋 Hi! I'm your AI interview coach. Which role are you preparing for? I'll ask you relevant questions and give you detailed feedback."}
    ]

col_chat, col_tips = st.columns([1.6, 1])

with col_chat:
    st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">💬 Mock Interview Session</p>', unsafe_allow_html=True)

    # Display messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    user_input = st.chat_input("Type your answer or ask a question...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # ── Replace this with your actual model from models/interview_questions.py ──
        response = f"Great answer! Here's my feedback:\n\n**Strengths:** You explained the concept clearly.\n\n**Improve:** Add a specific example with measurable impact.\n\n**Next question:** Tell me about a time you solved a difficult technical problem."
        # ────────────────────────────────────────────────────────────────────────────

        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

    st.markdown('</div>', unsafe_allow_html=True)

with col_tips:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">💡 Interview Tips</p>', unsafe_allow_html=True)

    tips = [
        ("Use the STAR method", "Situation → Task → Action → Result for every behavioral question."),
        ("Quantify everything", "Use numbers: 'improved speed by 40%' beats 'made it faster'."),
        ("Ask smart questions", "Prepare 2-3 questions to ask your interviewer at the end."),
        ("Think out loud", "For technical rounds, explain your thought process as you go."),
    ]
    for title, desc in tips:
        st.markdown(f"""
        <div style="padding:10px 0; border-bottom:1px solid #f9fafb;">
            <p style="font-size:13px; font-weight:600; color:#111827; margin:0 0 3px;">💡 {title}</p>
            <p style="font-size:12px; color:#6b7280; margin:0; line-height:1.5;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Reset Session", use_container_width=True):
        st.session_state.messages = [
            {"role": "assistant", "content": "Session reset! Which role would you like to practice for?"}
        ]
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
