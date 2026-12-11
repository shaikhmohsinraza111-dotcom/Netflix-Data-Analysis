import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, "data", "netflix_cleaned.csv")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

df = pd.read_csv(INPUT_FILE)
total = len(df)

# Content distribution
content_counts = df["type"].value_counts()
content_percentages = content_counts / total * 100

# Country analysis: exclude missing values
country_df = df.assign(
    country=df["country"].astype("string").str.split(", ")
).explode("country")

country_df["country"] = country_df["country"].str.strip()

country_df = country_df[
    country_df["country"].notna() &
    (~country_df["country"].str.lower().isin(
        ["unknown", "not given", ""]
    ))
]

top_countries = country_df["country"].value_counts().head(5)

# Genre analysis
genre_df = df.assign(
    genre=df["listed_in"].str.split(", ")
).explode("genre")

top_genres = genre_df["genre"].value_counts().head(5)

# Release year
top_years = df["release_year"].value_counts().head(5)

# Ratings
top_ratings = df["rating"].value_counts().head(5)

# Build report
lines = []

lines.append("NETFLIX DATA ANALYSIS")
lines.append("BUSINESS INSIGHTS REPORT")
lines.append("=" * 55)

lines.append("\n1. DATASET OVERVIEW")
lines.append(f"Total titles analysed: {total:,}")
lines.append(f"Total columns: {len(df.columns)}")

lines.append("\n2. CONTENT DISTRIBUTION")
for name, count in content_counts.items():
    lines.append(
        f"{name}: {count:,} titles "
        f"({content_percentages[name]:.2f}%)"
    )

lines.append(
    "\nObservation: Movies form the larger share of this dataset. "
    "TV Shows account for a smaller share of the available titles."
)

lines.append("\n3. TOP 5 COUNTRIES")
for country, count in top_countries.items():
    lines.append(f"{country}: {count:,} title-country entries")

lines.append(
    "\nObservation: The United States has the highest number of "
    "country entries, followed by India and the United Kingdom. "
    "A title associated with multiple countries is counted for each."
)

lines.append("\n4. TOP 5 GENRES")
for genre, count in top_genres.items():
    lines.append(f"{genre}: {count:,} title-genre entries")

lines.append(
    "\nObservation: International Movies and Dramas are the "
    "most frequently listed genres. Titles may belong to more "
    "than one genre."
)

lines.append("\n5. TOP 5 RELEASE YEARS")
for year, count in top_years.items():
    lines.append(f"{year}: {count:,} titles")

lines.append(
    "\nObservation: 2018 has the highest title count in this "
    "dataset. This describes release years, not Netflix's "
    "annual acquisition or production volume."
)

lines.append("\n6. TOP 5 CONTENT RATINGS")
for rating, count in top_ratings.items():
    lines.append(f"{rating}: {count:,} titles")

lines.append(
    "\nObservation: TV-MA is the most common rating, followed "
    "by TV-14. The dataset contains a substantial amount of "
    "content carrying mature-audience classifications."
)

lines.append("\n7. BUSINESS RECOMMENDATIONS")
lines.append(
    "1. Review the strong representation of Movies when "
    "planning the balance of the content catalogue."
)
lines.append(
    "2. Examine country-level representation to identify "
    "markets that may need further audience research."
)
lines.append(
    "3. Use genre popularity as an input for content research, "
    "alongside viewing and engagement data."
)
lines.append(
    "4. Compare release-year patterns with viewing data before "
    "making decisions about catalogue additions."
)
lines.append(
    "5. Consider rating distribution when planning content "
    "for different audience segments."
)

lines.append("\n8. DATA LIMITATIONS")
lines.append(
    "- Country and genre counts can include multiple entries "
    "for one title."
)
lines.append(
    "- Missing country information was excluded from country rankings."
)
lines.append(
    "- This dataset alone does not provide viewing hours, revenue, "
    "audience engagement or profitability."
)
lines.append(
    "- Findings describe this dataset and do not establish "
    "business causation."
)

report_text = "\n".join(lines)

output_file = os.path.join(
    REPORT_DIR, "business_insights_report.txt"
)

with open(output_file, "w", encoding="utf-8") as file:
    file.write(report_text)

print(report_text)
print("\nBusiness Insights Report generated successfully.")
print("Saved at:", output_file)
