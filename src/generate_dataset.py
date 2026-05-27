import os
import random
import csv

def generate_mall_customers():
    """
    Generates a realistic Mall Customer Segmentation dataset with 200 records.
    The data is generated using a cluster-based distribution to guarantee
    clear segmentation for K-Means analysis, representing the five standard personas.
    """
    print("Generating high-fidelity 'Mall_Customers.csv'...")

    # Set random seed for reproducibility
    random.seed(42)

    # Output directory
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'Mall_Customers.csv')

    # Defining statistical bounds for 5 clusters in (Annual Income k$, Spending Score 1-100)
    # 1. Budget Customers (Low Income, Low Spending)
    # 2. Conservative Buyers (High Income, Low Spending)
    # 3. Standard Spenders (Medium Income, Medium Spending)
    # 4. Young Spenders (Low Income, High Spending)
    # 5. Premium Customers (High Income, High Spending)

    # Let's specify exact proportions and distributions to total 200 records
    clusters = [
        {
            "name": "Budget Customers",
            "income_range": (15, 39),
            "spending_range": (5, 38),
            "age_range": (19, 67),
            "count": 23
        },
        {
            "name": "Conservative Buyers",
            "income_range": (70, 137),
            "spending_range": (1, 40),
            "age_range": (30, 59),
            "count": 35
        },
        {
            "name": "Standard Spenders",
            "income_range": (39, 71),
            "spending_range": (35, 61),
            "age_range": (18, 70),
            "count": 81
        },
        {
            "name": "Young Spenders",
            "income_range": (15, 39),
            "spending_range": (60, 99),
            "age_range": (18, 35),
            "count": 22
        },
        {
            "name": "Premium Customers",
            "income_range": (69, 137),
            "spending_range": (63, 97),
            "age_range": (27, 47),
            "count": 39
        }
    ]

    records = []
    customer_id = 1

    for c in clusters:
        for _ in range(c["count"]):
            gender = "Female" if random.random() < 0.56 else "Male"
            age = random.randint(c["age_range"][0], c["age_range"][1])
            income = random.randint(c["income_range"][0], c["income_range"][1])
            spending = random.randint(c["spending_range"][0], c["spending_range"][1])

            records.append({
                "CustomerID": customer_id,
                "Genre": gender, # Classic dataset uses "Genre" as column header for Gender
                "Age": age,
                "Annual Income (k$)": income,
                "Spending Score (1-100)": spending
            })
            customer_id += 1

    # Shuffle the records to make it look like a naturally collected set
    random.shuffle(records)

    # Re-assign IDs from 1 to 200 in chronological order
    for idx, r in enumerate(records):
        r["CustomerID"] = idx + 1

    # Write to CSV
    with open(output_path, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["CustomerID", "Genre", "Age", "Annual Income (k$)", "Spending Score (1-100)"])
        writer.writeheader()
        writer.writerows(records)

    print(f"Dataset successfully saved with {len(records)} records at: {output_path}")

if __name__ == "__main__":
    generate_mall_customers()
