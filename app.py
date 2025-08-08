from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load your ML model
model = joblib.load('manual_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/Manual_aqi.html')
def manual():
    return render_template('Manual_aqi.html')

@app.route('/Automated_aqi.html')
def automated():
    return render_template('Automated_aqi.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        # Match the exact order from your training data: pm2_5, pm10, co, no2, o3, so2
        features = [
            float(data['PM2.5']),  # pm2_5
            float(data['PM10']),   # pm10
            float(data['CO']),     # co
            float(data['NO2']),    # no2
            float(data['O3']),     # o3
            float(data['SO2'])     # so2
        ]
        features = np.array([features])
        
        # Debug: Print input features
        print(f"Input features (pm2_5, pm10, co, no2, o3, so2): {features}")
        
        prediction = model.predict(features)[0]
        
        # Debug: Print prediction
        print(f"Prediction: {prediction}")
        
        return jsonify({'prediction': float(prediction)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
