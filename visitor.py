import streamlit as st
from db import conn, c
from utils.ui import status_badge

# ================= STUDENT =================
def visitor_ui():
    st.subheader("👥 Visitor Entry")

    name = st.text_input("Visitor Name")
    purpose = st.text_input("Purpose")

    if st.button("Add Visitor"):
        if name.strip() == "" or purpose.strip() == "":
            st.warning("Fill all fields")
        else:
            c.execute(
                "INSERT INTO visitors(user,name,purpose) VALUES(?,?,?)",
                (st.session_state.user, name, purpose)
            )
            conn.commit()
            st.success("Visitor added")

    st.divider()

    # ===== VIEW =====
    search = st.text_input("Search Visitor")

    c.execute("SELECT * FROM visitors")
    for r in c.fetchall():
        if search.lower() in r[2].lower():
            st.markdown(
                f"{r[2]} | {r[3]} | {status_badge(r[4])}",
                unsafe_allow_html=True
            )


# ================= ADMIN =================
def admin_visitor():
    st.subheader("👥 Manage Visitors")

    search = st.text_input("Search Visitor")

    c.execute("SELECT * FROM visitors")
    for r in c.fetchall():

        if search.lower() not in r[2].lower():
            continue

        col1, col2, col3, col4 = st.columns([4,1,1,1])

        col1.markdown(
            f"{r[2]} | {r[3]} | {status_badge(r[4])}",
            unsafe_allow_html=True
        )

        if col2.button("In Process", key=f"v1{r[0]}"):
            c.execute(
                "UPDATE visitors SET status='In Process' WHERE id=?",
                (r[0],)
            )
            conn.commit()

        if col3.button("Done", key=f"v2{r[0]}"):
            c.execute(
                "UPDATE visitors SET status='Done' WHERE id=?",
                (r[0],)
            )
            conn.commit()

        if col4.button("Delete", key=f"v3{r[0]}"):
            c.execute("DELETE FROM visitors WHERE id=?", (r[0],))
            conn.commit()