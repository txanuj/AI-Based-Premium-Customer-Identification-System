import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def load_and_preprocess_data(filepath):
    """
    Loads Mall Customers CSV, performs cleaning and encoding of Gender, 
    and returns scaled features ready for clustering.
    """
    print(f"Loading raw data from: {filepath}")
    df = pd.read_csv(filepath)

    # 1. Basic Cleaning
    # Clean whitespace in column names if any
    df.columns = df.columns.str.strip()

    # Rename Genre to Gender for modern standard
    if 'Genre' in df.columns:
        df.rename(columns={'Genre': 'Gender'}, inplace=True)

    print("\n--- Raw Data Summary ---")
    print(f"Dataset shape: {df.shape}")
    print(f"Missing values count:\n{df.isnull().sum()}")
    print("\n--- Descriptive Statistics ---")
    print(df.describe(include='all').to_string())

    # 2. Categorical Encoding
    # Male -> 0, Female -> 1
    df['Gender_Numeric'] = df['Gender'].map({'Male': 0, 'Female': 1})

    # 3. Scaling features for K-Means (we will cluster based on Annual Income & Spending Score)
    # Why? The elbow method and personas are primarily built around income vs spending score.
    # We will scale these features to have 0 mean and 1 variance.
    features_to_scale = ['Annual Income (k$)', 'Spending Score (1-100)']
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(df[features_to_scale])

    scaled_df = pd.DataFrame(scaled_features, columns=['Scaled_Income', 'Scaled_Spending'])
    processed_df = pd.concat([df, scaled_df], axis=1)

    print("\nPreprocessing completed. Features scaled successfully.")
    return processed_df, scaler

if __name__ == "__main__":
    import os
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'Mall_Customers.csv')
    df, scaler = load_and_preprocess_data(data_path)
    print("\nProcessed Data Head:")
    print(df.head())
