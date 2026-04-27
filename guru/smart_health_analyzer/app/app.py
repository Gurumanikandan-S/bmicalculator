from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/result', methods=['POST'])
def result():
    try:
        weight = float(request.form.get('weight'))
        height_cm = float(request.form.get('height'))
        height_m = height_cm / 100
        
        bmi = weight / (height_m * height_m)
        bmi = round(bmi, 2)
        
        category = ""
        color_class = ""
        message = ""
        
        if bmi < 18.5:
            category = "Underweight"
            color_class = "yellow-text"
            message = "You are underweight. Consider consulting a nutritionist to help gain weight healthily."
        elif 18.5 <= bmi <= 24.9:
            category = "Normal"
            color_class = "green-text"
            message = "Great job! You have a healthy body weight. Maintain your balanced diet and regular exercise."
        elif 25 <= bmi <= 29.9:
            category = "Overweight"
            color_class = "yellow-text"
            message = "You are slightly overweight. Regular exercise and a controlled diet could help you reach a normal weight."
        else:
            category = "Obese"
            color_class = "red-text"
            message = "You are in the obese category. It is highly recommended to consult a doctor for advice on weight loss."
            
        return render_template('calculator.html', bmi=bmi, category=category, color_class=color_class, message=message, show_result=True)
        
    except (ValueError, TypeError, ZeroDivisionError):
        return render_template('calculator.html', error="Please enter valid numbers for weight and height.", show_result=False)

if __name__ == '__main__':
    app.run(debug=True)