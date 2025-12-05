from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate_bmi():
    try:
        weight = float(request.form['weight'])
        height = float(request.form['height']) / 100  # Convert cm to meters
        
        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)
        
        # BMI Categories
        if bmi < 18.5:
            category = "Underweight"
            color = "blue"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
            color = "green"
        elif 25 <= bmi < 30:
            category = "Overweight"
            color = "orange"
        else:
            category = "Obese"
            color = "red"
        
        return jsonify({
            'bmi': bmi,
            'category': category,
            'color': color
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/map')
def show_map():
    return render_template('map.html')

if __name__ == '__main__':
    app.run(debug=True)