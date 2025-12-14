"""
Dataset Checking Script
This script checks and displays information about the loaded dataset
"""

from pathlib import Path
import pandas as pd


def check_dataset(dataset_file):
    """Check and display dataset information"""
    try:
        df = pd.read_csv(dataset_file)
    except Exception as exc:
        print(f"Failed to read '{dataset_file}': {exc}")
        return None
    
    print(f"\n{'='*60}")
    print(f"Dataset: {dataset_file.name}")
    print(f"{'='*60}")
    print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    # Identify prognosis column (last column)
    prognosis_col = df.columns[-1]
    print(f"\nPrognosis column: {prognosis_col}")
    
    # Count unique diseases
    if prognosis_col in df.columns:
        unique_diseases = df[prognosis_col].nunique()
        print(f"Number of unique diseases: {unique_diseases}")
        print(f"\nTop 10 diseases:")
        print(df[prognosis_col].value_counts().head(10))
    
    # Check for missing values
    print(f"\nMissing values:")
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("No missing values found!")
    
    # Check data types
    print(f"\nData types:")
    print(df.dtypes.value_counts())
    
    # Display first few rows
    print(f"\nFirst 5 rows:")
    print(df.head())
    
    return df


def main():
    """Main function to check all datasets"""
    base = Path(__file__).resolve().parent
    data_dir = base / "data" / "kaggledataset.csv"
    
    # Check training dataset
    training_file = data_dir / "Training.csv"
    if training_file.exists():
        print("\n" + "="*60)
        print("CHECKING TRAINING DATASET")
        print("="*60)
        check_dataset(training_file)
    else:
        print(f"Training file not found: {training_file}")
    
    # Check testing dataset
    testing_file = data_dir / "Testing.csv"
    if testing_file.exists():
        print("\n" + "="*60)
        print("CHECKING TESTING DATASET")
        print("="*60)
        check_dataset(testing_file)
    else:
        print(f"Testing file not found: {testing_file}")
    
    # Check cleaned datasets if they exist
    training_cleaned = data_dir / "Training_cleaned.csv"
    if training_cleaned.exists():
        print("\n" + "="*60)
        print("CHECKING CLEANED TRAINING DATASET")
        print("="*60)
        check_dataset(training_cleaned)
    
    testing_cleaned = data_dir / "Testing_cleaned.csv"
    if testing_cleaned.exists():
        print("\n" + "="*60)
        print("CHECKING CLEANED TESTING DATASET")
        print("="*60)
        check_dataset(testing_cleaned)


if __name__ == "__main__":
    main()
