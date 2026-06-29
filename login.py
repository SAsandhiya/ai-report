import streamlit as st


def show_login():

    # Load stylesheet
    with open("assets/style.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # Centered login layout using columns
    _, center, _ = st.columns([1, 1.2, 1])

    with center:

        st.markdown(
            """
            <div class="login-card">
                <div class="login-logo">🤖</div>
                <div class="login-title">Research Studio</div>
                <div class="login-desc">Sign in to access your AI-powered workspace</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<br>", unsafe_allow_html=True)

        username = st.text_input(
            "Username",
            placeholder="Enter your username",
            label_visibility="collapsed",
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            label_visibility="collapsed",
        )

        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("🔐  Sign In", use_container_width=True):
            if username == "admin" and password == "admin123":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password. Please try again.")

        st.markdown(
            """
            <div style="text-align:center; margin-top:24px; color:#334155; font-size:0.8rem;">
                Demo credentials: <code style="color:#60a5fa;">admin</code> / <code style="color:#60a5fa;">admin123</code>
            </div>
            """,
            unsafe_allow_html=True,
        )
