import streamlit as st

st.set_page_config(page_title="Skill Gap", page_icon="📊", layout="wide")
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
    <h1 class="page-title">📊 Skill Gap Analysis</h1>
    <p class="page-subtitle">See where you stand versus what top companies want.</p>
</div>
""", unsafe_allow_html=True)

role = st.selectbox("Choose target role", ["SWE Intern", "AI/ML Intern", "Data Science Intern", "Cloud Intern"])

st.markdown("<br>", unsafe_allow_html=True)

skills_data = {
    "SWE Intern":           [("Python", 85, 90), ("Data Structures", 45, 85), ("System Design", 30, 70), ("SQL", 70, 75), ("Git / CI-CD", 80, 80)],
    "AI/ML Intern":         [("Python", 85, 95), ("ML Frameworks", 60, 90), ("Mathematics", 55, 85), ("Data Wrangling", 70, 80), ("Research Reading", 40, 75)],
    "Data Science Intern":  [("Python", 85, 90), ("SQL", 70, 90), ("Statistics", 50, 85), ("Visualization", 65, 75), ("ML Basics", 60, 80)],
    "Cloud Intern":         [("AWS/GCP/Azure", 40, 85), ("Linux/Bash", 60, 80), ("Networking", 35, 75), ("Docker/K8s", 30, 70), ("Python", 85, 75)],
}

skills = skills_data.get(role, [])

col1, col2 = st.columns([1.5, 1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">Your skills vs. requirement</p>', unsafe_allow_html=True)

    for name, yours, required in skills:
        gap = required - yours
        badge_t = "success" if gap <= 0 else "warning" if gap <= 20 else "danger"
        badge_l = "✅ Met" if gap <= 0 else f"⚠️ -{gap}%" if gap <= 20 else f"❌ -{gap}%"

        st.markdown(f"""
        <div style="margin-bottom:18px;">
            <div style="display:flex; justify-content:space-between; margin-bottom:5px;">
                <span style="font-size:13px; font-weight:600; color:#374151;">{name}</span>
                <span class="badge badge-{badge_t}">{badge_l}</span>
            </div>
            <div style="position:relative; height:8px; background:#f3f4f6; border-radius:4px; overflow:hidden;">
                <div style="position:absolute; height:100%; width:{required}%; background:#e5e7eb; border-radius:4px;"></div>
                <div style="position:absolute; height:100%; width:{yours}%; background:{'#059669' if gap<=0 else '#d97706' if gap<=20 else '#dc2626'}; border-radius:4px;"></div>
            </div>
            <div style="display:flex; justify-content:space-between; margin-top:3px;">
                <span style="font-size:10px; color:#9ca3af;">Your level: {yours}%</span>
                <span style="font-size:10px; color:#9ca3af;">Required: {required}%</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">📌 Priority gaps to close</p>', unsafe_allow_html=True)

    gaps = sorted([(n, r - y, r) for n, y, r in skills if r > y], key=lambda x: -x[1])
    for name, gap, req in gaps:
        st.markdown(f"""
        <div style="padding:10px 0; border-bottom:1px solid #f9fafb;">
            <p style="font-size:13px; font-weight:600; color:#111827; margin:0 0 2px;">{name}</p>
            <p style="font-size:12px; color:#6b7280; margin:0;">Close a <span style="color:#dc2626; font-weight:600;">{gap}%</span> gap · Target: {req}%</p>
        </div>
        """, unsafe_allow_html=True)

    if not gaps:
        st.markdown('<p style="font-size:13px; color:#059669; padding:12px 0;">✅ You meet all requirements for this role!</p>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
