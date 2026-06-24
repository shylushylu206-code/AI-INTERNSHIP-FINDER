import streamlit as st

st.set_page_config(page_title="Learning Paths", page_icon="💡", layout="wide")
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
    <h1 class="page-title">💡 Learning Paths</h1>
    <p class="page-subtitle">AI-curated courses and resources to close your skill gaps fast.</p>
</div>
""", unsafe_allow_html=True)

skill_filter = st.selectbox("Filter by skill", ["All", "Python", "ML / AI", "DSA", "SQL", "System Design"])

st.markdown("<br>", unsafe_allow_html=True)

resources = [
    {"skill": "DSA",           "title": "Striver's DSA Sheet",              "platform": "YouTube / Github", "duration": "3 months", "level": "Beginner→Advanced", "color": "purple", "free": True,  "url": "https://takeuforward.org/strivers-a2z-dsa-course/"},
    {"skill": "ML / AI",       "title": "ML Specialization – Andrew Ng",    "platform": "Coursera",         "duration": "2 months", "level": "Beginner",          "color": "blue",   "free": False, "url": "https://www.coursera.org/specializations/machine-learning-introduction"},
    {"skill": "Python",        "title": "100 Days of Code: Python",         "platform": "Udemy",            "duration": "6 weeks",  "level": "Beginner",          "color": "green",  "free": False, "url": "https://www.udemy.com/course/100-days-of-code/"},
    {"skill": "SQL",           "title": "SQL for Data Science",             "platform": "Kaggle (free)",    "duration": "2 weeks",  "level": "Beginner",          "color": "amber",  "free": True,  "url": "https://www.kaggle.com/learn/intro-to-sql"},
    {"skill": "System Design", "title": "System Design Interview – Xu",     "platform": "Book + YouTube",   "duration": "1 month",  "level": "Intermediate",      "color": "purple", "free": False, "url": "https://www.amazon.in/System-Design-Interview-Insiders-Guide/dp/B08CMF2CQF"},
    {"skill": "ML / AI",       "title": "Fast.ai – Practical Deep Learning","platform": "fast.ai (free)",   "duration": "6 weeks",  "level": "Intermediate",      "color": "blue",   "free": True,  "url": "https://www.fast.ai/"},
]

filtered = [r for r in resources if skill_filter == "All" or r["skill"] == skill_filter]

cols = st.columns(2)
for i, r in enumerate(filtered):
    with cols[i % 2]:
        free_badge = '<span class="badge badge-success">Free</span>' if r["free"] else '<span class="badge badge-warning">Paid</span>'
        st.markdown(f"""
        <div class="card" style="margin-bottom:12px;">
            <div style="display:flex; align-items:flex-start; justify-content:space-between; margin-bottom:8px;">
                <div>
                    <span class="badge badge-{'info' if r['color']=='blue' else 'purple' if r['color']=='purple' else 'success' if r['color']=='green' else 'warning'}" style="margin-bottom:6px; display:inline-block;">{r['skill']}</span>
                    <p style="font-size:14px; font-weight:600; color:#111827; margin:0 0 3px;">{r['title']}</p>
                    <p style="font-size:12px; color:#6b7280; margin:0;">{r['platform']}</p>
                </div>
                {free_badge}
            </div>
            <div style="display:flex; gap:16px; font-size:12px; color:#6b7280; margin-top:10px; border-top:1px solid #f3f4f6; padding-top:10px;">
                <span>⏱ {r['duration']}</span>
                <span>📶 {r['level']}</span>
                <a href="{r['url']}" target="_blank" style="color:#1a56db; margin-left:auto; font-weight:500; text-decoration:none;">Open →</a>
            </div>
        </div>
        """, unsafe_allow_html=True)
