import pandas as pd
import numpy as np

# 1. Creating a Pandas Series
data = [10, 20, 30, 40, 50]
series = pd.Series(data)

print("Original Series:")
print(series)

# 2. Accessing elements
print("\nAccessing elements at index 2 and 4:")
print(f"Element at index 2: {series[2]}")
print(f"Element at index 4: {series[4]}")

# 3. Mathematical Operations
print("\nMathematical Operations:")
print(f"Adding 5 to each element:\n{series + 5}")
print(f"\nSubtracting 10 from each element:\n{series - 10}")
print(f"\nMultiplying each element by 2:\n{series * 2}")
print(f"\nDividing each element by 5:\n{series / 5}")
print(f"\nSquare of each element:\n{series ** 2}")

# 4. Aggregation Operations
print("\nAggregation Operations:")
print(f"Sum of elements: {series.sum()}")
print(f"Mean of elements: {series.mean()}")
print(f"Minimum element: {series.min()}")
print(f"Maximum element: {series.max()}")

# 5. Indexing and Slicing
print("\nIndexing and Slicing:")
print(f"Slicing from index 1 to 3:\n{series[1:4]}")

# 6. Conditional Selection
print("\nConditional Selection:")
print(f"Elements greater than 20:\n{series[series > 20]}")

# 7. Applying a custom function
print("\nApplying Custom Function:")
def subtract_three(x):
    return x - 3

print(f"Subtracting 3 from each element using custom function:\n{series.apply(subtract_three)}")

# 8. Sorting the elements
print("\nSorting the elements in ascending order:")
print(series.sort_values())

# 9. Checking for NaN values
print("\nChecking for NaN values:")
print(series.isna())
