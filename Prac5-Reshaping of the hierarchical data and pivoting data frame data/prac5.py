import pandas as pd
import numpy as np

# Create a sample DataFrame for demonstration
data = {
    'Date': ['2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02', '2024-01-03', '2024-01-03'],
    'City': ['New York', 'Los Angeles', 'New York', 'Los Angeles', 'New York', 'Los Angeles'],
    'Temperature': [32, 75, 30, 72, 28, 70],
    'Humidity': [80, 10, 85, 15, 90, 12]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# 1. Pivoting DataFrame using pivot()
pivot_df = df.pivot(index='Date', columns='City', values=['Temperature', 'Humidity'])
print("\n1. Pivoted DataFrame:")
print(pivot_df)

# 2. Pivoting DataFrame using pivot_table() with aggregation
data_agg = {
    'Date': ['2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02', '2024-01-03', '2024-01-03'],
    'City': ['New York', 'New York', 'Los Angeles', 'Los Angeles', 'New York', 'New York'],
    'Temperature': [32, 35, 72, 74, 28, 30],
    'Humidity': [80, 78, 15, 18, 90, 92]
}
df_agg = pd.DataFrame(data_agg)
pivot_table_df = df_agg.pivot_table(
    index='Date',
    columns='City',
    values=['Temperature', 'Humidity'],
    aggfunc='mean'
)
print("\n2. Pivot Table DataFrame (with aggregation):")
print(pivot_table_df)

# 3. Melting DataFrame (Unpivoting)
melted_df = df.melt(
    id_vars=['Date', 'City'],
    value_vars=['Temperature', 'Humidity'],
    var_name='Metric',
    value_name='Value'
)
print("\n3. Melted DataFrame:")
print(melted_df)

# 4. Stacking and Unstacking DataFrame (Hierarchical Reshaping)
df_stacked = df.set_index(['Date', 'City'])
stacked_df = df_stacked.stack()
print("\n4a. Stacked DataFrame (Hierarchical):")
print(stacked_df)

unstacked_df = stacked_df.unstack()
print("\n4b. Unstacked DataFrame (Reverted to original columns):")
print(unstacked_df)