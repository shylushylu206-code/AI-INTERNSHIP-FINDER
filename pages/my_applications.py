import streamlit as st
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.auth import get_applications, add_application, update_application_status, delete_application

st.set_page_config(page_title="My Applications", page_icon="📋", layout="wide")
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""<div class="sidebar-logo"><div class="logo-icon">💼</div><span class="logo-text">InternAI</span></div>""", unsafe_allow_html=True)
    st.markdown('<p class="nav-section">MAIN</p>', unsafe_allow_html=True)
    st.page_link("app.py",                          label="🏠  Dashboard")
    st.page_link("pages/internship_finder.py",      label="🔍  Find Internships")
    st.page_link("pages/resume_analyzer.py",        label="📄  Resume Analyzer")
    st.page_link("pages/career_roadmap.py",         label="🗺️  Career Roadmap")
    st.markdown('<p class="nav-section">PREPARE</p>', unsafe_allow_html=True)
    st.page_link("pages/interview_coach.py",        label="🎤  Interview Coach")
    st.page_link("pages/skill_gap.py",              label="📊  Skill Gap")
    st.page_link("pages/learning_recommender.py",   label="💡  Learning Paths")
    st.markdown('<p class="nav-section">MY ACCOUNT</p>', unsafe_allow_html=True)
    st.page_link("pages/my_applications.py",        label="📋  My Applications")
    st.markdown("---")
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user = {}
        st.switch_page("pages/login.py")

# Auth guard
if not st.session_state.get("logged_in"):
    st.switch_page("pages/login.py")

user = st.session_state.user

st.markdown(f"""
<div class="page-header">
    <h1 class="page-title">📋 My Applications</h1>
    <p class="page-subtitle">Track all your internship applications in one place.</p>
</div>
""", unsafe_allow_html=True)

# ── Add New Application ───────────────────────────────────────────────────────
with st.expander("➕ Add New Application", expanded=False):
    col1, col2, col3 = st.columns(3)
    with col1:
        new_company  = st.text_input("Company", placeholder="e.g. Google")
    with col2:
        new_role     = st.text_input("Role", placeholder="e.g. SWE Intern")
    with col3:
        new_location = st.text_input("Location", placeholder="e.g. Bangalore")

    if st.button("Add Application", type="primary"):
        if new_company and new_role:
            add_application(user["id"], new_company, new_role, new_location)
            st.success(f"Added application for {new_role} at {new_company}!")
            st.rerun()
        else:
            st.error("Please fill in at least Company and Role.")

st.markdown("<br>", unsafe_allow_html=True)

# ── Applications List ─────────────────────────────────────────────────────────
applications = get_applications(user["id"])

status_colors = {
    "Applied":    ("purple", "#a78bfa"),
    "In Review":  ("blue",   "#60a5fa"),
    "Interview":  ("amber",  "#fbbf24"),
    "Offered":    ("green",  "#34d399"),
    "Rejected":   ("danger", "#f87171"),
}

if not applications:
    st.markdown("""
    <div style="text-align:center; padding:60px 20px; color:#555b7a;">
        <p style="font-size:48px;">📋</p>
        <p style="font-size:16px; font-weight:600; color:#8b92b3;">No applications yet</p>
        <p style="font-size:13px;">Add your first application above or apply from the Find Internships page.</p>
    </div>
    """, unsafe_allow_html=True)
else:
    # Summary metrics
    total     = len(applications)
    in_review = sum(1 for a in applications if a[4] == "In Review")
    interviews= sum(1 for a in applications if a[4] == "Interview")
    offered   = sum(1 for a in applications if a[4] == "Offered")

    c1, c2, c3, c4 = st.columns(4)
    for col, label, val, delta_class in [
        (c1, "📨 Total Applied",  total,      "info"),
        (c2, "🔍 In Review",      in_review,  "info"),
        (c3, "🎤 Interviews",     interviews, "warning"),
        (c4, "🎉 Offers",         offered,    "positive"),
    ]:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">{label}</p>
                <p class="metric-value">{val}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Applications table
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">All Applications</p>', unsafe_allow_html=True)

    for app in applications:
        app_id, company, role, location, status, applied_at = app
        badge_type, _ = status_colors.get(status, ("purple", "#a78bfa"))
        logo = company[0].upper()

        col_info, col_status, col_action = st.columns([3, 1.5, 1])

        with col_info:
            st.markdown(f"""
            <div style="display:flex; align-items:center; gap:12px; padding:8px 0;">
                <div class="company-logo cl-blue">{logo}</div>
                <div>
                    <p class="int-name">{company} — {role}</p>
                    <p class="int-loc">📍 {location or 'N/A'} · Applied: {applied_at[:10]}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col_status:
            new_status = st.selectbox(
                "Status",
                ["Applied", "In Review", "Interview", "Offered", "Rejected"],
                index=["Applied", "In Review", "Interview", "Offered", "Rejected"].index(status),
                key=f"status_{app_id}",
                label_visibility="collapsed"
            )
            if new_status != status:
                update_application_status(app_id, new_status)
                st.rerun()

        with col_action:
            if st.button("🗑", key=f"del_{app_id}", help="Delete application"):
                delete_application(app_id)
                st.rerun()

        st.markdown("<hr style='border:none; border-top:1px solid #2a2d3e; margin:0;'>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
