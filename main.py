from js import document
import re

def account_creation(*args, **kwargs):
    username = document.getElementById("username").value.strip()
    password = document.getElementById("password").value.strip()
    output = document.getElementById("output")
    output.innerHTML = ""
    output.style.color = "red"

    # Username validation
    if len(username) < 7:
        output.innerHTML = "❌ Username must be at least 7 characters!"
        return

    # Password validations
    if len(password) < 10:
        output.innerHTML = "❌ Password must be at least 10 characters!"
        return
    if not re.search(r"[A-Za-z]", password):
        output.innerHTML = "❌ Password must contain at least one letter!"
        return
    if not re.search(r"[0-9]", password):
        output.innerHTML = "❌ Password must contain at least one number!"
        return

    # Success message
    output.style.color = "green"
    output.innerHTML = "✅ Account created successfully! 🎉"