import os
import json
import pandas as pd
from generate_dataset import generate_mall_customers
from data_preprocessing import load_and_preprocess_data
from clustering_model import find_optimal_clusters, fit_kmeans
import visualizations as vis

def main():
    print("======================================================================")
    # 0. Set Paths
    base_dir = os.path.dirname(os.path.dirname(__file__))
    data_path = os.path.join(base_dir, 'data', 'Mall_Customers.csv')
    clustered_data_path = os.path.join(base_dir, 'data', 'Mall_Customers_Clustered.csv')
    
    # 1. Generate Dataset if not exists
    if not os.path.exists(data_path):
        generate_mall_customers()
        
    # 2. Preprocess Data
    df_processed, scaler = load_and_preprocess_data(data_path)
    scaled_data = df_processed[['Scaled_Income', 'Scaled_Spending']].values
    
    # 3. Perform Elbow analysis & optimal clusters search
    wcss, silhouette_scores = find_optimal_clusters(scaled_data, max_k=10)
    
    # 4. Fit K-Means
    df_final, kmeans, kpis = fit_kmeans(df_processed, scaled_data, n_clusters=5)
    
    # Save the final clustered data
    df_final.to_csv(clustered_data_path, index=False)
    print(f"\nFinal clustered dataset saved to: {clustered_data_path}")
    
    # 5. Generate and save visualizations
    print("\nGenerating visual assets...")
    output_dir = vis.create_output_dir()
    
    vis.plot_elbow_method(wcss, output_dir)
    vis.plot_clusters_2d(df_final, kmeans, scaler, output_dir)
    vis.plot_clusters_3d(df_final, output_dir)
    vis.plot_heatmap(df_final, output_dir)
    vis.plot_pairplot(df_final, output_dir)
    vis.plot_distributions_and_boxplots(df_final, output_dir)
    
    # 6. Save KPI statistics and summaries to JSON for web dashboard
    # Convert dataframe to json-serializable format
    kpis_dict = kpis.reset_index().to_dict(orient='records')
    
    # Also save the clean customer data as a JSON list for the frontend dashboard
    customer_list = df_final[[
        'CustomerID', 'Gender', 'Age', 'Annual Income (k$)', 
        'Spending Score (1-100)', 'Persona'
    ]].to_dict(orient='records')
    
    dashboard_data = {
        "kpis": kpis_dict,
        "customers": customer_list
    }
    
    # Save to dashboard directory
    dashboard_dir = os.path.join(base_dir, 'dashboard')
    os.makedirs(dashboard_dir, exist_ok=True)
    dashboard_data_path = os.path.join(dashboard_dir, 'data.js')
    
    with open(dashboard_data_path, 'w', encoding='utf-8') as f:
        f.write(f"const mallCustomerData = {json.dumps(dashboard_data, indent=2)};")
        
    print(f"Interactive data successfully exported to dashboard at: {dashboard_data_path}")
    print("\n======================================================================")
    print("AI-Based Premium Customer Identification System pipeline ran successfully!")
    print("======================================================================")

if __name__ == "__main__":
    main()
