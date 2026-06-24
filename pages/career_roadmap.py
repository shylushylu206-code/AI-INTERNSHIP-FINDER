import streamlit as st

st.set_page_config(page_title="Career Roadmap", page_icon="🗺️", layout="wide")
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
    <h1 class="page-title">🗺️ Career Roadmap</h1>
    <p class="page-subtitle">Your personalized step-by-step path to landing your dream internship.</p>
</div>
""", unsafe_allow_html=True)

goal = st.selectbox("Choose your goal", ["SWE at FAANG", "AI/ML Researcher", "Data Scientist", "Cloud Engineer"])

st.markdown("<br>", unsafe_allow_html=True)

roadmaps = {
    "SWE at FAANG": [
        ("Month 1–2",  "done",    "Master DSA fundamentals",         "Arrays, Linked Lists, Trees, Graphs — solve 100 LeetCode problems."),
        ("Month 3",    "done",    "Build 2 strong projects",         "One full-stack web app + one system-design project with GitHub."),
        ("Month 4",    "active",  "Resume & LinkedIn polish",        "ATS-optimized resume, get 3 referrals from LinkedIn connections."),
        ("Month 5",    "pending", "Apply to 30+ internships",        "Use InternAI to find best-matched roles and track applications."),
        ("Month 6",    "pending", "Interview preparation",           "Mock interviews daily, focus on system design + behavioral rounds."),
        ("Month 7+",   "pending", "Offer & negotiate",               "Compare offers, negotiate stipend, prepare for onboarding."),
    ],
    "AI/ML Researcher": [
        ("Month 1",    "done",    "Python + Math foundations",       "NumPy, Pandas, Linear Algebra, Probability basics."),
        ("Month 2–3",  "active",  "Core ML algorithms",             "Scikit-learn, supervised/unsupervised learning, model evaluation."),
        ("Month 4",    "pending", "Deep Learning",                   "PyTorch or TensorFlow, CNNs, RNNs, Transformers basics."),
        ("Month 5",    "pending", "Research paper + Kaggle",         "Reproduce one paper, complete one Kaggle competition in top 30%."),
        ("Month 6+",   "pending", "Apply & interview",              "Target research labs, ML startups, FAANG AI teams."),
    ],
}

steps = roadmaps.get(goal, roadmaps["SWE at FAANG"])

for period, status, title, desc in steps:
    color    = "#059669" if status == "done" else "#1a56db" if status == "active" else "#9ca3af"
    bg       = "#ecfdf5" if status == "done" else "#eff6ff" if status == "active" else "#f9fafb"
    border   = "#a7f3d0" if status == "done" else "#bfdbfe" if status == "active" else "#e5e7eb"
    icon     = "✅" if status == "done" else "🔵" if status == "active" else "⏳"

    st.markdown(f"""
    <div style="display:flex; gap:16px; margin-bottom:12px;">
        <div style="display:flex; flex-direction:column; align-items:center; flex-shrink:0;">
            <div style="width:36px; height:36px; border-radius:50%; background:{bg}; border:2px solid {border};
                        display:flex; align-items:center; justify-content:center; font-size:16px;">{icon}</div>
            <div style="width:2px; flex:1; background:#e5e7eb; margin:4px 0;"></div>
        </div>
        <div style="background:#ffffff; border:1px solid {border}; border-radius:12px; padding:14px 18px; flex:1; margin-bottom:4px;">
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:4px;">
                <span style="font-size:11px; font-weight:600; color:{color}; background:{bg}; padding:2px 8px; border-radius:10px;">{period}</span>
                <span style="font-size:14px; font-weight:600; color:#111827;">{title}</span>
            </div>
            <p style="font-size:13px; color:#6b7280; margin:0; line-height:1.5;">{desc}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
