import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.csv"

def load_data():
    """Load the business dataset."""
    return pd.read_csv(DATA_FILE)

def calculate_metrics(data):
    """Calculate revenue, cost, and profit."""
    data["Revenue"] = data["Units_Sold"] * data["Unit_Price"]
    data["Total_Cost"] = data["Units_Sold"] * data["Cost_Per_Unit"]
    data["Profit"] = data["Revenue"] - data["Total_Cost"]
    return data

def show_business_metrics(data):
    """Display overall business KPIs."""
    total_revenue = data["Revenue"].sum()
    total_cost = data["Total_Cost"].sum()
    total_profit = data["Profit"].sum()
    profit_margin = (total_profit / total_revenue) * 100

    print("\n=== KEY PERFORMANCE INDICATORS ===")
    print(f"Total Revenue: ₹{total_revenue:,.2f}")
    print(f"Total Cost: ₹{total_cost:,.2f}")
    print(f"Total Profit: ₹{total_profit:,.2f}")
    print(f"Profit Margin: {profit_margin:.2f}%")

def analyze_products(data):
    """Analyze product sales and profitability."""
    product_sales = (
        data.groupby("Product")["Units_Sold"]
        .sum()
        .sort_values(ascending=False)
    )

    product_profit = (
        data.groupby("Product")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n=== PRODUCT PERFORMANCE ===")
    print("\nUnits Sold by Product:")
    print(product_sales)

    print("\nProfit by Product:")
    print(product_profit)

    print("\nBest-Selling Product:", product_sales.idxmax())
    print("Most Profitable Product:", product_profit.idxmax())

def analyze_regions(data):
    """Analyze revenue and profit by region."""
    region_sales = (
        data.groupby("Region")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    region_profit = (
        data.groupby("Region")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\n=== REGIONAL PERFORMANCE ===")
    print("\nRevenue by Region:")
    print(region_sales)
    print("\nProfit by Region:")
    print(region_profit)

    print("\nTop Revenue Region:", region_sales.idxmax())
    print("Top Profit Region:", region_profit.idxmax())

def create_charts(data):
    """Create business analysis charts."""
    product_revenue = (
        data.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    product_revenue.plot(kind="bar")
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(BASE_DIR / "revenue_by_product.png", dpi=150)
    plt.close()

    region_profit = (
        data.groupby("Region")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    region_profit.plot(kind="bar")
    plt.title("Profit by Region")
    plt.xlabel("Region")
    plt.ylabel("Profit")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(BASE_DIR / "profit_by_region.png", dpi=150)
    plt.close()

def main():
    data = load_data()

    print("=== BUSINESS DATA ANALYZER ===")
    print("\nTotal Records:", len(data))
    data = calculate_metrics(data)
    show_business_metrics(data)
    analyze_products(data)
    analyze_regions(data)
    create_charts(data)

if __name__ == "__main__":
    main()