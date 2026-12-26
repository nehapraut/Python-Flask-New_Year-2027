
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Happy New Year 2027</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
            font-family: Arial, sans-serif;
            color: white;
            background: linear-gradient(
                135deg, #090979, #6a0572, #ff512f
            );
        }
        .container {
            padding: 45px 25px;
            max-width: 750px;
        }
        h1 {
            font-size: clamp(35px, 8vw, 75px);
            color: #ffd700;
            text-shadow: 0 0 20px gold;
        }
        h2 { font-size: 28px; }
        p { font-size: 19px; line-height: 1.7; }
        .year {
            font-size: clamp(65px, 15vw, 130px);
            font-weight: bold;
            color: #fff;
            text-shadow: 0 0 25px #ffd700;
        }
        .celebrate {
            font-size: 35px;
            margin: 20px;
        }
        footer {
            margin-top: 35px;
            color: #ffe8a3;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="celebrate">🎉 🎆 🥳 🎇 🎉</div>
        <h1>Happy New Year!</h1>
        <div class="year">2027</div>
        <h2>Welcome to a Brand New Beginning!</h2>
        <p>
            May this New Year bring happiness, success,
            good health and endless opportunities.
        </p>
        <h2>✨ Let's Celebrate Together! ✨</h2>
        <div class="celebrate">🎊 🥂 🎈 🎁 🎊</div>
        <footer>Wishing Everyone a Wonderful Year 2027 ❤️</footer>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return {"status": "running", "application": "New Year 2027"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
