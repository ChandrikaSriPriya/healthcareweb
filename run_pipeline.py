"""
Complete Pipeline Script
This script runs the entire process:
1. Clean the dataset
2. Train the model
3. Prepare everything for the web application
"""

import subprocess
import sys
from pathlib import Path


def run_script(script_name):
    """Run a Python script and handle errors"""
    print(f"\n{'='*60}")
    print(f"Running: {script_name}")
    print(f"{'='*60}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=False
        )
        print(f"\n✓ {script_name} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Error running {script_name}: {e}")
        return False
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        return False


def main():
    """Run the complete pipeline"""
    print("="*60)
    print("HEALTHCARE DISEASE PREDICTION - COMPLETE PIPELINE")
    print("="*60)
    
    steps = [
        ("clean_dataset.py", "Data Cleaning"),
        ("train_model.py", "Model Training")
    ]
    
    for script, description in steps:
        print(f"\n{'='*60}")
        print(f"STEP: {description}")
        print(f"{'='*60}")
        
        if not run_script(script):
            print(f"\n✗ Pipeline failed at: {description}")
            print("Please check the error messages above and fix the issues.")
            sys.exit(1)
    
    print("\n" + "="*60)
    print("PIPELINE COMPLETE!")
    print("="*60)
    print("\nNext steps:")
    print("1. Your cleaned datasets are in: data/kaggledataset.csv/")
    print("2. Your trained model is in: model/model.pkl")
    print("3. You can now build your web application!")
    print("="*60)


if __name__ == "__main__":
    main()

