"""
Data Cleaning Script for Healthcare Disease Prediction Dataset
This script cleans the dataset by:
1. Fixing column names (removing spaces, special characters)
2. Handling missing values
3. Removing duplicates
4. Standardizing the prognosis column
5. Ensuring proper data types
"""

import pandas as pd
import numpy as np
from pathlib import Path


def clean_column_names(df):
    """Clean column names by removing trailing spaces and fixing special characters"""
    # Get column names
    cols = df.columns.tolist()
    
    # Clean each column name
    cleaned_cols = []
    for col in cols:
        # Remove trailing spaces
        col = col.strip()
        # Replace multiple spaces with single underscore
        col = '_'.join(col.split())
        # Remove special characters except underscore
        col = ''.join(c if c.isalnum() or c == '_' else '_' for c in col)
        # Remove multiple consecutive underscores
        while '__' in col:
            col = col.replace('__', '_')
        # Remove leading/trailing underscores
        col = col.strip('_')
        cleaned_cols.append(col)
    
    # Rename columns
    df.columns = cleaned_cols
    return df


def clean_prognosis_column(df, prognosis_col='prognosis'):
    """Clean the prognosis (disease) column"""
    if prognosis_col in df.columns:
        # Remove trailing spaces and convert to string
        df[prognosis_col] = df[prognosis_col].astype(str).str.strip()
        # Replace empty strings with NaN
        df[prognosis_col] = df[prognosis_col].replace('', np.nan)
        # Capitalize first letter of each word
        df[prognosis_col] = df[prognosis_col].str.title()
    return df


def clean_symptom_columns(df, prognosis_col='prognosis'):
    """Clean symptom columns - ensure they are binary (0 or 1)"""
    symptom_cols = [col for col in df.columns if col != prognosis_col]
    
    for col in symptom_cols:
        # Convert to numeric, coercing errors to NaN
        df[col] = pd.to_numeric(df[col], errors='coerce')
        # Fill NaN with 0 (no symptom)
        df[col] = df[col].fillna(0)
        # Ensure binary values (0 or 1)
        df[col] = df[col].astype(int)
        df[col] = df[col].clip(lower=0, upper=1)
    
    return df


def remove_duplicates(df):
    """Remove duplicate rows"""
    initial_rows = len(df)
    df = df.drop_duplicates()
    removed = initial_rows - len(df)
    if removed > 0:
        print(f"Removed {removed} duplicate rows")
    return df


def remove_invalid_rows(df, prognosis_col='prognosis'):
    """Remove rows with missing prognosis or all symptoms are 0"""
    initial_rows = len(df)
    
    # Remove rows with missing prognosis
    df = df.dropna(subset=[prognosis_col])
    
    # Remove rows where all symptoms are 0
    symptom_cols = [col for col in df.columns if col != prognosis_col]
    symptom_sum = df[symptom_cols].sum(axis=1)
    df = df[symptom_sum > 0]
    
    removed = initial_rows - len(df)
    if removed > 0:
        print(f"Removed {removed} invalid rows")
    
    return df


def clean_dataset(input_file, output_file=None):
    """
    Main function to clean the dataset
    
    Args:
        input_file: Path to input CSV file
        output_file: Path to save cleaned CSV file (optional)
    
    Returns:
        Cleaned DataFrame
    """
    print(f"Loading dataset from: {input_file}")
    
    # Load dataset
    try:
        df = pd.read_csv(input_file)
        print(f"Original dataset shape: {df.shape}")
    except Exception as e:
        print(f"Error loading dataset: {e}")
        return None
    
    # Display basic info
    print(f"\nOriginal columns: {len(df.columns)}")
    print(f"Original rows: {len(df)}")
    
    # Step 1: Clean column names
    print("\nStep 1: Cleaning column names...")
    df = clean_column_names(df)
    
    # Identify prognosis column (look for 'prognosis' in column names, or use second-to-last if last is unnamed)
    if 'prognosis' in df.columns.str.lower():
        prognosis_col = [col for col in df.columns if 'prognosis' in col.lower()][0]
    elif df.columns[-1].startswith('Unnamed'):
        # If last column is unnamed, prognosis is likely second-to-last
        prognosis_col = df.columns[-2]
    else:
        prognosis_col = df.columns[-1]
    print(f"Prognosis column identified: {prognosis_col}")
    
    # Step 2: Clean prognosis column
    print("\nStep 2: Cleaning prognosis column...")
    df = clean_prognosis_column(df, prognosis_col)
    
    # Step 3: Clean symptom columns
    print("\nStep 3: Cleaning symptom columns...")
    df = clean_symptom_columns(df, prognosis_col)
    
    # Step 4: Remove duplicates
    print("\nStep 4: Removing duplicates...")
    df = remove_duplicates(df)
    
    # Step 5: Remove invalid rows
    print("\nStep 5: Removing invalid rows...")
    df = remove_invalid_rows(df, prognosis_col)
    
    # Final statistics
    print(f"\n{'='*50}")
    print("Cleaning Complete!")
    print(f"{'='*50}")
    print(f"Final dataset shape: {df.shape}")
    print(f"Number of unique diseases: {df[prognosis_col].nunique()}")
    print(f"Disease distribution:")
    print(df[prognosis_col].value_counts().head(10))
    
    # Save cleaned dataset
    if output_file:
        df.to_csv(output_file, index=False)
        print(f"\nCleaned dataset saved to: {output_file}")
    
    return df


def main():
    """Main function to clean both training and testing datasets"""
    base = Path(__file__).resolve().parent
    data_dir = base / "data" / "kaggledataset.csv"
    
    # Clean training dataset
    training_file = data_dir / "Training.csv"
    training_output = data_dir / "Training_cleaned.csv"
    
    if training_file.exists():
        print("="*50)
        print("CLEANING TRAINING DATASET")
        print("="*50)
        train_df = clean_dataset(training_file, training_output)
        
        if train_df is not None:
            print("\nTraining dataset cleaned successfully!")
    else:
        print(f"Training file not found: {training_file}")
    
    # Clean testing dataset
    testing_file = data_dir / "Testing.csv"
    testing_output = data_dir / "Testing_cleaned.csv"
    
    if testing_file.exists():
        print("\n" + "="*50)
        print("CLEANING TESTING DATASET")
        print("="*50)
        test_df = clean_dataset(testing_file, testing_output)
        
        if test_df is not None:
            print("\nTesting dataset cleaned successfully!")
    else:
        print(f"Testing file not found: {testing_file}")
    
    print("\n" + "="*50)
    print("ALL DATASETS CLEANED!")
    print("="*50)


if __name__ == "__main__":
    main()

