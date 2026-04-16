from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

def mock_predict(temp, hum, wind, rain):
    """
    A pure python mock prediction function mimicking a trained model.
    """
    # Simple linear combination logic
    z = (temp - 15) * 0.15 + (90 - hum) * 0.08 + wind * 0.12 - rain * 0.25 - 3.5
    
    # Sigmoid function for probability
    import math
    try:
        probability = 1 / (1 + math.exp(-z))
    except OverflowError:
        probability = 1.0 if z > 0 else 0.0
        
    prediction = 1 if probability > 0.55 else 0
    return prediction, probability

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        # Extract features
        temperature = float(data.get('temperature', 0))
        humidity = float(data.get('humidity', 0))
        wind_speed = float(data.get('wind_speed', 0))
        rainfall = float(data.get('rainfall', 0))
        
        # Predict
        prediction, probability = mock_predict(temperature, humidity, wind_speed, rainfall)
        
        return jsonify({
            'prediction': prediction,
            'probability': round(probability * 100, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
