"""
Model Training Script for Healthcare Disease Prediction
This script:
1. Loads cleaned training and testing datasets
2. Trains a machine learning model to predict diseases from symptoms
3. Evaluates the model performance
4. Saves the trained model and vectorizer for use in the web application
"""

import pandas as pd
import numpy as np
from pathlib import Path
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')


def load_cleaned_data():
    """Load cleaned training and testing datasets"""
    base = Path(__file__).resolve().parent
    data_dir = base / "data" / "kaggledataset.csv"
    
    # Load cleaned datasets
    training_file = data_dir / "Training_cleaned.csv"
    testing_file = data_dir / "Testing_cleaned.csv"
    
    # If cleaned files don't exist, use original files
    if not training_file.exists():
        training_file = data_dir / "Training.csv"
    if not testing_file.exists():
        testing_file = data_dir / "Testing.csv"
    
    print(f"Loading training data from: {training_file}")
    train_df = pd.read_csv(training_file)
    
    print(f"Loading testing data from: {testing_file}")
    test_df = pd.read_csv(testing_file)
    
    return train_df, test_df


def prepare_data(df):
    """Prepare data by separating features (symptoms) and target (disease)"""
    # Identify prognosis column (look for 'prognosis' in column names, or use second-to-last if last is unnamed)
    if 'prognosis' in df.columns.str.lower():
        prognosis_col = [col for col in df.columns if 'prognosis' in col.lower()][0]
    elif df.columns[-1].startswith('Unnamed'):
        # If last column is unnamed, prognosis is likely second-to-last
        prognosis_col = df.columns[-2]
    else:
        prognosis_col = df.columns[-1]
    
    # Remove any unnamed columns
    unnamed_cols = [col for col in df.columns if col.startswith('Unnamed')]
    
    # Features are all columns except prognosis and unnamed columns (symptoms)
    X = df.drop(columns=[prognosis_col] + unnamed_cols)
    
    # Target is the prognosis column (disease)
    y = df[prognosis_col]
    
    # Clean column names if needed (remove spaces)
    X.columns = [col.strip() for col in X.columns]
    
    return X, y, prognosis_col


def train_random_forest(X_train, y_train, X_test, y_test):
    """Train Random Forest Classifier"""
    print("\nTraining Random Forest Classifier...")
    rf_model = RandomForestClassifier(
        n_estimators=100,
        max_depth=20,
        random_state=42,
        n_jobs=-1
    )
    rf_model.fit(X_train, y_train)
    
    # Predictions
    y_pred = rf_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Random Forest Accuracy: {accuracy:.4f}")
    return rf_model, accuracy


def train_naive_bayes(X_train, y_train, X_test, y_test):
    """Train Naive Bayes Classifier"""
    print("\nTraining Naive Bayes Classifier...")
    nb_model = MultinomialNB(alpha=1.0)
    nb_model.fit(X_train, y_train)
    
    # Predictions
    y_pred = nb_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Naive Bayes Accuracy: {accuracy:.4f}")
    return nb_model, accuracy


def train_logistic_regression(X_train, y_train, X_test, y_test):
    """Train Logistic Regression Classifier"""
    print("\nTraining Logistic Regression Classifier...")
    lr_model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        n_jobs=-1
    )
    lr_model.fit(X_train, y_train)
    
    # Predictions
    y_pred = lr_model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Logistic Regression Accuracy: {accuracy:.4f}")
    return lr_model, accuracy


def evaluate_model(model, X_test, y_test, model_name="Model"):
    """Evaluate model and print detailed metrics"""
    y_pred = model.predict(X_test)
    
    print(f"\n{'='*50}")
    print(f"{model_name} Evaluation")
    print(f"{'='*50}")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return y_pred


def save_model(model, label_encoder, model_path, encoder_path):
    """Save the trained model and label encoder"""
    model_dir = Path(__file__).resolve().parent / "model"
    model_dir.mkdir(exist_ok=True)
    
    # Save model
    model_file = model_dir / model_path
    with open(model_file, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to: {model_file}")
    
    # Save label encoder
    encoder_file = model_dir / encoder_path
    with open(encoder_file, 'wb') as f:
        pickle.dump(label_encoder, f)
    print(f"Label encoder saved to: {encoder_file}")


def main():
    """Main training function"""
    print("="*50)
    print("HEALTHCARE DISEASE PREDICTION MODEL TRAINING")
    print("="*50)
    
    # Load data
    train_df, test_df = load_cleaned_data()
    
    print(f"\nTraining dataset shape: {train_df.shape}")
    print(f"Testing dataset shape: {test_df.shape}")
    
    # Prepare training data
    X_train, y_train, prognosis_col = prepare_data(train_df)
    print(f"\nNumber of features (symptoms): {X_train.shape[1]}")
    print(f"Number of training samples: {X_train.shape[0]}")
    print(f"Number of unique diseases: {y_train.nunique()}")
    
    # Prepare testing data
    X_test, y_test, _ = prepare_data(test_df)
    print(f"Number of testing samples: {X_test.shape[0]}")
    
    # Ensure test features match training features
    # Add missing columns to test set with 0 values
    missing_cols = set(X_train.columns) - set(X_test.columns)
    for col in missing_cols:
        X_test[col] = 0
    
    # Remove extra columns from test set
    X_test = X_test[X_train.columns]
    
    # Encode labels
    label_encoder = LabelEncoder()
    y_train_encoded = label_encoder.fit_transform(y_train)
    y_test_encoded = label_encoder.transform(y_test)
    
    print(f"\nLabel encoder created with {len(label_encoder.classes_)} classes")
    
    # Train multiple models and compare
    print("\n" + "="*50)
    print("TRAINING MODELS")
    print("="*50)
    
    models = {}
    accuracies = {}
    
    # Train Random Forest
    rf_model, rf_acc = train_random_forest(X_train, y_train_encoded, X_test, y_test_encoded)
    models['RandomForest'] = rf_model
    accuracies['RandomForest'] = rf_acc
    
    # Train Naive Bayes
    nb_model, nb_acc = train_naive_bayes(X_train, y_train_encoded, X_test, y_test_encoded)
    models['NaiveBayes'] = nb_model
    accuracies['NaiveBayes'] = nb_acc
    
    # Train Logistic Regression
    lr_model, lr_acc = train_logistic_regression(X_train, y_train_encoded, X_test, y_test_encoded)
    models['LogisticRegression'] = lr_model
    accuracies['LogisticRegression'] = lr_acc
    
    # Select best model
    print("\n" + "="*50)
    print("MODEL COMPARISON")
    print("="*50)
    for model_name, acc in accuracies.items():
        print(f"{model_name}: {acc:.4f}")
    
    best_model_name = max(accuracies, key=accuracies.get)
    best_model = models[best_model_name]
    best_accuracy = accuracies[best_model_name]
    
    print(f"\nBest Model: {best_model_name} with accuracy: {best_accuracy:.4f}")
    
    # Evaluate best model in detail
    evaluate_model(best_model, X_test, y_test_encoded, best_model_name)
    
    # Save the best model
    print("\n" + "="*50)
    print("SAVING MODEL")
    print("="*50)
    save_model(best_model, label_encoder, "model.pkl", "label_encoder.pkl")
    
    # Also save feature names for later use
    feature_names = X_train.columns.tolist()
    feature_file = Path(__file__).resolve().parent / "model" / "feature_names.pkl"
    with open(feature_file, 'wb') as f:
        pickle.dump(feature_names, f)
    print(f"Feature names saved to: {feature_file}")
    
    # Save disease names mapping
    disease_mapping = {
        'classes': label_encoder.classes_.tolist(),
        'num_classes': len(label_encoder.classes_)
    }
    mapping_file = Path(__file__).resolve().parent / "model" / "disease_mapping.pkl"
    with open(mapping_file, 'wb') as f:
        pickle.dump(disease_mapping, f)
    print(f"Disease mapping saved to: {mapping_file}")
    
    print("\n" + "="*50)
    print("TRAINING COMPLETE!")
    print("="*50)
    print(f"Best model: {best_model_name}")
    print(f"Accuracy: {best_accuracy:.4f}")
    print(f"Model saved and ready for web application!")


if __name__ == "__main__":
    main()

