import streamlit as st
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))
from utils.auth import get_skills, get_applications

st.set_page_config(
    page_title="AI Internship Finder",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Auth Guard ───────────────────────────────────────────────────────────────
if not st.session_state.get("logged_in"):
    st.switch_page("pages/login.py")

user = st.session_state.user

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <div class="logo-icon">💼</div>
        <span class="logo-text">InternAI</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p class="nav-section">MAIN</p>', unsafe_allow_html=True)
    st.page_link("app.py",                         label="🏠  Dashboard")
    st.page_link("pages/internship_finder.py",     label="🔍  Find Internships")
    st.page_link("pages/resume_analyzer.py",       label="📄  Resume Analyzer")
    st.page_link("pages/career_roadmap.py",        label="🗺️  Career Roadmap")

    st.markdown('<p class="nav-section">PREPARE</p>', unsafe_allow_html=True)
    st.page_link("pages/interview_coach.py",       label="🎤  Interview Coach")
    st.page_link("pages/skill_gap.py",             label="📊  Skill Gap")
    st.page_link("pages/learning_recommender.py",  label="💡  Learning Paths")

    st.markdown('<p class="nav-section">MY ACCOUNT</p>', unsafe_allow_html=True)
    st.page_link("pages/my_applications.py",       label="📋  My Applications")

    st.markdown("---")
    st.markdown(f'<p style="font-size:13px; color:#8b92b3; padding:0 4px;">👤 {user["name"]}</p>', unsafe_allow_html=True)
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user = {}
        st.switch_page("pages/login.py")

# ── Real user data ────────────────────────────────────────────────────────────
applications = get_applications(user["id"])
total_apps   = len(applications)
in_review    = sum(1 for a in applications if a[4] == "In Review")
interviews   = sum(1 for a in applications if a[4] == "Interview")

# Greet based on time
from datetime import datetime
hour = datetime.now().hour
greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 17 else "Good evening"

# ── Dashboard Header ──────────────────────────────────────────────────────────
st.markdown(f"""
<div class="page-header">
    <h1 class="page-title">{greeting}, {user['name'].split()[0]} 👋</h1>
    <p class="page-subtitle">Here's your internship search overview for today.</p>
</div>
""", unsafe_allow_html=True)

# ── Metric Cards ──────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <p class="metric-label">🔍 Matches Available</p>
        <p class="metric-value">25</p>
        <p class="metric-delta info">View in Find Internships</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-label">📨 Applications Sent</p>
        <p class="metric-value">{total_apps}</p>
        <p class="metric-delta info">{in_review} in review</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-label">🎤 Interviews</p>
        <p class="metric-value">{interviews}</p>
        <p class="metric-delta {'positive' if interviews > 0 else 'info'}">{'Prepare now!' if interviews > 0 else 'Keep applying'}</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    saved_skills = get_skills(user["id"])
    skill_count  = len(saved_skills.split(",")) if saved_skills else 0
    st.markdown(f"""
    <div class="metric-card">
        <p class="metric-label">🛠 Skills Saved</p>
        <p class="metric-value">{skill_count}</p>
        <p class="metric-delta info">From resume analyzer</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Top Matches + Skill Gap ───────────────────────────────────────────────────
col_left, col_right = st.columns([1.4, 1])

with col_left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">⭐ Top Internship Matches</p>', unsafe_allow_html=True)

    internships = [
        {"logo": "G", "color": "green",  "company": "Google",    "role": "SWE Intern",         "location": "Bangalore · ₹80k/mo",   "badge": "95% match", "badge_type": "success"},
        {"logo": "M", "color": "blue",   "company": "Microsoft", "role": "AI Intern",           "location": "Hyderabad · ₹75k/mo",   "badge": "91% match", "badge_type": "info"},
        {"logo": "F", "color": "purple", "company": "Flipkart",  "role": "Data Science Intern", "location": "Bangalore · Remote",     "badge": "Applied",   "badge_type": "purple"},
        {"logo": "A", "color": "amber",  "company": "Amazon",    "role": "Cloud Intern",        "location": "Pune · Hybrid · ₹70k/mo","badge": "88% match", "badge_type": "info"},
    ]
    for i in internships:
        st.markdown(f"""
        <div class="internship-row">
            <div class="company-logo cl-{i['color']}">{i['logo']}</div>
            <div class="int-info">
                <p class="int-name">{i['company']} — {i['role']}</p>
                <p class="int-loc">{i['location']}</p>
            </div>
            <span class="badge badge-{i['badge_type']}">{i['badge']}</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">📊 Skill Gap Overview</p>', unsafe_allow_html=True)

    skills = [
        ("Python",        85, "#1D9E75"),
        ("ML / AI",       60, "#378ADD"),
        ("SQL",           70, "#7F77DD"),
        ("DSA",           45, "#EF9F27"),
        ("System Design", 30, "#E24B4A"),
    ]
    for name, pct, color in skills:
        st.markdown(f"""
        <div class="skill-row">
            <span class="skill-name">{name}</span>
            <div class="skill-bar-bg">
                <div class="skill-bar" style="width:{pct}%; background:{color};"></div>
            </div>
            <span class="skill-pct">{pct}%</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Quick Actions + Recent Applications ───────────────────────────────────────
col_a, col_b = st.columns(2)

with col_a:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">⚡ Quick Actions</p>', unsafe_allow_html=True)
    actions = [
        ("📄", "Upload / Re-analyze Resume",  "pages/resume_analyzer.py"),
        ("🎤", "Start Mock Interview",         "pages/interview_coach.py"),
        ("🗺️", "View Career Roadmap",          "pages/career_roadmap.py"),
        ("🔍", "Find Internship Matches",      "pages/internship_finder.py"),
        ("📋", "Track My Applications",        "pages/my_applications.py"),
    ]
    for icon, label, page in actions:
        st.markdown(f"""
        <a href="/{page.replace('pages/','').replace('.py','')}" class="action-btn">
            <span class="action-icon">{icon}</span> {label}
        </a>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_b:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">📋 Recent Applications</p>', unsafe_allow_html=True)

    if applications:
        status_color = {"Applied": "#a78bfa", "In Review": "#60a5fa", "Interview": "#fbbf24", "Offered": "#34d399", "Rejected": "#f87171"}
        for app in applications[:5]:
            _, company, role, location, status, applied_at = app
            color = status_color.get(status, "#8b92b3")
            st.markdown(f"""
            <div class="activity-row">
                <div class="activity-dot" style="background:{color};"></div>
                <div class="activity-content">
                    <p class="activity-text">{company} — {role}</p>
                    <p class="activity-time">{status} · {applied_at[:10]}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align:center; padding:30px 0; color:#555b7a;">
            <p style="font-size:13px;">No applications yet.<br>Start applying from Find Internships!</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
