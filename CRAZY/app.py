from flask import Flask, render_template, request

app = Flask(__name__)

messages = {
    "114": "I love you, Amma ❤️",
    "111": """You're my best friend ily sooo much 
    and i always will u will always be the
      best memory for me and ill never forget u  😊""",
    "112": """manyaaa ily i am soo glad ur my frnd and
      i know ull be tht one friend who will stick
        around with me even when we are aunties and
          grandmass ilyy""",
    "113":"""harshiii ur annoying but 
    still cute ily and be grateful u
      have a best sis like me hehe joking ily soo much"""
}

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        code = request.form["code"].upper()

        if code in messages:
            return messages[code]
        else:
            return "❌ Invalid code!"

    return render_template("home.html")


if __name__ == "__main__":
    app.run(debug=True)