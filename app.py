"""
Flask Web Application for Healthcare Disease Prediction
This app allows users to input symptoms and get disease predictions
"""

from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
from pathlib import Path
import os

app = Flask(__name__)

# Global variables to store loaded model and data
model = None
label_encoder = None
feature_names = None
disease_mapping = None

def load_model():
    """Load the trained model and related files"""
    global model, label_encoder, feature_names, disease_mapping
    
    model_dir = Path(__file__).resolve().parent / "model"
    
    try:
        # Load the trained model
        with open(model_dir / "model.pkl", 'rb') as f:
            model = pickle.load(f)
        print("✓ Model loaded successfully")
        
        # Load label encoder
        with open(model_dir / "label_encoder.pkl", 'rb') as f:
            label_encoder = pickle.load(f)
        print("✓ Label encoder loaded successfully")
        
        # Load feature names
        with open(model_dir / "feature_names.pkl", 'rb') as f:
            feature_names = pickle.load(f)
        print("✓ Feature names loaded successfully")
        
        # Load disease mapping
        with open(model_dir / "disease_mapping.pkl", 'rb') as f:
            disease_mapping = pickle.load(f)
        print("✓ Disease mapping loaded successfully")
        
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

# Load model when app starts
if not load_model():
    print("Warning: Model files not found. Please train the model first.")

@app.route('/')
def index():
    """Home page with symptom input form"""
    return render_template('index.html', symptoms=feature_names if feature_names else [])

@app.route('/predict', methods=['POST'])
def predict():
    """Predict disease from symptoms"""
    try:
        if model is None or label_encoder is None or feature_names is None:
            return jsonify({
                'error': 'Model not loaded. Please train the model first.'
            }), 500
        
        # Get symptoms from form
        selected_symptoms = request.form.getlist('symptoms')
        
        if not selected_symptoms:
            return jsonify({
                'error': 'Please select at least one symptom.'
            }), 400
        
        # Create feature vector (all zeros initially)
        feature_vector = np.zeros(len(feature_names))
        
        # Set selected symptoms to 1
        for symptom in selected_symptoms:
            if symptom in feature_names:
                index = feature_names.index(symptom)
                feature_vector[index] = 1
        
        # Reshape for prediction (model expects 2D array)
        feature_vector = feature_vector.reshape(1, -1)
        
        # Make prediction using the trained ML model
        print(f"\n{'='*50}")
        print("ML MODEL PREDICTION PROCESS")
        print(f"{'='*50}")
        print(f"Selected symptoms: {selected_symptoms}")
        print(f"Feature vector shape: {feature_vector.shape}")
        print(f"Number of active symptoms: {int(feature_vector.sum())}")
        
        # ACTUAL ML MODEL PREDICTION - This is where the magic happens!
        prediction_encoded = model.predict(feature_vector)[0]
        prediction_proba = model.predict_proba(feature_vector)[0]
        
        print(f"Model prediction (encoded): {prediction_encoded}")
        print(f"Model confidence scores calculated")
        
        # Decode prediction to disease name using label encoder
        predicted_disease = label_encoder.inverse_transform([prediction_encoded])[0]
        
        # Get confidence (probability) from ML model
        confidence = prediction_proba[prediction_encoded] * 100
        
        print(f"Predicted disease: {predicted_disease}")
        print(f"Confidence: {confidence:.2f}%")
        print(f"{'='*50}\n")
        
        # Get top 3 predictions
        top_3_indices = np.argsort(prediction_proba)[-3:][::-1]
        top_3_diseases = []
        for idx in top_3_indices:
            disease_name = label_encoder.inverse_transform([idx])[0]
            prob = prediction_proba[idx] * 100
            top_3_diseases.append({
                'disease': disease_name,
                'probability': round(prob, 2)
            })
        
        return jsonify({
            'success': True,
            'predicted_disease': predicted_disease,
            'confidence': round(confidence, 2),
            'top_3': top_3_diseases,
            'selected_symptoms': selected_symptoms
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Prediction error: {str(e)}'
        }), 500

@app.route('/result')
def result():
    """Result page (redirected from predict)"""
    return render_template('result.html')

if __name__ == '__main__':
    print("\n" + "="*50)
    print("Healthcare Disease Prediction App")
    print("="*50)
    print("Starting Flask server...")
    print("Open your browser and go to: http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)


