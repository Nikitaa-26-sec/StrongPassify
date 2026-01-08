from flask import Flask, render_template, request
import re
app = Flask(__name__)
def check_strength(password):
    score=0
    if len(password)>=8:
        score=score+1
    if re.search(r"[A-Z]",password):
        score=score+1
    if re.search(r"[a-z]",password):
        score=score+1
    if re.search(r"[0-9]",password):
        score=score+1
    if re.search(r"[!@#$%^&*(),.?\:{}|<>]", password):
        score=score+1
    if score<=2:
        return "Weak!"
    elif score==3 or score==4:
        return "Medium!"
    else:
        return "Strong!"
@app.route("/", methods=["GET", "POST"])
def signup():
    strength = ""

    if request.method == "POST":
        password = request.form["password"]
        strength = check_strength(password)

    return render_template("index.html", strength=strength)


if __name__ == "__main__":
    app.run(debug=True)