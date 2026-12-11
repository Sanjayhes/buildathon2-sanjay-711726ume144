from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if not name or not message:
        return render_template(
            "index.html",
            messages=messages,
            error="Please enter both your name and a message.",
        ), 400

    messages.append({"name": name, "message": message})
    return redirect(url_for("home"))


@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
    
