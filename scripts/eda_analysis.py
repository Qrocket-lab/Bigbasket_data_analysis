import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def setup_plot_style():
    """Setup consistent plot style"""
    sns.set_style("whitegrid")
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.rcParams['figure.figsize'] = (12, 8)

def load_data():
    """Load cleaned dataset"""
    try:
        df = pd.read_csv('data/processed/bigbasket_cleaned.csv')
        print("Dataset loaded successfully.")
        return df
    except FileNotFoundError:
        print("Error: Cleaned dataset not found. Run preprocessing first.")
        return None

def create_eda_plots(df, save_dir='docs/images/'):
    """Create and save EDA plots"""
    os.makedirs(save_dir, exist_ok=True)
    
    # 1. Price distributions
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    sns.histplot(df['sale_price'], kde=True, bins=30, ax=ax1, color='skyblue')
    ax1.set_title('Distribution of Sale Price')
    ax1.set_xlabel('Sale Price (INR)')
    
    sns.histplot(df['market_price'], kde=True, bins=30, ax=ax2, color='coral')
    ax2.set_title('Distribution of Market Price')
    ax2.set_xlabel('Market Price (INR)')
    plt.tight_layout()
    plt.savefig(f'{save_dir}price_distributions.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 2. Rating distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['rating'], kde=True, bins=20, color='green')
    plt.title('Distribution of Product Rating')
    plt.xlabel('Rating')
    plt.ylabel('Frequency')
    plt.savefig(f'{save_dir}rating_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 3. Top categories
    top_categories = df['category'].value_counts().nlargest(10)
    plt.figure(figsize=(12, 8))
    sns.barplot(x=top_categories.values, y=top_categories.index, palette='viridis')
    plt.title('Top 10 Product Categories')
    plt.xlabel('Number of Products')
    plt.tight_layout()
    plt.savefig(f'{save_dir}top_categories.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4. Rating vs Discount
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='discount_percentage', y='rating', data=df, alpha=0.6, color='dodgerblue')
    plt.title('Rating vs. Discount Percentage')
    plt.xlabel('Discount Percentage (%)')
    plt.ylabel('Product Rating')
    plt.savefig(f'{save_dir}rating_vs_discount.png', dpi=300, bbox_inches='tight')
    plt.show()

def generate_summary_statistics(df):
    """Generate comprehensive summary statistics"""
    print("=== BIGBASKET DATA ANALYSIS SUMMARY ===")
    print(f"Total Products: {len(df):,}")
    print(f"Total Categories: {df['category'].nunique()}")
    print(f"Total Brands: {df['brand'].nunique()}")
    print(f"\n--- Price Statistics ---")
    print(f"Average Sale Price: ₹{df['sale_price'].mean():.2f}")
    print(f"Average Market Price: ₹{df['market_price'].mean():.2f}")
    print(f"Average Discount: {df['discount_percentage'].mean():.2f}%")
    print(f"Average Rating: {df['rating'].mean():.2f}/5.0")
    
    print(f"\n--- Top 5 Categories ---")
    top_cats = df['category'].value_counts().head()
    for cat, count in top_cats.items():
        print(f"  {cat}: {count:,} products")
    
    print(f"\n--- Discount Insights ---")
    high_discount = df[df['discount_percentage'] > 50]
    print(f"Products with >50% discount: {len(high_discount):,}")
    print(f"Average rating of high-discount products: {high_discount['rating'].mean():.2f}")

if __name__ == "__main__":
    setup_plot_style()
    df = load_data()
    
    if df is not None:
        create_eda_plots(df)
        generate_summary_statistics(df)

