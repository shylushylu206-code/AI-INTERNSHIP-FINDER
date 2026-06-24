import streamlit as st
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.auth import signup_user, login_user

st.set_page_config(page_title="Login", page_icon="🔐", layout="centered")
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Extra centered card style
st.markdown("""
<style>
.login-wrap { max-width: 420px; margin: 60px auto 0; }
.login-title { font-size: 26px; font-weight: 700; color: #ffffff; text-align: center; margin-bottom: 4px; }
.login-sub   { font-size: 14px; color: #8b92b3; text-align: center; margin-bottom: 28px; }
</style>
""", unsafe_allow_html=True)

# Redirect if already logged in
if st.session_state.get("logged_in"):
    st.switch_page("app.py")

st.markdown('<div class="login-wrap">', unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; margin-bottom:20px;">
    <div style="width:56px; height:56px; background:#1a56db; border-radius:16px;
                display:inline-flex; align-items:center; justify-content:center; font-size:28px;">💼</div>
</div>
<p class="login-title">Welcome to InternAI</p>
<p class="login-sub">Login or create an account to get started</p>
""", unsafe_allow_html=True)

tab_login, tab_signup = st.tabs(["🔑 Login", "✨ Sign Up"])

# ── Login Tab ────────────────────────────────────────────────────────────────
with tab_login:
    st.markdown("<br>", unsafe_allow_html=True)
    email    = st.text_input("Email", placeholder="your@email.com", key="login_email")
    password = st.text_input("Password", type="password", placeholder="Your password", key="login_pass")
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("Login →", use_container_width=True, type="primary", key="login_btn"):
        if not email or not password:
            st.error("Please fill in all fields.")
        else:
            success, result = login_user(email, password)
            if success:
                st.session_state.logged_in = True
                st.session_state.user      = result
                st.success(f"Welcome back, {result['name']}! 👋")
                st.switch_page("app.py")
            else:
                st.error(result)

# ── Signup Tab ───────────────────────────────────────────────────────────────
with tab_signup:
    st.markdown("<br>", unsafe_allow_html=True)
    name      = st.text_input("Full Name", placeholder="Your full name", key="signup_name")
    email_s   = st.text_input("Email", placeholder="your@email.com", key="signup_email")
    password_s= st.text_input("Password", type="password", placeholder="Create a password", key="signup_pass")
    password_c= st.text_input("Confirm Password", type="password", placeholder="Confirm your password", key="signup_confirm")
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("Create Account →", use_container_width=True, type="primary", key="signup_btn"):
        if not name or not email_s or not password_s or not password_c:
            st.error("Please fill in all fields.")
        elif password_s != password_c:
            st.error("Passwords do not match.")
        elif len(password_s) < 6:
            st.error("Password must be at least 6 characters.")
        else:
            success, msg = signup_user(name, email_s, password_s)
            if success:
                st.success("Account created! Please login now.")
            else:
                st.error(msg)

st.markdown('</div>', unsafe_allow_html=True)
