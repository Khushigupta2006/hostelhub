import streamlit as st
from db import conn, c

def leave_ui():
    st.subheader("📝 Apply Leave")

    f = st.date_input("From")
    t = st.date_input("To")
    reason = st.text_area("Reason")

    if st.button("Apply Leave"):
        try:
            c.execute("""
                INSERT INTO leave_requests (user, from_date, to_date, reason, status)
                VALUES (?, ?, ?, ?, ?)
            """, (st.session_state.user, str(f), str(t), reason, "Pending"))
            
            conn.commit()
            st.success("✅ Leave applied successfully")

        except Exception as e:
            st.error(f"❌ Error: {e}")

    # SHOW USER LEAVES
    st.subheader("📋 My Leave Requests")
    c.execute("SELECT * FROM leave_requests WHERE user=?", (st.session_state.user,))
    data = c.fetchall()

    if data:
        for row in data:
            st.write(f"{row[2]} → {row[3]} | Reason: {row[4]} | Status: {row[5]}")
    else:
        st.info("No leave records found")


def admin_leave():
    st.subheader("📝 Manage Leave Requests")

    c.execute("SELECT * FROM leave_requests")
    data = c.fetchall()

    if data:
        for row in data:
            col1, col2, col3 = st.columns([4,1,1])

            col1.write(f"{row[1]} | {row[2]} → {row[3]} | {row[4]} | {row[5]}")

            if col2.button("In Process", key=f"in_{row[0]}"):
                c.execute("UPDATE leave_requests SET status='In Process' WHERE id=?", (row[0],))
                conn.commit()

            if col3.button("Done", key=f"done_{row[0]}"):
                c.execute("UPDATE leave_requests SET status='Done' WHERE id=?", (row[0],))
                conn.commit()
    else:
        st.info("No leave requests found")