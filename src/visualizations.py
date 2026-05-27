import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Set cohesive premium styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16,
    'figure.dpi': 150
})

# Custom Harmonious HSL/HEX color palette
# Budget: Slate Blue, Conservative: Muted Gold/Amber, Standard: Muted Grey, Young: Vibrant Coral, Premium: Emerald Green
PERSONA_COLORS = {
    "Budget Customers": "#5c7cfa",      # Slate Blue
    "Conservative Buyers": "#f59f00",    # Muted Gold / Orange
    "Standard Spenders": "#868e96",       # Cool Grey
    "Young Spenders": "#f03e3e",         # Coral Red
    "Premium Customers": "#0ca678"       # Emerald Green
}

def create_output_dir():
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'outputs')
    os.makedirs(output_dir, exist_ok=True)
    return output_dir

def plot_elbow_method(wcss, output_dir):
    """
    Plots the WCSS (Within-Cluster Sum of Squares) curve to demonstrate the Elbow Method.
    """
    plt.figure(figsize=(8, 5))
    k_range = range(1, len(wcss) + 1)
    
    # Plot line and dots
    plt.plot(k_range, wcss, marker='o', markersize=8, color='#3b5bdb', linewidth=2.5, label='WCSS')
    
    # Highlight the elbow point (K=5)
    if len(wcss) >= 5:
        plt.axvline(x=5, linestyle='--', color='#f03e3e', linewidth=1.5, label='Optimal K = 5 (Elbow)')
        plt.scatter(5, wcss[4], color='#f03e3e', s=150, zorder=5, edgecolors='black')
        
    plt.title('The Elbow Method for Optimal K', pad=15, fontweight='bold')
    plt.xlabel('Number of Clusters (K)', labelpad=10)
    plt.ylabel('Within-Cluster Sum of Squares (WCSS)', labelpad=10)
    plt.xticks(k_range)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(frameon=True, facecolor='white', edgecolor='#e9ecef')
    plt.tight_layout()
    
    path = os.path.join(output_dir, 'elbow_curve.png')
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Elbow curve visualization saved to: {path}")

def plot_clusters_2d(df, kmeans, scaler, output_dir):
    """
    Plots the 2D scatter plot of Annual Income vs. Spending Score colored by Persona.
    Includes cluster centroids.
    """
    plt.figure(figsize=(10, 7.5))
    
    # Draw scatter plot
    sns.scatterplot(
        data=df,
        x='Annual Income (k$)',
        y='Spending Score (1-100)',
        hue='Persona',
        palette=PERSONA_COLORS,
        s=80,
        alpha=0.85,
        edgecolor='w',
        linewidth=0.8
    )
    
    # Draw Centroids
    # Unscale centroids
    scaled_centroids = kmeans.cluster_centers_
    centroids = scaler.inverse_transform(scaled_centroids)
    
    # Plot unscaled centroids
    plt.scatter(
        centroids[:, 0],
        centroids[:, 1],
        s=250,
        c='black',
        marker='*',
        label='Cluster Centroids',
        edgecolors='white',
        linewidths=1.5,
        zorder=10
    )
    
    plt.title('AI-Based Customer Segments (K-Means Clustering)', pad=20, fontweight='bold', fontsize=15)
    plt.suptitle('Mall Retail Customer Base (n=200)', y=0.92, fontsize=10, style='italic', color='#495057')
    plt.xlabel('Annual Income (k$)', labelpad=10)
    plt.ylabel('Spending Score (1-100)', labelpad=10)
    
    plt.xlim(10, 145)
    plt.ylim(0, 105)
    
    plt.legend(title='Customer Personas', frameon=True, facecolor='white', edgecolor='#e9ecef', loc='upper right')
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    
    path = os.path.join(output_dir, 'cluster_scatter_2d.png')
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"2D cluster scatter plot saved to: {path}")

def plot_clusters_3d(df, output_dir):
    """
    Plots a 3D scatter plot of Age vs. Annual Income vs. Spending Score.
    """
    fig = plt.figure(figsize=(11, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Set background color to clean white
    ax.set_facecolor('white')
    ax.grid(True, linestyle=':', alpha=0.4)
    
    # Render clusters in 3D
    for persona, color in PERSONA_COLORS.items():
        sub_df = df[df['Persona'] == persona]
        ax.scatter(
            sub_df['Age'],
            sub_df['Annual Income (k$)'],
            sub_df['Spending Score (1-100)'],
            c=color,
            label=persona,
            s=60,
            edgecolors='white',
            linewidths=0.5,
            alpha=0.8
        )
        
    ax.set_title('3D Customer Segmentation (Age, Income & Spending Profile)', pad=20, fontweight='bold', fontsize=14)
    ax.set_xlabel('Age', labelpad=10)
    ax.set_ylabel('Annual Income (k$)', labelpad=10)
    ax.set_zlabel('Spending Score (1-100)', labelpad=10)
    
    ax.legend(title='Customer Personas', loc='upper right', bbox_to_anchor=(1.15, 0.8), frameon=True, facecolor='white')
    plt.tight_layout()
    
    path = os.path.join(output_dir, 'cluster_scatter_3d.png')
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"3D cluster scatter plot saved to: {path}")

def plot_heatmap(df, output_dir):
    """
    Plots correlation heatmap of numeric features.
    """
    plt.figure(figsize=(7, 5.5))
    
    # Only correlation of interest
    corr_features = ['Age', 'Annual Income (k$)', 'Spending Score (1-100)', 'Gender_Numeric']
    corr_matrix = df[corr_features].corr()
    
    # Rename for readability
    corr_matrix.rename(
        index={'Gender_Numeric': 'Is Female (0=No, 1=Yes)'},
        columns={'Gender_Numeric': 'Is Female (0=No, 1=Yes)'},
        inplace=True
    )
    
    sns.heatmap(
        corr_matrix,
        annot=True,
        cmap='coolwarm',
        vmin=-1,
        vmax=1,
        center=0,
        fmt=".3f",
        linewidths=0.8,
        cbar_kws={'label': 'Correlation Coefficient'}
    )
    
    plt.title('Numeric Feature Correlation Heatmap', pad=15, fontweight='bold')
    plt.tight_layout()
    
    path = os.path.join(output_dir, 'correlation_heatmap.png')
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Heatmap visualization saved to: {path}")

def plot_pairplot(df, output_dir):
    """
    Saves a comprehensive Seaborn pairplot of Age, Income, and Spending score colored by Persona.
    """
    # Exclude non-essential columns for a cleaner plot
    plot_df = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)', 'Persona']]
    
    g = sns.pairplot(
        plot_df,
        hue='Persona',
        palette=PERSONA_COLORS,
        diag_kind='kde',
        plot_kws={'alpha': 0.7, 's': 40, 'edgecolor': 'w', 'linewidth': 0.5},
        diag_kws={'fill': True}
    )
    
    g.fig.suptitle('Multivariate Pairwise Profile Matrix', y=1.02, fontweight='bold', fontsize=14)
    
    path = os.path.join(output_dir, 'pairplot_clusters.png')
    g.savefig(path, dpi=200)
    plt.close()
    print(f"Pairplot visualization saved to: {path}")

def plot_distributions_and_boxplots(df, output_dir):
    """
    Plots customer distribution by cluster and boxplots for income/spending.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # 1. Customer Distribution Bar Plot
    persona_counts = df['Persona'].value_counts()
    sns.barplot(
        x=persona_counts.index,
        y=persona_counts.values,
        palette=PERSONA_COLORS,
        ax=axes[0],
        hue=persona_counts.index,
        legend=False
    )
    
    # Add count values on top of bars
    for i, v in enumerate(persona_counts.values):
        axes[0].text(i, v + 1, str(v), ha='center', fontweight='bold')
        
    axes[0].set_title('Customer Distribution by Segment', pad=15, fontweight='bold')
    axes[0].set_xlabel('Persona', labelpad=10)
    axes[0].set_ylabel('Number of Customers', labelpad=10)
    axes[0].tick_params(axis='x', rotation=15)
    
    # 2. Box Plot of Age and Spending Score
    # We will show Annual Income by Persona
    sns.boxplot(
        data=df,
        x='Persona',
        y='Annual Income (k$)',
        palette=PERSONA_COLORS,
        ax=axes[1],
        hue='Persona',
        legend=False
    )
    axes[1].set_title('Annual Income Distribution by Segment', pad=15, fontweight='bold')
    axes[1].set_xlabel('Persona', labelpad=10)
    axes[1].set_ylabel('Annual Income (k$)', labelpad=10)
    axes[1].tick_params(axis='x', rotation=15)
    
    plt.tight_layout()
    path = os.path.join(output_dir, 'distributions_and_boxplots.png')
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Distributions and boxplots saved to: {path}")
