import streamlit as st
import qrcode
from db import conn, c
from datetime import datetime
from io import BytesIO

# ===== QR GENERATOR =====
def generate_qr_bytes(data):
    qr = qrcode.make(data)

    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)

    return buffer


# ================= OUTPASS =================
def outpass_ui():
    st.subheader("📤 Outpass")

    name = st.text_input("Name")
    trade = st.text_input("Trade")
    purpose = st.text_input("Purpose")

    date = st.date_input("Date")
    departure = st.time_input("Departure Time")
    entry = st.time_input("Expected Entry Time")

    if st.button("Generate Outpass QR"):

        timestamp = datetime.now()

        data = f"""
OUTPASS
Name: {name}
Trade: {trade}
Purpose: {purpose}
Date: {date}
Departure: {departure}
Entry: {entry}
Generated At: {timestamp}
        """

        qr_bytes = generate_qr_bytes(data)

        # ✅ FIXED
        st.image(qr_bytes)

        # SAVE
        c.execute("""
        INSERT INTO passes(user,type,name,trade,purpose,date,departure_time,entry_time)
        VALUES(?,?,?,?,?,?,?,?)
        """, (
            st.session_state.user,
            "Outpass",
            name,
            trade,
            purpose,
            str(date),
            str(departure),
            str(entry)
        ))

        conn.commit()
        st.success("✅ Outpass Generated")


# ================= ENTRYPASS =================
def entrypass_ui():
    st.subheader("📥 Entry Pass")

    name = st.text_input("Name")
    trade = st.text_input("Trade")
    purpose = st.text_input("Purpose")

    date = st.date_input("Date")
    entry_time = st.time_input("Entry Time")

    if st.button("Generate Entry QR"):

        timestamp = datetime.now()

        data = f"""
ENTRYPASS
Name: {name}
Trade: {trade}
Purpose: {purpose}
Date: {date}
Entry Time: {entry_time}
Generated At: {timestamp}
        """

        qr_bytes = generate_qr_bytes(data)

        # ✅ FIXED
        st.image(qr_bytes)

        # SAVE
        c.execute("""
        INSERT INTO passes(user,type,name,trade,purpose,date,departure_time,entry_time)
        VALUES(?,?,?,?,?,?,?,?)
        """, (
            st.session_state.user,
            "Entrypass",
            name,
            trade,
            purpose,
            str(date),
            str(entry_time),
            None
        ))

        conn.commit()
        st.success("✅ Entry Pass Generated")