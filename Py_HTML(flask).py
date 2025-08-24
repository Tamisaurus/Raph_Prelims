from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        # Get input from form
        prelim_exam = float(request.form["prelim_exam"])
        prelim_quiz = float(request.form["prelim_quiz"])
        prelim_req = float(request.form["prelim_req"])
        prelim_rec = float(request.form["prelim_rec"])

        # Example calculation (you can put your full logic here)
        prelim_attendance = 100
        prelim_class_standing = (0.40 * prelim_quiz) + (0.30 * prelim_req) + (0.30 * prelim_rec)
        prelim_grade = (0.60 * prelim_exam) + (0.10 * prelim_attendance) + (0.30 * prelim_class_standing)

        result = f"✨ Your Prelim Grade is {prelim_grade:.2f}"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
