import re
import hashlib
import requests
import streamlit as st

# Function to check password strength
def check_strength(password):
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("🔑 Make the password longer (at least 8 characters).")

    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        score += 1
    else:
        tips.append("🔠 Add both uppercase and lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        tips.append("🔢 Add numbers.")

    if re.search(r"[@$!%*?&]", password):
        score += 1
    else:
        tips.append("✨ Add special characters like @ or !.")

    if score <= 2:
        strength = "Weak ❌"
    elif score == 3:
        strength = "Medium ⚠"
    else:
        strength = "Strong ✅"

    return strength, tips


# Function to check if password is leaked in data breaches
def check_pwned(password):
    sha1_pass = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    first5, tail = sha1_pass[:5], sha1_pass[5:]
    url = f"https://api.pwnedpasswords.com/range/{first5}"
    res = requests.get(url).text

    for line in res.splitlines():
        h, count = line.split(":")
        if h == tail:
            return True, count
    return False, 0


# Streamlit UI
st.title("🔐 Password Strength Checker")
st.write("Check your password strength and see if it has been leaked online.")

password = st.text_input("Enter your password:", type="password")

if st.button("Check"):
    if password:
        strength, tips = check_strength(password)
        st.subheader(f"Result: {strength}")

        if tips:
            st.write("💡 Tips to improve your password:")
            for t in tips:
                st.write("- ", t)

        pwned, count = check_pwned(password)
        if pwned:
            st.error(f"⚠ This password has been leaked {count} times! Change it immediately.")
        else:
            st.success("✅ This password was not found in known breaches.")
    else:
        st.warning("⚠ Please enter a password first.")