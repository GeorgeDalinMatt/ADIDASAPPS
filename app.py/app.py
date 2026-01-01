from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

# Temporary storage (learning purpose)
users = {}
posts = []


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            session["user"] = username
            return redirect("/home")

    return render_template("login.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        users[username] = password
        return redirect("/")

    return render_template("signup.html")


@app.route("/home", methods=["GET", "POST"])
def home():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        text = request.form["post"]
        posts.append({
            "user": session["user"],
            "text": text
        })

    return render_template(
        "home.html",
        user=session["user"],
        posts=posts
    )


@app.route("/profile")
def profile():
    if "user" not in session:
        return redirect("/")

    return render_template(
        "profile.html",
        user=session["user"],
        posts=posts
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
