import streamlit as st
from db import conn, c

# ===== STUDENT VIEW =====
def notice_ui():
    st.subheader("📢 Notice")

    c.execute("SELECT * FROM notice ORDER BY id DESC")

    data = c.fetchall()

    if data:
        for r in data:
            st.markdown(f"""
            ### {r[1]}
            {r[2]}
            ---
            """)
    else:
        st.info("No notices available")


# ===== ADMIN =====
def admin_notice():
    st.subheader("📢 Manage Notice")

    title = st.text_input("Title")
    message = st.text_area("Message")

    if st.button("Post Notice"):
        if title and message:
            c.execute("INSERT INTO notice(title,message) VALUES(?,?)",
                      (title, message))
            conn.commit()
            st.success("Notice posted")

    st.divider()

    c.execute("SELECT * FROM notice ORDER BY id DESC")

    for r in c.fetchall():
        col1, col2 = st.columns([5,1])

        col1.markdown(f"**{r[1]}**\n\n{r[2]}")

        if col2.button("Delete", key=f"n{r[0]}"):
            c.execute("DELETE FROM notice WHERE id=?", (r[0],))
            conn.commit()
            st.warning("Deleted")