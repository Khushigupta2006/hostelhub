import streamlit as st
from db import conn, c

# ================= LOGIN =================
def login():
    st.subheader("Login")

    username = st.text_input("Username", key="login_username")
    password = st.text_input("Password", type="password", key="login_password")

    if st.button("Login", key="login_btn"):
        c.execute("SELECT * FROM users WHERE username=? AND password=?",
                  (username, password))
        user = c.fetchone()

        if user:
            st.session_state.user = user[1]
            st.session_state.role = user[3]

            # ===== STUDENT DATA =====
            st.session_state.reg_no = user[7] if len(user) > 7 else ""
            st.session_state.emergency_contact = user[8] if len(user) > 8 else ""

            # ===== ADMIN DATA =====
            st.session_state.name = user[4] if len(user) > 4 else ""
            st.session_state.phone = user[5] if len(user) > 5 else ""
            st.session_state.authority_role = user[6] if len(user) > 6 else ""
            st.session_state.authority_name = user[7] if len(user) > 7 else ""

            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid credentials")


# ================= REGISTER =================
def register():
    st.subheader("Register")

    role = st.selectbox("Role", ["student", "admin"], key="reg_role")

    username = st.text_input("Username", key="reg_username")
    password = st.text_input("Password", type="password", key="reg_password")

    # ===== STUDENT =====
    if role == "student":
        phone = st.text_input("Phone", key="reg_phone")
        flat = st.text_input("Flat No", key="reg_flat")
        trade = st.text_input("Trade", key="reg_trade")

        reg_no = st.text_input("Registration Number", key="reg_regno")
        emergency = st.text_input("Emergency Contact", key="reg_emergency")

        if st.button("Register", key="reg_student_btn"):
            c.execute("""
            INSERT INTO users(username,password,role,phone,flat,trade,reg_no,emergency_contact)
            VALUES(?,?,?,?,?,?,?,?)
            """, (username, password, role, phone, flat, trade, reg_no, emergency))

            conn.commit()
            st.success("Student Registered")

    # ===== ADMIN =====
    else:
        name = st.text_input("Full Name", key="admin_name")
        phone = st.text_input("Phone Number", key="admin_phone")

        authority_role = st.selectbox(
            "Authority Role",
            ["Warden", "Mess Manager", "Maintenance", "Security"],
            key="admin_role"
        )

        authority_name = st.text_input("Authority Name", key="admin_auth_name")

        if st.button("Register", key="reg_admin_btn"):
            c.execute("""
            INSERT INTO users(username,password,role,name,phone,trade,flat)
            VALUES(?,?,?,?,?,?,?)
            """, (
                username,
                password,
                role,
                name,
                phone,
                authority_role,
                authority_name
            ))

            conn.commit()
            st.success("Admin Registered Successfully")