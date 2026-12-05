import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/netflix_titles.csv")

print("Original dataset shape:", df.shape)

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Fill missing text values
text_columns = [
    "director", "cast", "country",
    "date_added", "rating", "duration"
]

for column in text_columns:
    df[column] = df[column].fillna("Unknown")

# Remove extra spaces from text columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Save cleaned dataset
df.to_csv("data/processed/cleaned_netflix.csv", index=False)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nCleaned dataset shape:", df.shape)
print("\nCleaned dataset saved successfully!")