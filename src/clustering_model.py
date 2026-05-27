import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def find_optimal_clusters(scaled_data, max_k=10):
    """
    Computes Within-Cluster Sum of Squares (WCSS) and Silhouette scores 
    for K values up to max_k.
    """
    wcss = []
    silhouette_scores = []
    
    # We start Silhouette from K=2 because it requires at least 2 clusters
    for k in range(1, max_k + 1):
        kmeans = KMeans(n_clusters=k, init='k-means++', max_iter=300, n_init=10, random_state=42)
        # Note: scikit-learn random_state parameter is standard for deterministic results
        kmeans.fit(scaled_data)
        wcss.append(kmeans.inertia_)
        
        if k > 1:
            score = silhouette_score(scaled_data, kmeans.labels_)
            silhouette_scores.append((k, score))
            
    return wcss, silhouette_scores

def fit_kmeans(df, scaled_data, n_clusters=5):
    """
    Fits K-Means with specified number of clusters.
    Dynamically maps the cluster assignments to standard business personas
    based on the cluster centroids to ensure consistency.
    """
    print(f"\nFitting K-Means model with K={n_clusters} clusters...")
    kmeans = KMeans(n_clusters=n_clusters, init='k-means++', max_iter=300, n_init=10, random_state=42)
    kmeans.fit(scaled_data)
    
    df['Cluster_ID'] = kmeans.labels_
    
    # Calculate the unscaled centroids of the clusters
    cluster_means = df.groupby('Cluster_ID')[['Annual Income (k$)', 'Spending Score (1-100)', 'Age']].mean()
    print("\n--- Unscaled Cluster Centroids (Mean Values) ---")
    print(cluster_means)
    
    # Let's map cluster IDs to professional business personas dynamically
    # 1. Budget Customers: Low Income (< 50k), Low Spending (< 40)
    # 2. Young Spenders: Low Income (< 50k), High Spending (> 60)
    # 3. Conservative Buyers: High Income (> 70k), Low Spending (< 40)
    # 4. Premium Customers: High Income (> 70k), High Spending (> 60)
    # 5. Standard Spenders: Middle Income (40-70k), Middle Spending (35-65)
    
    persona_mapping = {}
    for cluster_id, row in cluster_means.iterrows():
        income = row['Annual Income (k$)']
        spending = row['Spending Score (1-100)']
        
        if income < 45 and spending < 45:
            persona_mapping[cluster_id] = "Budget Customers"
        elif income < 45 and spending >= 50:
            persona_mapping[cluster_id] = "Young Spenders"
        elif income >= 65 and spending < 45:
            persona_mapping[cluster_id] = "Conservative Buyers"
        elif income >= 65 and spending >= 50:
            persona_mapping[cluster_id] = "Premium Customers"
        else:
            persona_mapping[cluster_id] = "Standard Spenders"
            
    df['Persona'] = df['Cluster_ID'].map(persona_mapping)
    
    # Print cluster distribution and some stats
    print("\n--- Persona Distribution ---")
    distribution = df['Persona'].value_counts()
    print(distribution)
    
    # Calculate Revenue Contribution by Cluster (represented by Total Income * count of the cluster)
    print("\n--- KPI Metrics by Persona ---")
    kpis = df.groupby('Persona').agg(
        Count=('CustomerID', 'count'),
        Avg_Age=('Age', 'mean'),
        Avg_Income=('Annual Income (k$)', 'mean'),
        Avg_Spending=('Spending Score (1-100)', 'mean')
    )
    
    # Calculate Total Revenue Proxy (Total Annual Income of this cluster)
    total_income_sum = df['Annual Income (k$)'].sum()
    kpis['Revenue_Proxy'] = df.groupby('Persona')['Annual Income (k$)'].sum()
    kpis['Revenue_Contribution_Pct'] = (kpis['Revenue_Proxy'] / total_income_sum) * 100
    
    print(kpis.to_string())
    
    return df, kmeans, kpis

if __name__ == "__main__":
    import os
    from data_preprocessing import load_and_preprocess_data
    
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'Mall_Customers.csv')
    df, scaler = load_and_preprocess_data(data_path)
    scaled_data = df[['Scaled_Income', 'Scaled_Spending']].values
    
    wcss, sil = find_optimal_clusters(scaled_data)
    print("\nCalculated WCSS for Elbow Method:")
    for idx, w in enumerate(wcss):
        print(f"  K={idx+1}: WCSS = {w:.2f}")
        
    df, kmeans, kpis = fit_kmeans(df, scaled_data)
