from flask import Flask, request

app = Flask(__name__)


def grade(score):
    if score >= 85:
        return "Excellent"
    if score >= 75:
        return "Very Good"
    if score >= 65:
        return "Good"
    if score >= 50:
        return "Pass"
    return "Fail"


@app.route("/")
def home():
    score = request.args.get("score", type=float)
    result = ""
    if score is not None:
        if 0 <= score <= 100:
            result = f"<h2>Your grade: {grade(score)}</h2>"
        else:
            result = "<h2>Enter a number from 0 to 100</h2>"
    return f"""
    <h1>Grade Calculator</h1>
    <form>
      <input name="score" type="number" min="0" max="100" step="any" required>
      <button>Calculate</button>
    </form>
    {result}
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
