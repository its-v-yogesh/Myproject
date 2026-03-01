from flask import Flask, render_template, request
import random
from question_bank import question_bank  # Ensure question_bank.py is in same folder

app = Flask(__name__)

# ----------------- Function to save paper to file -----------------
def save_paper_to_file(subject, difficulty, paper, filename="generated_paper.txt"):
    with open(filename, "w") as f:
        f.write(f"Subject: {subject}\n")
        f.write(f"Difficulty: {difficulty}\n\n")

        f.write("===== MCQ =====\n")
        for i, q in enumerate(paper['mcq'], start=1):
            if isinstance(q, tuple):  # MCQ format (question, options, answer)
                f.write(f"Q{i}) {q[0]}\n")
                for idx, option in enumerate(q[1], start=1):
                    f.write(f"   {chr(64+idx)}. {option}\n")
                f.write(f"   Answer: {q[2]}\n\n")
            else:
                f.write(f"Q{i}) {q}\n")

        f.write("===== Short Questions =====\n")
        for i, q in enumerate(paper['short'], start=1):
            f.write(f"Q{i}) {q}\n")
        
        f.write("\n===== Long Questions =====\n")
        for i, q in enumerate(paper['long'], start=1):
            f.write(f"Q{i}) {q}\n")


@app.route("/", methods=["GET", "POST"])
def index():
    subjects = list(question_bank.keys())
    
    if request.method == "POST":
        subject = request.form["subject"]
        difficulty = request.form["difficulty"]
        num_mcq = int(request.form["num_mcq"])
        num_short = int(request.form["num_short"])
        num_long = int(request.form["num_long"])

        paper = {}

        # Generate MCQs
        mcq_list = question_bank[subject]["mcq"][difficulty]
        if num_mcq > len(mcq_list):
            num_mcq = len(mcq_list)
        paper["mcq"] = random.sample(mcq_list, num_mcq)

        # Generate Short Questions
        short_list = question_bank[subject]["short"][difficulty]
        if num_short > len(short_list):
            num_short = len(short_list)
        paper["short"] = random.sample(short_list, num_short)

        # Generate Long Questions
        long_list = question_bank[subject]["long"][difficulty]
        if num_long > len(long_list):
            num_long = len(long_list)
        paper["long"] = random.sample(long_list, num_long)

        # ----------------- Save paper to file -----------------
        save_paper_to_file(subject, difficulty, paper, filename="generated_paper.txt")

        return render_template("paper.html", subject=subject, difficulty=difficulty, paper=paper)

    return render_template("index.html", subjects=subjects)


if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)
print("king")    
