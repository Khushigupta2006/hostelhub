import streamlit as st
from db import conn, c

# ================= STUDENT SIDE =================
def anonymous_ui():
    st.subheader("📨 Send Anonymous Message")

    # Get available admins
    c.execute("SELECT authority_name FROM users WHERE role='admin'")
    admins = [row[0] for row in c.fetchall() if row[0]]

    if not admins:
        st.warning("No authorities available")
        return

    selected_admin = st.selectbox("Select Authority", admins)

    message = st.text_area("Enter your message")

    if st.button("Send Message"):
        if message.strip() == "":
            st.warning("Message cannot be empty")
        else:
            c.execute("""
            INSERT INTO anonymous(message, admin_name, status)
            VALUES(?,?,?)
            """, (message, selected_admin, "Pending"))

            conn.commit()
            st.success("✅ Message sent anonymously")

    # ===== STUDENT VIEW (ONLY THEIR TYPE) =====
    st.divider()
    st.subheader("📬 Responses")

    c.execute("""
    SELECT message, reply, status FROM anonymous
    WHERE admin_name=?
    """, (selected_admin,))

    data = c.fetchall()

    if data:
        for msg, reply, status in data:
            st.markdown(f"📝 {msg}")
            st.markdown(f"📩 Reply: {reply if reply else 'No reply yet'}")
            st.markdown(f"Status: {status}")
            st.divider()
    else:
        st.info("No messages yet")


# ================= ADMIN SIDE =================
def admin_anonymous_ui():
    st.subheader("📥 Anonymous Messages")

    admin_name = st.session_state.get("authority_name")

    if not admin_name:
        st.warning("Admin name not set")
        return

    # Show only messages for this admin
    c.execute("""
    SELECT id, message, reply, status FROM anonymous
    WHERE admin_name=?
    """, (admin_name,))

    data = c.fetchall()

    if data:
        for row in data:
            msg_id, message, reply, status = row

            st.markdown(f"📝 {message}")
            st.markdown(f"Status: {status}")

            # Reply box
            reply_text = st.text_input(
                f"Reply to message {msg_id}",
                value=reply if reply else "",
                key=f"reply_{msg_id}"
            )

            col1, col2 = st.columns(2)

            if col1.button("Send Reply", key=f"send_{msg_id}"):
                c.execute("""
                UPDATE anonymous
                SET reply=?, status='Done'
                WHERE id=?
                """, (reply_text, msg_id))

                conn.commit()
                st.success("Reply sent")

            if col2.button("Delete", key=f"del_{msg_id}"):
                c.execute("DELETE FROM anonymous WHERE id=?", (msg_id,))
                conn.commit()
                st.warning("Deleted")

            st.divider()
    else:
        st.info("No messages for your role")