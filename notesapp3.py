import streamlit as st
import sqlite3

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("team.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS team(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    available INTEGER
)
""")

conn.commit()

# ---------------- DEFAULT USERS ---------------- #

users = [
    "Spandhana 🚀",
    "Rahul ⚡",
    "Sneha 🌸",
    "Arjun 🔥",
    "Kiran 💻"
]

cursor.execute("SELECT COUNT(*) FROM team")
count = cursor.fetchone()[0]

if count == 0:

    for user in users:

        cursor.execute(
            "INSERT INTO team(name, available) VALUES(?, ?)",
            (user, 0)
        )

    conn.commit()

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Team Availability Tracker",
    page_icon="🟢",
    layout="centered"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#141e30,#243b55);
}

.title{
    text-align:center;
    font-size:50px;
    font-weight:bold;
    color:white;
    margin-bottom:30px;
    text-shadow:0px 0px 15px cyan;
}

.card{
    background: rgba(255,255,255,0.08);
    padding:20px;
    border-radius:20px;
    margin-top:20px;
    backdrop-filter: blur(10px);
    box-shadow:0px 0px 20px rgba(0,255,255,0.2);
}

.name{
    color:white;
    font-size:26px;
    font-weight:bold;
}

.status-online{
    color:#00ff99;
    font-size:18px;
    margin-top:10px;
}

.status-offline{
    color:#ff4b4b;
    font-size:18px;
    margin-top:10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.markdown(
    '<div class="title">🟢 TEAM AVAILABILITY TRACKER 🟢</div>',
    unsafe_allow_html=True
)

# ---------------- FETCH USERS ---------------- #

cursor.execute("SELECT * FROM team")
rows = cursor.fetchall()

# ---------------- DISPLAY USERS ---------------- #

for row in rows:

    user_id = row[0]
    name = row[1]
    available = row[2]

    st.markdown(f"""
    <div class="card">
        <div class="name">{name}</div>
        <div class="{ 'status-online' if available else 'status-offline' }">
            { '✅ Available' if available else '❌ Not Available' }
        </div>
    </div>
    """, unsafe_allow_html=True)

    toggle = st.toggle(
        f"Change availability for {name}",
        value=bool(available),
        key=user_id
    )

    # UPDATE DATABASE
    if toggle != bool(available):

        cursor.execute(
            "UPDATE team SET available=? WHERE id=?",
            (1 if toggle else 0, user_id)
        )

        conn.commit()

        st.rerun()