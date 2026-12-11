import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "data", "netflix_cleaned.csv")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(INPUT_FILE)

# 1. Ratings Analysis
rating_counts = df["rating"].dropna().value_counts()

print("\nTOP 10 NETFLIX RATINGS")
print("=" * 40)
print(rating_counts.head(10))

rating_counts.rename_axis("Rating").reset_index(
    name="Total Titles"
).to_csv(
    os.path.join(REPORT_DIR, "rating_analysis.csv"),
    index=False
)

# Chart 1: Rating distribution
top_ratings = rating_counts.head(10).sort_values()

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    top_ratings.index,
    top_ratings.values,
    color="#526D82",
    height=0.65
)

ax.set_title(
    "Top 10 Netflix Content Ratings",
    fontsize=15,
    fontweight="bold",
    pad=16
)
ax.set_xlabel("Number of Titles")
ax.set_ylabel("Content Rating")

ax.bar_label(bars, fmt="%,d", padding=6, fontsize=10)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(
    os.path.join(REPORT_DIR, "rating_distribution.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# 2. Genre Analysis
genre_df = df.assign(
    genre=df["listed_in"].astype("string").str.split(", ")
).explode("genre")

genre_df["genre"] = genre_df["genre"].str.strip()

genre_df = genre_df[
    genre_df["genre"].notna() &
    (genre_df["genre"] != "")
]

genre_counts = genre_df["genre"].value_counts()

print("\nTOP 10 NETFLIX GENRES")
print("=" * 40)
print(genre_counts.head(10))

genre_counts.head(10).rename_axis("Genre").reset_index(
    name="Total Titles"
).to_csv(
    os.path.join(REPORT_DIR, "genre_analysis.csv"),
    index=False
)

# Chart 2: Genre distribution
top_genres = genre_counts.head(10).sort_values()

fig, ax = plt.subplots(figsize=(11, 6))

bars = ax.barh(
    top_genres.index,
    top_genres.values,
    color="#C43B3B",
    height=0.65
)

ax.set_title(
    "Top 10 Genres in Netflix Catalogue",
    fontsize=15,
    fontweight="bold",
    pad=16
)
ax.set_xlabel("Number of Titles")
ax.set_ylabel("Genre")

ax.bar_label(bars, fmt="%,d", padding=6, fontsize=10)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(
    os.path.join(REPORT_DIR, "top_10_genres.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# 3. Ratings by Content Type
rating_type = df.groupby(
    ["rating", "type"]
).size().unstack(fill_value=0)

rating_type.to_csv(
    os.path.join(REPORT_DIR, "ratings_by_content_type.csv")
)

print("\nRatings and Genre Analysis completed successfully!")
print("Charts and CSV reports updated.")
print("Reports saved in reports folder.")
