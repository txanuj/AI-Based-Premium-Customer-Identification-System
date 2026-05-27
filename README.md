# AI-Based Premium Customer Identification System 🚀
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Library: scikit-learn](https://img.shields.io/badge/library-scikit--learn-orange.svg)](https://scikit-learn.org/)
[![Library: pandas](https://img.shields.io/badge/library-pandas-lightgrey.svg)](https://pandas.pydata.org/)
[![UI: Vanilla CSS & ChartJS](https://img.shields.io/badge/UI-Vanilla%20CSS%20%26%20Chart.js-emerald.svg)](#interactive-dashboard)
[![Pipeline Status](https://img.shields.io/badge/pipeline-active-success.svg)](#technical-tasks)

An enterprise-level data science and retail intelligence system that employs **unsupervised machine learning (K-Means)** to segment store customer profiles and formulate targeted marketing playbooks. Designed to help retail organizations maximize customer lifetime value (LTV), capture untapped purchasing power, and optimize ad spend.

---

## 📈 Project Overview
Standard generic marketing campaigns erode brand margins and fail to engage high-value buyers. This system bridges the gap between raw purchase card transactions and executive marketing decisions by isolating five distinct behavioral customer cohorts:

1. **Premium Customers (19.5%):** High income, high store spend. Affluent advocates driving **30.3%** of our total revenue potential.
2. **Conservative Buyers (16.5%):** High income, low store spend. Massive untapped asset.
3. **Young Spenders (10.5%):** Low income, high spend. Trend-conscious impulse buyers.
4. **Budget Customers (11.5%):** Low income, low spend. Frugal, highly price-sensitive shoppers.
5. **Standard Spenders (42.0%):** Muted income, moderate spend. Rock-solid baseline operational volume.

---

## 🖥️ Interactive Dashboard Preview

The project includes a state-of-the-art, **responsive glassmorphism dashboard** built with modern Vanilla CSS and Chart.js.
* **KPI Metrics Panel:** Real-time visibility into segment size, spend scores, and revenue proxies.
* **Interactive Scatter Chart:** Dynamic 2D customer database matrix allowing detail-inspection on hover.
* **Persona Archetype Explorer:** Deep-dive demographic profiles and business value details.
* **Custom Retail Strategy Playbook:** Direct channel tactics for Loyalty, Discount, and Personalization campaigns.
* **Customer Database Explorer:** Tabular grid featuring real-time ID search, gender filters, persona filters, and dynamic programmatic recommendations.

---

## 📁 Repository Directory Structure
```
.
├── data/
│   ├── Mall_Customers.csv             # Raw generated customer dataset
│   └── Mall_Customers_Clustered.csv   # Final dataset with K-Means labels
├── src/
│   ├── generate_dataset.py            # High-fidelity dataset generation
│   ├── data_preprocessing.py          # Data cleaning, scaling, and encoding
│   ├── clustering_model.py            # K-Means & Elbow/Silhouette validation
│   ├── visualizations.py              # Exporting high-res Matplotlib/Seaborn plots
│   └── main.py                        # Pipeline entry point & JSON data compiler
├── outputs/                           # Exported high-res visualizations
│   ├── elbow_curve.png
│   ├── cluster_scatter_2d.png
│   ├── cluster_scatter_3d.png
│   ├── correlation_heatmap.png
│   ├── pairplot_clusters.png
│   └── distributions_and_boxplots.png
├── dashboard/                         # Web dashboard source
│   ├── index.html                     # Sleek single-page interface
│   ├── styles.css                     # Modern custom styles & animations
│   ├── data.js                        # Compiled data payload
│   └── app.js                         # State management & pagination engine
├── deliverables/                      # Career & documentation assets
│   ├── resume_description.md          # ATS-friendly STAR method bullet points
│   ├── internship_documentation.md    # Modular design & flowchart specs
│   └── interview_qna.md               # 15 analytics & modeling Q&As
├── Premium_Customer_Identification_Report.md  # Formal C-suite business analysis report
└── README.md                          # Repository instructions
```

---

## ⚙️ Installation & Running Guide

### Prerequisites
Make sure you have Python 3.8+ installed on your machine.

### 1. Clone & Set Up Environment
Navigate to your target directory and install the required data science libraries:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### 2. Execute Data Pipeline
Run the modular data pipeline from the project root. This command will verify/generate the dataset, fit the K-Means clustering model, export high-resolution plots to the `outputs/` folder, and compile the static database for the web dashboard:
```bash
python src/main.py
```

### 3. Launch Interactive Dashboard
Simply double-click or open `dashboard/index.html` in any web browser. No complex Python server is required as the data is securely compiled directly into `dashboard/data.js` via the pipeline!

---

## 📊 Analytics Results & Storytelling Insights

### The Elbow Choice ($K=5$)
Using the WCSS metric computed in `clustering_model.py`, the Elbow Method displays a distinct inflection curve at $K=5$, providing maximum group definition and Silhouette separability.

| Persona | Count | Avg Income | Avg Spend Score | Revenue Proxy | Value Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Premium Customers** | 39 | $104.2k | 79.4 | $4,063k | `CRITICAL` |
| **Conservative Buyers** | 33 | $106.0k | 18.6 | $3,497k | `HIGH EFFORT` |
| **Standard Spenders** | 84 | $55.4k | 45.8 | $4,650k | `STABLE` |
| **Young Spenders** | 21 | $28.0k | 80.6 | $589k | `ENGAGING` |
| **Budget Customers** | 23 | $25.7k | 20.1 | $590k | `LOW EFFORT` |

### Core Strategic Highlights:
* **The Premium Opportunity:** Highly brand-active. Accounts for **30.3%** of our total revenue potential while representing just **19.5%** of active cardholders. Playbook: Experiential VIP Club, concierge services.
* **The Latent Opportunity:** Affluent but selective. They represent a **26.1%** potential purchase share but are currently under-indexing in sales. Playbook: Detailed utility catalog, value bundling.
* **The Viral Opportunity:** Starter salaries but huge mall excitement. Playbook: Gamified app features, BNPL financing, mobile push alerts.

---

## 🛠️ Technology Stack
* **Languages:** Python, Javascript (ES6), HTML5
* **Styling:** Bespoke, responsive Vanilla CSS
* **Modeling & Preprocessing:** scikit-learn (StandardScaler, KMeans, Silhouette Metrics)
* **Data Processing:** pandas, numpy, JSON parsing
* **Visualizations:** seaborn, matplotlib
* **Charting Engine:** Chart.js (CDN-delivered)

---
*Developed by the Retail Analytics Group. Fully documented and optimized for deployment.*
