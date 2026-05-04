import streamlit as st
from db import conn, c
from utils.ui import status_badge

# ================= STUDENT =================
def feedback_ui():
    st.subheader("🍽 Feedback")

    rating = st.slider("Rating", 1, 5)
    comment = st.text_area("Comment")

    if st.button("Submit"):
        if comment.strip() == "":
            st.warning("Enter comment")
        else:
            c.execute(
                "INSERT INTO feedback(user,rating,comment) VALUES(?,?,?)",
                (st.session_state.user, rating, comment)
            )
            conn.commit()
            st.success("Submitted")

    st.divider()

    # ===== VIEW =====
    search = st.text_input("Search Feedback")

    c.execute("SELECT * FROM feedback")
    for r in c.fetchall():
        if search.lower() in r[3].lower():
            st.markdown(
                f"{r[3]} | ⭐ {r[2]} | {status_badge(r[4])}",
                unsafe_allow_html=True
            )


# ================= ADMIN =================
def admin_feedback():
    st.subheader("🍽 Manage Feedback")

    search = st.text_input("Search Feedback")

    c.execute("SELECT * FROM feedback")
    for r in c.fetchall():

        if search.lower() not in r[3].lower():
            continue

        col1, col2, col3, col4 = st.columns([4,1,1,1])

        col1.markdown(
            f"{r[3]} | ⭐ {r[2]} | {status_badge(r[4])}",
            unsafe_allow_html=True
        )

        if col2.button("In Process", key=f"fb1{r[0]}"):
            c.execute(
                "UPDATE feedback SET status='In Process' WHERE id=?",
                (r[0],)
            )
            conn.commit()

        if col3.button("Done", key=f"fb2{r[0]}"):
            c.execute(
                "UPDATE feedback SET status='Done' WHERE id=?",
                (r[0],)
            )
            conn.commit()

        if col4.button("Delete", key=f"fb3{r[0]}"):
            c.execute("DELETE FROM feedback WHERE id=?", (r[0],))
            conn.commit()