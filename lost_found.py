import streamlit as st
from db import conn, c
from utils.ui import status_badge

# ================= STUDENT =================
def lost_found_ui():
    st.subheader("🔍 Lost & Found")

    item = st.text_input("Item Name")
    type_ = st.selectbox("Type", ["Lost", "Found"])

    if st.button("Submit"):
        if item.strip() == "":
            st.warning("Enter item name")
        else:
            c.execute(
                "INSERT INTO lost_found(user,item,type) VALUES(?,?,?)",
                (st.session_state.user, item, type_)
            )
            conn.commit()
            st.success("Submitted")

    st.divider()

    # ===== VIEW =====
    search = st.text_input("Search Item")

    c.execute("SELECT * FROM lost_found")
    for r in c.fetchall():
        if search.lower() in r[2].lower():
            st.markdown(
                f"{r[2]} ({r[3]}) | {status_badge(r[4])}",
                unsafe_allow_html=True
            )


# ================= ADMIN =================
def admin_lost_found():
    st.subheader("🔍 Manage Lost & Found")

    search = st.text_input("Search Item")

    c.execute("SELECT * FROM lost_found")
    for r in c.fetchall():

        if search.lower() not in r[2].lower():
            continue

        col1, col2, col3, col4 = st.columns([4,1,1,1])

        col1.markdown(
            f"{r[2]} ({r[3]}) | {status_badge(r[4])}",
            unsafe_allow_html=True
        )

        if col2.button("In Process", key=f"lf1{r[0]}"):
            c.execute(
                "UPDATE lost_found SET status='In Process' WHERE id=?",
                (r[0],)
            )
            conn.commit()

        if col3.button("Done", key=f"lf2{r[0]}"):
            c.execute(
                "UPDATE lost_found SET status='Done' WHERE id=?",
                (r[0],)
            )
            conn.commit()

        if col4.button("Delete", key=f"lf3{r[0]}"):
            c.execute("DELETE FROM lost_found WHERE id=?", (r[0],))
            conn.commit()