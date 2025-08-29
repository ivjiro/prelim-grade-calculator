#PRELIM EXAMINATION
#FUNDAMENTALS OF PROGRAMMING
#PRELIM GRADE CALCULATOR
#BY: SOFHIA NICOLE I. ARDIENTE BSCS-DS



from flask import Flask, render_template_string, request #USING FLASK TO CREATE A WEB APPLICATION

app = Flask(__name__)

html_template = """ 
<!DOCTYPE html>
<html>
<head>
    <title>Prelim Grade Calculator</title>
    <style>
        body {
            font-family: Arial, sans-serif; 
            margin: 0;
            padding: 20px;
        }
        img {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            object-fit: cover;
            z-index: -1;
            opacity: 75%;
        }
        header{
            background-color: rgb(45, 36, 207);
            color: white;
            padding: 10px;
            margin-bottom: 20px;
        }
        h1 {
            text-align: center;
        }
        .box {
            background-color: #2f4eb4;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
            max-width: 500px;
            margin: 20px auto;
        }
        .input {
            max-width: 400px;
            margin: 0 auto;
            padding: 20px;
            background-color: #fff;
            border-radius: 50px;
            box-shadow: 10px rgba(0, 0, 0, 0.1);
        }
        input[type="text"] {
            width: calc(100% - 22px);
            padding: 10px;
            margin-bottom: 10px;
            border: 1px solid #ccc;
            border-radius: 3px;
        }
        button {
            width: 100%;
            padding: 10px;
            background-color: #333;
            color: white;
            border: none;
            border-radius: 3px;
            cursor: pointer;
        }
        button:hover {
            background-color: #218838;
        }
        .results {
            max-width: 500px;
            margin: 20px auto;
            padding: 20px;
            background-color: #f9f9f9;
            border-radius: 5px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        }
    </style>
    
</head>
<body>
    <header>
    <h1>Prelim Grade Calculator</h1>
    </header>
    <img src="static/2.jpg" >
    <div class="box">
    <div class="input>">
    <form method="POST">
        <input type="text" name="Prelim attendance" placeholder="Absences" required>
        <input type="text" name="Prelim exam" placeholder="Exam Score" required>
        <input type="text" name="prelim quiz" placeholder="Quiz Score" required>
        <input type="text" name="prelim requirements" placeholder="Requirements Score" required>
        <input type="text" name="prelim recitation" placeholder="Recitation Score" required>
        <button type="submit">Check</button>
    </form>
    </div>
    </div>
    <div class="results">
    {% if error %}
        <h2 style="color:red;">{{ error }}</h2>
    {% elif result %}
        <h2>Result: Your prelim grade is {{ prelim_grade }}.</h2>
        <h2>To pass the course, you need at least {{ required_midterm }} for midterm and {{ required_finals }} for finals.</h2>
        <h2>To be on the Dean's List, you need at least {{ dean_list_grade_midterm }} for midterm and at least {{ dean_list_grade_finals }} for finals.</h2>
    {% endif %}
    </div>
</body>
</html> 
"""

#THE HTML TEMPLATE ABOVE IS USED TO CREATE THE WEB PAGE LAYOUT, WHERE USERS CAN INPUT THE SCORES AND VIEW THE RESULTS.

@app.route("/", methods=["GET", "POST"])
def calculate_grade():
    result = None
    error = None
    prelim_grade = None
    required_midterm = None
    required_finals = None
    dean_list_grade_midterm = None
    dean_list_grade_finals = None

    if request.method == "POST":
        try:
            prelim_attendance = float(request.form.get("Prelim attendance"))
            if prelim_attendance > 4:
                raise ValueError("Absences cannot be more than 4. You have failed the course.")
            prelim_exam = float(request.form.get("Prelim exam"))
            prelim_quiz = float(request.form.get("prelim quiz"))
            prelim_requirements = float(request.form.get("prelim requirements"))
            prelim_recitation = float(request.form.get("prelim recitation"))

            if not (0 <= prelim_attendance <= 100) or not (0 <= prelim_exam <= 100) or not (0 <= prelim_quiz <= 100) or not (0 <= prelim_requirements <= 100) or not (0 <= prelim_recitation <= 100):
                raise ValueError("Scores must be between 0 and 100.")
            #THIS IS TO CHECK IF THE NUMBERS ARE BETWEEN 0-100

            attendance = 100
            attendance_result = attendance - (10 * prelim_attendance)
            #STARTING POINT IS 100, THEN DEDUCT 10 POINTS FOR EACH ABSENCE

            class_standing = (prelim_quiz * 0.4) + (prelim_requirements * 0.3) + (prelim_recitation * 0.3)
            prelim_grade = (prelim_exam * 0.6) + (attendance_result * 0.1) + (class_standing * 0.3)
            #FORMULA TO CALCULATE PRELIM GRADE

            required_passing = 75
            prelim_overall = prelim_grade * 0.2
            dean_list = 90
            midterm = 30
            finals = 50
            #CONSTANT VALUES USED IN CALCULATIONS

            required_midterm = round((required_passing - prelim_overall) / midterm, 2)
            required_finals = round((required_passing - prelim_overall) / finals, 2)
            dean_list_grade_midterm = round((dean_list - prelim_overall) / midterm, 2)
            dean_list_grade_finals = round((dean_list - prelim_overall) / finals, 2)
            
            #FORMULA TO CALCULATE THE REQUIRED SCORES FOR MIDTERM, FINALS, AND DEAN'S LIST

            result = True 
        except ValueError as e:
            error = f"Invalid input: {e}"
            #CATCHES AND DISPLAYS ERROR MESSAGES FOR INVALID INPUTS

    return render_template_string(
        html_template,
        result=result,
        error=error,
        prelim_grade=prelim_grade,
        required_midterm=required_midterm,
        required_finals=required_finals,
        dean_list_grade_midterm=dean_list_grade_midterm,
        dean_list_grade_finals=dean_list_grade_finals        
    )

if __name__ == "__main__":
    app.run(debug=True)