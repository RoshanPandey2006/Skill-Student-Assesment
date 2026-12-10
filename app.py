import streamlit as st
import sqlite3
import re

st.title("SQL Query Security Demonstrator")

conn = sqlite3.connect(":memory:")

conn.execute("CREATE TABLE users (id INT, username TEXT, role TEXT)")

conn.execute("""
INSERT INTO users VALUES
(1, 'admin', 'SuperAdmin'),
(2, 'student', 'User')
""")

conn.commit()

user_input = st.text_input("Enter Username:", "admin_filter_test")

if not re.fullmatch(r"[A-Za-z0-9_]{1,30}", user_input):
    st.error("Invalid username")
else:
    col1, col2 = st.columns(2)

    with col1:
        st.write("### Unsafe Query")
        unsafe_sql = f"SELECT * FROM users WHERE username = '{user_input}'"
        st.code(unsafe_sql, language="sql")

        try:
            result = conn.execute(unsafe_sql).fetchall()
            st.write("Unsafe Results:", result)
        except sqlite3.Error as e:
            st.error(str(e))

    with col2:
        st.write("### Safe Query")
        safe_sql = "SELECT * FROM users WHERE username = ?"
        st.code(safe_sql, language="sql")

        result = conn.execute(safe_sql, (user_input,)).fetchall()
        st.write("Protected Results:", result)

conn.close()