"""
Quick test script to verify the model works correctly
"""

import pickle
import numpy as np
from pathlib import Path

def test_model():
    """Test the trained model with sample symptoms"""
    model_dir = Path(__file__).resolve().parent / "model"
    
    try:
        # Load model and related files
        with open(model_dir / "model.pkl", 'rb') as f:
            model = pickle.load(f)
        
        with open(model_dir / "label_encoder.pkl", 'rb') as f:
            label_encoder = pickle.load(f)
        
        with open(model_dir / "feature_names.pkl", 'rb') as f:
            feature_names = pickle.load(f)
        
        print("✓ All model files loaded successfully")
        print(f"✓ Number of features: {len(feature_names)}")
        print(f"✓ Number of diseases: {len(label_encoder.classes_)}")
        
        # Test with sample symptoms (Fungal infection symptoms)
        print("\n" + "="*50)
        print("Testing with sample symptoms:")
        print("  - itching")
        print("  - skin_rash")
        print("  - nodal_skin_eruptions")
        print("="*50)
        
        # Create feature vector
        feature_vector = np.zeros(len(feature_names))
        
        # Set symptoms
        test_symptoms = ['itching', 'skin_rash', 'nodal_skin_eruptions']
        for symptom in test_symptoms:
            if symptom in feature_names:
                index = feature_names.index(symptom)
                feature_vector[index] = 1
                print(f"✓ Found symptom: {symptom} at index {index}")
            else:
                print(f"✗ Symptom not found: {symptom}")
        
        # Make prediction
        feature_vector = feature_vector.reshape(1, -1)
        prediction_encoded = model.predict(feature_vector)[0]
        prediction_proba = model.predict_proba(feature_vector)[0]
        
        predicted_disease = label_encoder.inverse_transform([prediction_encoded])[0]
        confidence = prediction_proba[prediction_encoded] * 100
        
        print(f"\n✓ Prediction: {predicted_disease}")
        print(f"✓ Confidence: {confidence:.2f}%")
        
        # Show top 3
        top_3_indices = np.argsort(prediction_proba)[-3:][::-1]
        print("\nTop 3 Predictions:")
        for i, idx in enumerate(top_3_indices, 1):
            disease = label_encoder.inverse_transform([idx])[0]
            prob = prediction_proba[idx] * 100
            print(f"  {i}. {disease}: {prob:.2f}%")
        
        print("\n" + "="*50)
        print("✓ Model test successful! Ready for web application.")
        print("="*50)
        
        return True
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_model()


