import streamlit as st
import sys
import os
import pdfplumber

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from models.ats_agent import get_resume_skills
from models.resume_agent import analyze_resume
from models.internship_matcher import match_internships

st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="wide")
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
    <h1 class="page-title">📄 Resume Analyzer</h1>
    <p class="page-subtitle">Upload your resume — AI will extract your skills, analyze it, and find matching internships.</p>
</div>
""", unsafe_allow_html=True)

# ── Upload Section ────────────────────────────────────────────────────────────
st.markdown('<div class="card" style="margin-bottom:20px;">', unsafe_allow_html=True)
st.markdown('<p class="card-title">📎 Upload Your Resume</p>', unsafe_allow_html=True)

col_up, col_btn = st.columns([3, 1])
with col_up:
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"], label_visibility="collapsed")
with col_btn:
    analyze_btn = st.button("🔍 Analyze Resume", use_container_width=True, type="primary")

st.markdown('<p style="font-size:12px; color:#555b7a; margin-top:6px;">Only PDF files supported. Make sure your resume is text-based (not scanned image).</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── Analysis ──────────────────────────────────────────────────────────────────
if uploaded_file and analyze_btn:

    # Step 1 — Extract text from PDF
    with st.spinner("📖 Reading your resume..."):
        try:
            with pdfplumber.open(uploaded_file) as pdf:
                resume_text = "\n".join(
                    page.extract_text() for page in pdf.pages if page.extract_text()
                )
        except Exception as e:
            st.error(f"Could not read PDF: {e}")
            st.stop()

    if not resume_text.strip():
        st.error("Could not extract text from your PDF. Make sure it is not a scanned image.")
        st.stop()

    # Step 2 — Extract skills using ats_agent
    with st.spinner("🧠 Extracting your skills with AI..."):
        try:
            skills_raw = get_resume_skills(resume_text)
            skills_list = [s.strip() for s in skills_raw.split(",") if s.strip()]
        except Exception as e:
            st.error(f"Skill extraction failed. Make sure Ollama is running: {e}")
            st.stop()

    # Step 3 — Analyze resume using resume_agent
    with st.spinner("📊 Analyzing your resume..."):
        try:
            analysis = analyze_resume(resume_text)
        except Exception as e:
            analysis = "Could not generate analysis. Make sure Ollama is running."

    # Step 4 — Match internships
    with st.spinner("🔍 Finding matching internships..."):
        try:
            matches = match_internships(skills_list, file_path="data/internships.csv")
            top_matches = matches[matches["Score"] > 0].head(5)
        except Exception as e:
            top_matches = None

    # ── Show Results ──────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    # Left — Extracted Skills
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<p class="card-title">🛠 Extracted Skills</p>', unsafe_allow_html=True)

        if skills_list:
            skills_html = "".join([
                f'<span class="badge badge-info" style="margin:3px; display:inline-block;">{s}</span>'
                for s in skills_list
            ])
            st.markdown(f'<div style="line-height:2.2;">{skills_html}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#8b92b3; font-size:13px;">No skills found. Try a more detailed resume.</p>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # Right — AI Analysis
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<p class="card-title">🤖 AI Resume Analysis</p>', unsafe_allow_html=True)
        st.markdown(f'<p style="font-size:13px; color:#c8cce0; line-height:1.7;">{analysis}</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Bottom — Matched Internships
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="card-title">🎯 Top Internship Matches Based on Your Resume</p>', unsafe_allow_html=True)

    if top_matches is not None and not top_matches.empty:
        colors = ["green", "blue", "purple", "amber"]
        for i, (_, row) in enumerate(top_matches.iterrows()):
            score      = row["Score"]
            color      = colors[i % len(colors)]
            logo       = row["Company"][0].upper()
            badge_type = "success" if score >= 80 else "info" if score >= 50 else "warning"

            st.markdown(f"""
            <div class="internship-row">
                <div class="company-logo cl-{color}">{logo}</div>
                <div class="int-info">
                    <p class="int-name">{row['Company']} — {row['Title']}</p>
                    <p class="int-loc">📍 {row['Location']} · ✅ Matched: {row['Matched Skills']}</p>
                </div>
                <span class="badge badge-{badge_type}">{score}% match</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<p style="font-size:13px; color:#8b92b3;">No strong matches found. Try uploading a more detailed resume.</p>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

elif analyze_btn and not uploaded_file:
    st.markdown('<div class="info-box">⚠️ Please upload a PDF resume first.</div>', unsafe_allow_html=True)

else:
    # Empty state
    st.markdown("""
    <div style="text-align:center; padding:60px 20px; color:#555b7a;">
        <p style="font-size:48px; margin-bottom:12px;">📄</p>
        <p style="font-size:16px; font-weight:600; color:#8b92b3;">Upload your resume to get started</p>
        <p style="font-size:13px; margin-top:6px;">AI will extract your skills, analyze your resume and find the best matching internships for you.</p>
    </div>
    """, unsafe_allow_html=True)
