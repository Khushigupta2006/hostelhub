import streamlit as st

def status_badge(status):
    colors = {
        "Pending": "#f39c12",
        "In Process": "#8e44ad",
        "Done": "#27ae60"
    }
    return f"<span style='background:{colors.get(status,'gray')};padding:5px 10px;border-radius:10px;color:white'>{status}</span>"

def premium_card(title, value, color):
    st.markdown(f"""
    <div style="padding:20px;border-radius:15px;background:{color};color:white;text-align:center">
    <h4>{title}</h4><h2>{value}</h2></div>
    """, unsafe_allow_html=True)

def sidebar_menu(role):
    st.sidebar.title("🏠 HostelHub")

    # ===== PROFILE + LOGOUT =====
    st.sidebar.write(f"👤 {st.session_state.get('user','')}")

    if st.sidebar.button("🔓 Logout"):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()

    if role == "student":
        return st.sidebar.radio("Menu", [
            "Dashboard","Complaints","Leave","Lost & Found",
            "Feedback","Visitor","Anonymous Box",
            "Outpass","Entrypass","Notice","Edit Profile"
        ])
    else:
        return st.sidebar.radio("Menu", [
            "Dashboard","Manage Complaints","Manage Leaves",
            "Manage Lost & Found","Manage Feedback",
            "Manage Visitors","Manage Students",
            "Manage Anonymous","Manage Passes",
            "Manage Notice","Edit Profile"
        ])

def show_notifications(user):
    st.info(f"🔔 Notifications for {user}")