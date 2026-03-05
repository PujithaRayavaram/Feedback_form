from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)

# Excel file to store feedback
FEEDBACK_FILE = "feedback.xlsx"

# Create Excel file if it doesn't exist
def init_feedback_excel():
    if not os.path.exists(FEEDBACK_FILE):
        df = pd.DataFrame(columns=[
            "username", "gender", "email", "password",
            "branch", "year", "semester",
            "subject1", "rating1",
            "subject2", "rating2",
            "subject3", "rating3",
            "subject4", "rating4",
            "subject5", "rating5",
            "suggestion"
        ])
        df.to_excel(FEEDBACK_FILE, index=False)

# Show the form
@app.route("/")
def show_form():
    return render_template("feedback.html")

# Handle form submission
@app.route("/submit_feedback", methods=["POST"])
def submit_feedback():
    init_feedback_excel()

    data = {
        "username": request.form.get("username"),
        "gender": request.form.get("gender"),
        "email": request.form.get("email"),
        "password": request.form.get("password"),
        "branch": request.form.get("branch"),
        "year": request.form.get("year"),
        "semester": request.form.get("semester"),
        "subject1": request.form.get("subject1"),
        "rating1": request.form.get("rating1"),
        "subject2": request.form.get("subject2"),
        "rating2": request.form.get("rating2"),
        "subject3": request.form.get("subject3"),
        "rating3": request.form.get("rating3"),
        "subject4": request.form.get("subject4"),
        "rating4": request.form.get("rating4"),
        "subject5": request.form.get("subject5"),
        "rating5": request.form.get("rating5"),
        "suggestion": request.form.get("suggestion")
    }

    # Read existing file
    df = pd.read_excel(FEEDBACK_FILE)

    # Append new data using pandas.concat
    new_row = pd.DataFrame([data])
    df = pd.concat([df, new_row], ignore_index=True)

    # Save back to Excel
    df.to_excel(FEEDBACK_FILE, index=False)

    return """
    <h2>Feedback submitted successfully!</h2>
    <a href="/view_feedback">Click here to see the students list</a>
"""

# View all feedback records
@app.route("/view_feedback")
def view_feedback():
    # If file doesn’t exist, show message
    if not os.path.exists(FEEDBACK_FILE):
        return "<h2>No feedback has been submitted yet!</h2>"

    # Read Excel data
    df = pd.read_excel(FEEDBACK_FILE)

    # Convert to HTML table
    table_html = df.to_html(classes="table table-bordered", index=False)

    return f"""
    <html>
        <head>
            <title>All Feedback Records</title>
            <style>
                .table {{
                    border-collapse: collapse;
                    width: 100%;
                }}
                .table th, .table td {{
                    border: 1px solid #000;
                    padding: 8px;
                }}
                .table th {{
                    background-color: #0055a5;
                    color: white;
                }}
            </style>
        </head>
        <body>
            <h2>All Submitted Feedback</h2>
            {table_html}
            <br><br>
            <a href="/">Back to Form</a>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
