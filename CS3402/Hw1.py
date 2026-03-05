"""
Rolla, MO Housing Price Analysis
Homework Assignment - Manual Data Entry Version

Instructions:
1. Fill in the prices and square_feet lists below with your collected data
2. Run the script to generate the plot and analysis
"""

import matplotlib.pyplot as plt
import numpy as np

# ============================================================================
# MANUAL DATA ENTRY SECTION - FILL IN YOUR DATA HERE
# ============================================================================

# List of home prices (in dollars)
prices = [
     270000, 300000, 290000, 310000, 330000, 260000, 350000, 250000, 180000, 320000,
     400000, 240000, 450000, 420000, 430000, 470000, 480000, 500000, 520000, 550000,
    # Add at least 20 values below:
    
]

# List of square footage (must match the number of prices)
square_feet = [
    # Add at least 20 values below (same order as prices):
    1800, 2200, 1900, 2100, 2300, 1700, 2400, 2600, 1600, 2700,
    2800, 1450, 3200, 2950, 3150, 3350, 3450, 3550, 3650, 3750
]

# Official FRED median price per square foot for Rolla, MO
# You can update this with the current value from FRED
fred_median_price_per_sqft = 150.00  # Update this with actual FRED data

# ============================================================================
# ANALYSIS CODE - NO NEED TO EDIT BELOW THIS LINE
# ============================================================================

def analyze_housing_data(prices, square_feet, fred_median):
    """Analyze housing data and create visualizations"""
    
    # Validation
    if len(prices) != len(square_feet):
        print("ERROR: Number of prices and square feet entries don't match!")
        return
    
    if len(prices) < 20:
        print(f"WARNING: Only {len(prices)} samples collected. Need at least 20.")
        if len(prices) == 0:
            print("No data entered yet. Please fill in the prices and square_feet lists above.")
            return
    
    # Convert to numpy arrays for easier calculation
    prices = np.array(prices)
    square_feet = np.array(square_feet)
    
    # Calculate price per square foot for each listing
    price_per_sqft = prices / square_feet
    
    # Calculate median price per square foot from collected data
    median_scraped = np.median(price_per_sqft)
    
    # Calculate the difference
    difference = median_scraped - fred_median
    percent_diff = (difference / fred_median) * 100
    
    # Print results
    print("=" * 60)
    print("ROLLA, MO HOUSING ANALYSIS RESULTS")
    print("=" * 60)
    print(f"Number of samples collected: {len(prices)}")
    print(f"\nPrice range: ${prices.min():,.0f} - ${prices.max():,.0f}")
    print(f"Square footage range: {square_feet.min():,.0f} - {square_feet.max():,.0f} sq ft")
    print(f"\nMedian price per sq ft (your data): ${median_scraped:.2f}")
    print(f"FRED median price per sq ft: ${fred_median:.2f}")
    print(f"\nDifference: ${difference:.2f} ({percent_diff:+.2f}%)")
    print("=" * 60)
    
    # Create visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Plot 1: Scatter plot of Price vs Square Feet
    ax1.scatter(square_feet, prices, alpha=0.6, s=100, color='steelblue', edgecolors='black')
    ax1.set_xlabel('Square Feet', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Price ($)', fontsize=12, fontweight='bold')
    ax1.set_title('Home Prices vs Square Footage\nRolla, MO', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.ticklabel_format(style='plain', axis='y')
    
    # Add trend line
    z = np.polyfit(square_feet, prices, 1)
    p = np.poly1d(z)
    ax1.plot(square_feet, p(square_feet), "r--", alpha=0.8, linewidth=2, label='Trend line')
    ax1.legend()
    
    # Plot 2: Price per Square Foot Distribution
    ax2.hist(price_per_sqft, bins=15, alpha=0.7, color='lightcoral', edgecolor='black')
    ax2.axvline(median_scraped, color='red', linestyle='--', linewidth=2, 
                label=f'Your data median: ${median_scraped:.2f}')
    ax2.axvline(fred_median, color='blue', linestyle='--', linewidth=2, 
                label=f'FRED median: ${fred_median:.2f}')
    ax2.set_xlabel('Price per Square Foot ($)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax2.set_title('Price per Square Foot Distribution', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('/mnt/user-data/outputs/rolla_housing_analysis.png', dpi=300, bbox_inches='tight')
    print("\nPlot saved as 'rolla_housing_analysis.png'")
    plt.show()
    
    return {
        'median_scraped': median_scraped,
        'fred_median': fred_median,
        'difference': difference,
        'percent_diff': percent_diff,
        'num_samples': len(prices)
    }

# Run the analysis
if __name__ == "__main__":
    results = analyze_housing_data(prices, square_feet, fred_median_price_per_sqft)