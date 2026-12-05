import pandas as pd

# Load the Netflix dataset
df = pd.read_csv("data/raw/netflix_titles.csv")

# Display first five rows
print("\nFIRST FIVE ROWS:")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe(include="all"))