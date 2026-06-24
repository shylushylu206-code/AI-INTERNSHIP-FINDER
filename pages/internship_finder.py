import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from models.internship_matcher import match_internships

st.set_page_config(page_title="Find Internships", page_icon="🔍", layout="wide")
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
    <h1 class="page-title">🔍 Find Internships</h1>
    <p class="page-subtitle">Enter your skills and get AI-matched internship opportunities from real data.</p>
</div>
""", unsafe_allow_html=True)

# ── Skill Input ──────────────────────────────────────────────────────────────
st.markdown('<div class="card" style="margin-bottom:20px;">', unsafe_allow_html=True)
st.markdown('<p class="card-title">🧠 Enter Your Skills</p>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])
with col1:
    skills_input = st.text_input(
        "Your skills",
        placeholder="e.g. Python, Machine Learning, SQL, Docker",
        label_visibility="collapsed"
    )
with col2:
    search_btn = st.button("🔍 Find Matches", use_container_width=True, type="primary")

st.markdown('<p style="font-size:12px; color:#555b7a; margin-top:6px;">Separate skills with commas. The more skills you add, the better the match!</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Filters ──────────────────────────────────────────────────────────────────
col_f1, col_f2, col_f3 = st.columns(3)
with col_f1:
    location_filter = st.selectbox("📍 Filter by Location", ["All", "Bangalore", "Hyderabad", "Mumbai", "Chennai", "Pune", "Noida", "Remote"])
with col_f2:
    min_score = st.slider("🎯 Minimum Match Score", 0, 100, 30, step=5)
with col_f3:
    sort_by = st.selectbox("↕️ Sort by", ["Best Match", "Company A-Z"])

st.markdown("<br>", unsafe_allow_html=True)

# ── Results ──────────────────────────────────────────────────────────────────
if search_btn and skills_input:
    user_skills = [s.strip() for s in skills_input.split(",") if s.strip()]

    with st.spinner("Finding your best matches..."):
        results = match_internships(user_skills, file_path="data/internships.csv")

    # Apply filters
    results = results[results["Score"] >= min_score]
    if location_filter != "All":
        results = results[results["Location"].str.contains(location_filter, case=False)]
    if sort_by == "Company A-Z":
        results = results.sort_values("Company")

    if results.empty:
        st.markdown("""
        <div class="info-box">
            😕 No matches found. Try lowering the minimum score or adding more skills.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f'<p style="font-size:13px; color:#8b92b3; margin-bottom:12px;">✅ Found <strong style="color:#ffffff;">{len(results)}</strong> matching internships for your skills.</p>', unsafe_allow_html=True)

        # Color map for company logos
        colors = ["green", "blue", "purple", "amber"]

        for i, (_, row) in enumerate(results.iterrows()):
            score = row["Score"]
            color = colors[i % len(colors)]
            logo  = row["Company"][0].upper()

            if score >= 80:
                badge_type = "success"
            elif score >= 50:
                badge_type = "info"
            else:
                badge_type = "warning"

            matched_skills = row["Matched Skills"] if row["Matched Skills"] else "None"

            st.markdown(f"""
            <div class="card" style="margin-bottom:10px; padding:16px 20px;">
                <div style="display:flex; align-items:center; gap:14px;">
                    <div class="company-logo cl-{color}" style="width:44px; height:44px; font-size:16px;">{logo}</div>
                    <div style="flex:1;">
                        <div style="display:flex; align-items:center; gap:8px; margin-bottom:4px;">
                            <span style="font-size:15px; font-weight:600; color:#ffffff;">{row['Company']}</span>
                            <span style="font-size:13px; color:#8b92b3;">·</span>
                            <span style="font-size:13px; color:#8b92b3;">{row['Title']}</span>
                        </div>
                        <div style="display:flex; align-items:center; gap:8px;">
                            <span style="font-size:12px; color:#555b7a;">📍 {row['Location']}</span>
                            <span style="font-size:12px; color:#555b7a;">·</span>
                            <span style="font-size:12px; color:#34d399;">✅ Matched: {matched_skills}</span>
                        </div>
                    </div>
                    <div style="text-align:right; flex-shrink:0;">
                        <span class="badge badge-{badge_type}" style="font-size:13px; padding:6px 14px;">{score}% match</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

elif search_btn and not skills_input:
    st.markdown("""
    <div class="info-box">
        ⚠️ Please enter at least one skill to search.
    </div>
    """, unsafe_allow_html=True)

else:
    # Show all internships by default
    st.markdown('<p style="font-size:13px; color:#8b92b3; margin-bottom:12px;">Showing all available internships. Enter your skills above to get match scores.</p>', unsafe_allow_html=True)

    try:
        df = pd.read_csv("data/internships.csv")
        if location_filter != "All":
            df = df[df["Location"].str.contains(location_filter, case=False)]

        colors = ["green", "blue", "purple", "amber"]
        for i, (_, row) in enumerate(df.iterrows()):
            color = colors[i % len(colors)]
            logo  = row["Company"][0].upper()
            st.markdown(f"""
            <div class="card" style="margin-bottom:10px; padding:16px 20px;">
                <div style="display:flex; align-items:center; gap:14px;">
                    <div class="company-logo cl-{color}" style="width:44px; height:44px; font-size:16px;">{logo}</div>
                    <div style="flex:1;">
                        <div style="margin-bottom:4px;">
                            <span style="font-size:15px; font-weight:600; color:#ffffff;">{row['Company']}</span>
                            <span style="font-size:13px; color:#8b92b3;"> · {row['Title']}</span>
                        </div>
                        <span style="font-size:12px; color:#555b7a;">📍 {row['Location']} · 🛠 {row['Skills']}</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    except Exception as e:
        st.error(f"Could not load internships.csv: {e}")
