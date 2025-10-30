from flask import Flask, request, redirect, render_template_string, session
import os

app = Flask(__name__)
app.secret_key = os.urandom(16)

app.config['SESSION_COOKIE_NAME'] = 'sessid'
app.config['SESSION_COOKIE_HTTPONLY'] = False
app.config['SESSION_COOKIE_SAMESITE'] = None
app.config['SESSION_COOKIE_SECURE'] = False

LOGIN_PAGE = """
<!doctype html>
<title>Login (Demo)</title>
<h2>Login to Demo</h2>
<form method="POST" action="/login">
  <label>Username</label>
  <input name="username" value="admin"/><br><br>
  <label>Password</label>
  <input name="password" type="password" value="test123"/><br><br>
  <button type="submit">Login</button>
</form>
"""

DASHBOARD = """
<!doctype html>
<title>Dashboard</title>
<h2>Welcome, {{user}} ✅</h2>
<p>Your session is active. Open DevTools → Application → Cookies to inspect.</p>
<p><a href="/logout">Logout</a></p>
"""

@app.route("/")
def home():
    return render_template_string(LOGIN_PAGE)

@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("username")
    p = request.form.get("password")
    if u == "admin" and p == "test123":
        session['user'] = u
        return redirect("/dashboard")
    return "Invalid login", 401

@app.route("/dashboard")
def dashboard():
    if 'user' not in session:
        return redirect("/")
    return render_template_string(DASHBOARD, user=session['user'])

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
@app.route("/secure-on")
def secure_on():
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    global USE_CSP
    USE_CSP = True
    return "Security ON ✅ — HttpOnly=True, SameSite=Lax"

@app.route("/secure-off")
def secure_off():
    app.config['SESSION_COOKIE_HTTPONLY'] = False
    app.config['SESSION_COOKIE_SAMESITE'] = None
    global USE_CSP
    USE_CSP = False
    return "Security OFF ⚠️"


if __name__ == "__main__":
    app.run(port=5001, debug=True)
