import streamlit as st
import plotly.express as px

from db import init_db, conn, c
from auth import login, register
from utils.ui import sidebar_menu, premium_card, status_badge, show_notifications

# ===== MODULE IMPORTS =====
from modules.notice import notice_ui, admin_notice
from modules.passes import outpass_ui, entrypass_ui
from modules.anonymous_box import anonymous_ui, admin_anonymous_ui

# ================= INIT =================
init_db()
st.set_page_config(page_title="HostelHub", layout="wide")
# ===== BACKGROUND IMAGE =====
st.markdown(f"""
<style>
.stApp {{
    background-image: url("https://c8.alamy.com/comp/J78EFB/hostel-hand-pressing-a-button-on-blurred-background-concept-business-J78EFB.jpg");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

[data-testid="stHeader"] {{
    background: rgba(0,0,0,0);
}}

[data-testid="stToolbar"] {{
    right: 2rem;
}}

.main {{
    background: rgba(255, 255, 255, 0.85);
    padding: 20px;
    border-radius: 15px;
}}
</style>
""", unsafe_allow_html=True)
# ================= LOGIN =================
if "user" not in st.session_state:

    st.markdown("<h1 style='text-align:center;'>🏠 HostelHub</h1>", unsafe_allow_html=True)
    st.markdown("<br><br><br>", unsafe_allow_html=True)

    # Push login to bottom using spacing
    st.markdown("<div style='height:300px'></div>", unsafe_allow_html=True)

    st.markdown("### 🔐 Access Panel")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        login()

    with tab2:
        register()

# ================= MAIN =================
else:
    role = st.session_state.role
    user = st.session_state.user

    choice = sidebar_menu(role)

    # ================= DASHBOARD =================
    if choice == "Dashboard":
        st.title("📊 Dashboard")

        # 🔔 Notifications
        if role == "student":
            show_notifications(user)
        else:
            st.info(f"🔔 Notifications for {st.session_state.get('authority_role','')}")

        # ===== PROFILE INFO DISPLAY =====
        if role == "student":
            st.markdown(f"""
            👤 Name: {st.session_state.get('name','')}  
            🆔 Reg No: {st.session_state.get('reg_no','')}  
            📚 Trade: {st.session_state.get('trade','')}  
            📞 Phone: {st.session_state.get('phone','')}  
            🏠 Flat: {st.session_state.get('flat','')}  
            """)
        else:
            st.markdown(f"""
            👤 Name: {st.session_state.get('name','')}  
            📞 Phone: {st.session_state.get('phone','')}  
            🏢 Role: {st.session_state.get('authority_role','')}  
            """)

        # ===== COUNTS =====
        c.execute("SELECT COUNT(*) FROM complaints")
        total = c.fetchone()[0]

        c.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'")
        pending = c.fetchone()[0]

        c.execute("SELECT COUNT(*) FROM complaints WHERE status='In Process'")
        inprocess = c.fetchone()[0]

        c.execute("SELECT COUNT(*) FROM complaints WHERE status='Done'")
        done = c.fetchone()[0]

        # ===== CARDS =====
        col1, col2, col3, col4 = st.columns(4)
        with col1: premium_card("Total", total, "#16a085")
        with col2: premium_card("Pending", pending, "#f39c12")
        with col3: premium_card("In Process", inprocess, "#8e44ad")
        with col4: premium_card("Done", done, "#2980b9")

        # ===== CHART =====
        fig = px.pie(
            values=[pending, inprocess, done],
            names=["Pending", "In Process", "Done"]
        )
        st.plotly_chart(fig, use_container_width=True)

        st.divider()

        # ================= COMPLAINTS =================
        st.subheader("🛠 Complaints")
        c.execute("SELECT * FROM complaints")
        for r in c.fetchall():
            st.markdown(f"{r[2]} | {r[3]} | {status_badge(r[4])}", unsafe_allow_html=True)

        # ================= LEAVES =================
        st.subheader("📝 Leaves")
        c.execute("SELECT * FROM leave_requests")
        for r in c.fetchall():
            st.markdown(f"{r[2]} → {r[3]} | {r[4]} | {status_badge(r[5])}", unsafe_allow_html=True)

        # ================= LOST & FOUND =================
        st.subheader("🔍 Lost & Found")
        c.execute("SELECT * FROM lost_found")
        for r in c.fetchall():
            st.markdown(f"{r[2]} ({r[3]}) | {status_badge(r[4])}", unsafe_allow_html=True)

        # ================= FEEDBACK =================
        st.subheader("🍽 Feedback")
        c.execute("SELECT * FROM feedback")
        for r in c.fetchall():
            st.markdown(f"{r[3]} | ⭐ {r[2]} | {status_badge(r[4])}", unsafe_allow_html=True)

        # ================= VISITORS =================
        st.subheader("👥 Visitors")
        c.execute("SELECT * FROM visitors")
        for r in c.fetchall():
            st.markdown(f"{r[2]} | {r[3]} | {status_badge(r[4])}", unsafe_allow_html=True)

        # ================= NOTICE =================
        st.subheader("📢 Notice")
        c.execute("SELECT * FROM notice ORDER BY id DESC LIMIT 5")
        for r in c.fetchall():
            st.markdown(f"**{r[1]}**  \n{r[2]}")

    # ================= EDIT PROFILE =================
    elif choice == "Edit Profile":
        st.subheader("✏️ Edit Profile")

        if role == "student":
            name = st.text_input("Name", st.session_state.get("name",""))
            trade = st.text_input("Trade", st.session_state.get("trade",""))
            phone = st.text_input("Phone", st.session_state.get("phone",""))
            flat = st.text_input("Flat No", st.session_state.get("flat",""))
            reg_no = st.text_input("Registration No", st.session_state.get("reg_no",""))

            if st.button("Update Profile"):
                c.execute("""
                UPDATE users SET name=?, trade=?, phone=?, flat=?, reg_no=?
                WHERE username=?
                """, (name, trade, phone, flat, reg_no, user))
                conn.commit()

                st.session_state.name = name
                st.session_state.trade = trade
                st.session_state.phone = phone
                st.session_state.flat = flat
                st.session_state.reg_no = reg_no

                st.success("Profile Updated Successfully")

        else:
            name = st.text_input("Name", st.session_state.get("name",""))
            phone = st.text_input("Phone", st.session_state.get("phone",""))
            authority_role = st.text_input("Authority Role", st.session_state.get("authority_role",""))

            if st.button("Update Profile"):
                c.execute("""
                UPDATE users SET name=?, phone=?, trade=?
                WHERE username=?
                """, (name, phone, authority_role, user))
                conn.commit()

                st.session_state.name = name
                st.session_state.phone = phone
                st.session_state.authority_role = authority_role

                st.success("Profile Updated Successfully")

    # ================= STUDENT =================
    elif role == "student":

        from modules.complaint import student_complaint
        from modules.leave import leave_ui
        from modules.lost_found import lost_found_ui
        from modules.feedback import feedback_ui
        from modules.visitor import visitor_ui

        if choice == "Complaints":
            student_complaint()
        elif choice == "Leave":
            leave_ui()
        elif choice == "Lost & Found":
            lost_found_ui()
        elif choice == "Feedback":
            feedback_ui()
        elif choice == "Visitor":
            visitor_ui()
        elif choice == "Anonymous Box":
            anonymous_ui()
        elif choice == "Outpass":
            outpass_ui()
        elif choice == "Entrypass":
            entrypass_ui()
        elif choice == "Notice":
            notice_ui()

    # ================= ADMIN =================
    else:
        from modules.complaint import admin_complaint
        from modules.leave import admin_leave
        from modules.admin_students import manage_students
        from modules.lost_found import admin_lost_found
        from modules.feedback import admin_feedback
        from modules.visitor import admin_visitor

        if choice == "Manage Complaints":
            admin_complaint()

        elif choice == "Manage Leaves":
            admin_leave()

        elif choice == "Manage Lost & Found":
            admin_lost_found()

        elif choice == "Manage Feedback":
            admin_feedback()

        elif choice == "Manage Visitors":
            admin_visitor()

        elif choice == "Manage Students":
            manage_students()

        elif choice == "Manage Anonymous":
            admin_anonymous_ui()

        elif choice == "Manage Passes":
            st.subheader("📋 Manage Passes")
            c.execute("SELECT * FROM passes ORDER BY id DESC")
            for r in c.fetchall():
                st.markdown(f"""
                👤 {r[3]} ({r[2]})  
                📅 {r[6]}  
                ⏱ {r[7]} → {r[8]}  
                📝 {r[5]}
                ---
                """)

        elif choice == "Manage Notice":
            admin_notice()