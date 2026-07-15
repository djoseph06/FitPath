from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])

def home():

    result = None

    if request.method == "POST":

        height_cm = float(request.form["height"])

        weight_kg = float(request.form["weight"])

        age = int(request.form["age"])

        sex = request.form["sex"]

        activity = request.form["activity"]

        goal = request.form["goal"]

        height_m = height_cm / 100

        bmi = weight_kg / (height_m ** 2)

        if bmi < 18.5:

            category = "Underweight"

        elif bmi < 25:

            category = "Healthy weight"

        elif bmi < 30:

            category = "Overweight"

        else:

            category = "Obese"

        if sex == "Male":

            bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5

        else:

            bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161

        activity_multipliers = {

            "Sedentary": 1.2,

            "Lightly active": 1.375,

            "Moderately active": 1.55,

            "Very active": 1.725

        }

        maintenance_calories = (

            bmr * activity_multipliers[activity]

        )

        if goal == "Lose weight":

            target_calories = maintenance_calories - 300

        elif goal == "Gain weight":

            target_calories = maintenance_calories + 300

        else:

            target_calories = maintenance_calories

        protein_low = weight_kg * 1.6

        protein_high = weight_kg * 2.0

        result = {

            "bmi": round(bmi, 1),

            "category": category,

            "maintenance": round(maintenance_calories),

            "target": round(target_calories),

            "protein_low": round(protein_low),

            "protein_high": round(protein_high)

        }

    return render_template(

        "index.html",

        result=result

    )

if __name__ == "__main__":

    app.run(debug=True)


    