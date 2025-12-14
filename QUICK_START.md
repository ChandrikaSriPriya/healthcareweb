# Quick Start Guide

## 🚀 Quick Steps to Get Started

### 1. Check Your Dataset (Already Done ✓)
You've already loaded the dataset. Verify it:
```bash
python check_dataset.py
```

### 2. Clean the Dataset
```bash
python clean_dataset.py
```
**What it does:**
- Fixes column names (removes spaces, special characters)
- Removes duplicates
- Handles missing values
- Standardizes data format
- Creates cleaned CSV files

### 3. Train the Model
```bash
python train_model.py
```
**What it does:**
- Loads cleaned data
- Trains 3 different ML models
- Compares their performance
- Saves the best model
- Creates all necessary files for web app

### 4. Run Everything at Once (Alternative)
```bash
python run_pipeline.py
```
This runs steps 2 and 3 automatically.

## 📁 What Gets Created

After running the scripts, you'll have:

**Cleaned Data:**
- `data/kaggledataset.csv/Training_cleaned.csv`
- `data/kaggledataset.csv/Testing_cleaned.csv`

**Trained Model:**
- `model/model.pkl` - The trained model
- `model/label_encoder.pkl` - Converts disease names to numbers
- `model/feature_names.pkl` - List of all symptoms
- `model/disease_mapping.pkl` - Disease information

## ✅ Expected Output

### After Cleaning:
```
Cleaning Complete!
Final dataset shape: (4922, 133)
Number of unique diseases: 41
```

### After Training:
```
Best Model: RandomForest with accuracy: 0.95XX
Model saved and ready for web application!
```

## 🎯 Next Steps After Training

1. **Update `app.py`** to load and use the trained model
2. **Create food recommendations** in `diseaseguidelines.py`
3. **Test the web application** by running `python app.py`

## ⚠️ Common Issues

**Issue:** "File not found"
- **Solution:** Make sure CSV files are in `data/kaggledataset.csv/` folder

**Issue:** "Module not found"
- **Solution:** Run `pip install -r requirements.txt`

**Issue:** Low accuracy
- **Solution:** Check dataset quality, ensure proper cleaning

## 💡 Tips

- Always check dataset first with `check_dataset.py`
- Review cleaning results before training
- Model training may take a few minutes
- Best model is automatically selected and saved

