# Healthcare Disease Prediction Web Application

A machine learning-based web application that predicts diseases from symptoms and provides food recommendations.

## Project Overview

This project consists of:
1. **Disease Prediction**: Predicts diseases based on symptoms using machine learning
2. **Food Recommendations**: Provides dietary recommendations based on predicted disease
3. **Web Interface**: User-friendly frontend and backend for interaction

## Project Structure

```
healthcareweb/
├── data/
│   └── kaggledataset.csv/
│       ├── Training.csv          # Original training dataset
│       ├── Testing.csv           # Original testing dataset
│       ├── Training_cleaned.csv  # Cleaned training dataset (generated)
│       └── Testing_cleaned.csv   # Cleaned testing dataset (generated)
├── model/
│   ├── model.pkl                 # Trained model (generated)
│   ├── label_encoder.pkl         # Label encoder (generated)
│   ├── feature_names.pkl         # Feature names (generated)
│   └── disease_mapping.pkl       # Disease mapping (generated)
├── static/
│   ├── style.css                 # CSS styles
│   └── script.js                 # JavaScript
├── templates/
│   ├── index.html                # Main page
│   └── result.html               # Results page
├── check_dataset.py              # Check dataset information
├── clean_dataset.py              # Clean the dataset
├── train_model.py                # Train the ML model
├── run_pipeline.py                # Run complete pipeline
├── app.py                        # Flask web application
├── diseaseguidelines.py          # Disease guidelines and food recommendations
└── requirements.txt              # Python dependencies
```

## Step-by-Step Process

### Step 1: Check Your Dataset

First, verify that your dataset is loaded correctly:

```bash
python check_dataset.py
```

This will display:
- Dataset shape (rows × columns)
- Number of unique diseases
- Top diseases in the dataset
- Missing values check
- Data preview

### Step 2: Clean the Dataset

Clean the dataset to fix:
- Column names (remove spaces, special characters)
- Missing values
- Duplicate rows
- Invalid data

```bash
python clean_dataset.py
```

This will:
- Clean both Training.csv and Testing.csv
- Save cleaned versions as `Training_cleaned.csv` and `Testing_cleaned.csv`
- Display cleaning statistics

### Step 3: Train the Model

Train machine learning models to predict diseases:

```bash
python train_model.py
```

This will:
- Load cleaned datasets
- Train multiple models (Random Forest, Naive Bayes, Logistic Regression)
- Compare model performance
- Select the best model
- Save the trained model and related files to the `model/` directory

**Output files:**
- `model/model.pkl` - Trained model
- `model/label_encoder.pkl` - Label encoder for disease names
- `model/feature_names.pkl` - List of symptom feature names
- `model/disease_mapping.pkl` - Disease class mapping

### Step 4: Run Complete Pipeline (Optional)

Run all steps in sequence:

```bash
python run_pipeline.py
```

This automatically runs:
1. Data cleaning
2. Model training

## Installation

1. **Install Python dependencies:**

```bash
pip install -r requirements.txt
```

Required packages:
- flask
- pandas
- numpy
- scikit-learn

## Usage

### For Development/Testing

1. **Check dataset:**
   ```bash
   python check_dataset.py
   ```

2. **Clean dataset:**
   ```bash
   python clean_dataset.py
   ```

3. **Train model:**
   ```bash
   python train_model.py
   ```

### For Web Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   Navigate to `http://localhost:5000`

## Dataset Format

The dataset should have:
- **Features (Columns 1 to N-1)**: Binary values (0 or 1) representing symptoms
  - 0 = Symptom not present
  - 1 = Symptom present
- **Target (Last Column)**: Disease name (prognosis)

Example:
```
itching,skin_rash,fever,headache,...,prognosis
1,0,1,0,...,Fungal infection
0,1,1,1,...,Allergy
```

## Model Information

The training script tests three algorithms:
1. **Random Forest**: Ensemble method, usually best for this type of data
2. **Naive Bayes**: Probabilistic classifier, fast and efficient
3. **Logistic Regression**: Linear classifier, interpretable

The best performing model is automatically selected and saved.

## Next Steps

After training the model:

1. **Build Food Recommendations System:**
   - Create a mapping of diseases to recommended foods
   - Add this to `diseaseguidelines.py`

2. **Enhance Web Application:**
   - Update `app.py` to use the trained model
   - Add food recommendation logic
   - Improve UI/UX in templates

3. **Add Features:**
   - User authentication
   - Disease history tracking
   - More detailed recommendations
   - Integration with medical APIs

## Troubleshooting

### Dataset not found
- Ensure CSV files are in `data/kaggledataset.csv/` directory
- Check file names: `Training.csv` and `Testing.csv`

### Model training errors
- Make sure cleaned datasets exist
- Check that all required columns are present
- Verify data types are correct

### Import errors
- Install all requirements: `pip install -r requirements.txt`
- Check Python version (3.7+ recommended)

## Notes

- The model accuracy depends on dataset quality
- More training data generally improves predictions
- Feature engineering can improve model performance
- Regular retraining with new data is recommended

## License

This project is for educational purposes.

