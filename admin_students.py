import streamlit as st
from db import conn, c

def manage_students():
    st.subheader("👨‍🎓 Registered Students")

    c.execute("SELECT * FROM users WHERE role='student'")
    data = c.fetchall()

    if data:
        for row in data:
            col1, col2 = st.columns([5,1])

            col1.write(f"""
            👤 {row[1]} | 📞 {row[4]} | 🏠 {row[5]} | 🎓 {row[6]}
            """)

            if col2.button("Delete", key=f"del_{row[0]}"):
                c.execute("DELETE FROM users WHERE id=?", (row[0],))
                conn.commit()
                st.warning("User deleted")
    else:
        st.info("No students registered")