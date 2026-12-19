import streamlit as st

from auth import verify_credentials

st.set_page_config(
    page_title="CTI job role mapper",
    layout="wide",
    initial_sidebar_state="expanded",
)


if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


def login_form() -> None:
    st.title("Login")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")

    if submitted:
        if verify_credentials(username.strip(), password):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Invalid username or password.")


if not st.session_state.authenticated:
    login_form()
    st.stop()

if st.sidebar.button("Log out"):
    st.session_state.authenticated = False
    st.rerun()

home = st.Page("views/home.py", title="All articles", default=True)
ciso = st.Page("views/ciso.py", title="CISO")
comms = st.Page("views/communication_team.py", title="Communication Team")
cti = st.Page("views/cti_analyst.py", title="CTI Analyst")
dfir = st.Page("views/dfir.py", title="DFIR")
soc = st.Page("views/soc_analyst.py", title="SOC Analyst")
pentester = st.Page("views/penetration_tester.py", title="Penetration Tester")

nav = st.navigation([home, ciso, comms, cti, dfir, soc, pentester])
nav.run()
