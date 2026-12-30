"""Project 2: Sales Data Analysis.

Monthly sales (in thousand rupees) of three products over one year.
The numbers are invented sample data.
"""

import numpy as np

THRESHOLD = 200

MONTHS = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
PRODUCTS = np.array(["Laptop", "Mobile", "Tablet"])

# Rows are months, columns are products.
SALES = np.array([
    [80, 60, 30], [75, 65, 28], [90, 70, 35], [85, 72, 30],
    [95, 80, 32], [70, 68, 25], [65, 75, 27], [88, 82, 31],
    [92, 90, 36], [120, 110, 45], [130, 125, 50], [105, 100, 40],
])


def main():
    """Run the analysis and print insights."""
    monthly = SALES.sum(axis=1)     # total per month
    product = SALES.sum(axis=0)     # total per product

    print(f"Total yearly sales: {SALES.sum()}")
    print(f"Average monthly sales: {monthly.mean():.2f}")
    print(f"Highest month: {MONTHS[monthly.argmax()]} ({monthly.max()})")
    print(f"Lowest month: {MONTHS[monthly.argmin()]} ({monthly.min()})")

    print("\nMONTH COMPARISON")
    change = np.diff(monthly)       # this month minus the previous one
    print(f"{MONTHS[0]}: {monthly[0]}")
    for month, value, delta in zip(MONTHS[1:], monthly[1:], change):
        print(f"{month}: {value} ({delta:+d})")

    high = monthly > THRESHOLD
    print(f"\nMonths above {THRESHOLD}:", ", ".join(MONTHS[high]))

    print("\nPRODUCT TOTALS")
    for name, value in zip(PRODUCTS, product):
        share = value / SALES.sum() * 100
        print(f"{name:<7} {value:>5}  ({share:.1f}%)")

    quarters = monthly.reshape(4, 3).sum(axis=1)

    print("\nBUSINESS INSIGHTS")
    print(f"- Best product: {PRODUCTS[product.argmax()]}")
    print(f"- Weakest product: {PRODUCTS[product.argmin()]}")
    print(f"- Best quarter: Q{quarters.argmax() + 1} ({quarters.max()})")
    print(f"- {high.sum()} of 12 months crossed the threshold")
    print(f"- Biggest rise was in {MONTHS[change.argmax() + 1]} "
          f"(+{change.max()})")
    print(f"- Biggest fall was in {MONTHS[change.argmin() + 1]} "
          f"({change.min()})")


if __name__ == "__main__":
    main()


# Expected output:
# Total yearly sales: 2501
# Average monthly sales: 208.42
# Highest month: Nov (305)
# Lowest month: Jun (163)
#
# MONTH COMPARISON
# Jan: 170
# Feb: 168 (-2)
# Mar: 195 (+27)
# Apr: 187 (-8)
# May: 207 (+20)
# Jun: 163 (-44)
# Jul: 167 (+4)
# Aug: 201 (+34)
# Sep: 218 (+17)
# Oct: 275 (+57)
# Nov: 305 (+30)
# Dec: 245 (-60)
#
# Months above 200: May, Aug, Sep, Oct, Nov, Dec
#
# PRODUCT TOTALS
# Laptop   1095  (43.8%)
# Mobile    997  (39.9%)
# Tablet    409  (16.4%)
#
# BUSINESS INSIGHTS
# - Best product: Laptop
# - Weakest product: Tablet
# - Best quarter: Q4 (825)
# - 6 of 12 months crossed the threshold
# - Biggest rise was in Oct (+57)
# - Biggest fall was in Dec (-60)
