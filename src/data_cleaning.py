
import pandas as pd
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "data", "Dataset.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "data", "netflix_cleaned.csv")

# 1. Load dataset
df = pd.read_csv(INPUT_FILE)

print("Original Dataset Shape:", df.shape)

# 2. Dataset overview
print("\nDataset Information:")
print(df.info())

# 3. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 4. Remove duplicate records
duplicates = df.duplicated().sum()
print("\nDuplicate Records:", duplicates)

df = df.drop_duplicates()

# 5. Standardize text columns
text_columns = [
    "type", "title", "director", "country",
    "rating", "duration", "listed_in"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# 6. Standardize Type
df["type"] = df["type"].str.title()

# 7. Standardize Rating
df["rating"] = df["rating"].str.upper()

# 8. Handle missing values
df["director"] = df["director"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")
df["date_added"] = df["date_added"].fillna("Unknown")

# 9. Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 10. Export cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned dataset saved successfully!")
print("Output:", OUTPUT_FILE)
