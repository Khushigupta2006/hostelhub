import streamlit as st
from db import conn, c

def student_complaint():
    st.subheader("🛠 Raise Complaint")
    cat = st.selectbox("Category", ["Electrical","Plumbing","Other"])
    txt = st.text_area("Complaint")

    if st.button("Submit"):
        c.execute("INSERT INTO complaints VALUES(NULL,?,?,?,?)",
                  (st.session_state.user, cat, txt, "Pending"))
        conn.commit()

    st.subheader("📋 My Complaints")
    c.execute("SELECT * FROM complaints WHERE user=?", (st.session_state.user,))
    for r in c.fetchall():
        st.write(r)

def admin_complaint():
    st.subheader("🛠 Manage Complaints")
    c.execute("SELECT * FROM complaints")
    for r in c.fetchall():
        col1,col2,col3 = st.columns([4,1,1])
        col1.write(r)

        if col2.button("In Process", key=f"c1{r[0]}"):
            c.execute("UPDATE complaints SET status='In Process' WHERE id=?", (r[0],))
            conn.commit()

        if col3.button("Done", key=f"c2{r[0]}"):
            c.execute("UPDATE complaints SET status='Done' WHERE id=?", (r[0],))
            conn.commit()