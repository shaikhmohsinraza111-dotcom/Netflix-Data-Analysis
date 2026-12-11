import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "data", "netflix_cleaned.csv")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(INPUT_FILE)

# Split multiple countries into separate rows
country_df = df.assign(
    country=df["country"].astype("string").str.split(", ")
).explode("country")

country_df["country"] = country_df["country"].str.strip()

# Remove missing and unknown countries
country_df = country_df[
    country_df["country"].notna() &
    (~country_df["country"].str.lower().isin(
        ["unknown", "not given", ""]
    ))
]

# Count titles by country
country_counts = country_df["country"].value_counts()
top_10 = country_counts.head(10)

print("\nTOP 10 COUNTRIES BY NETFLIX CONTENT")
print("=" * 45)
print(top_10)

# Save country analysis CSV
top_10.rename_axis("Country").reset_index(
    name="Total Titles"
).to_csv(
    os.path.join(REPORT_DIR, "country_analysis.csv"),
    index=False
)

# Chart 1: Top 10 countries
fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    top_10.index[::-1],
    top_10.values[::-1],
    height=0.65,
    color="#526D82"
)

ax.set_title(
    "Top 10 Countries by Netflix Content",
    fontsize=15,
    fontweight="bold",
    pad=16
)
ax.set_xlabel("Number of Titles")
ax.set_ylabel("Country")

ax.bar_label(bars, fmt="%,d", padding=6, fontsize=10)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(
    os.path.join(REPORT_DIR, "top_10_countries.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# Chart 2: Movies vs TV Shows by country
country_type = country_df.groupby(
    ["country", "type"]
).size().unstack(fill_value=0)

top_country_type = country_type.reindex(top_10.index).fillna(0)

# Ensure both content types are available
for content_type in ["Movie", "TV Show"]:
    if content_type not in top_country_type.columns:
        top_country_type[content_type] = 0

top_country_type = top_country_type[
    ["Movie", "TV Show"]
]

fig, ax = plt.subplots(figsize=(10, 6))

top_country_type.plot(
    kind="barh",
    ax=ax,
    color=["#C43B3B", "#526D82"],
    width=0.7
)

ax.set_title(
    "Movies and TV Shows Across Top 10 Countries",
    fontsize=15,
    fontweight="bold",
    pad=16
)
ax.set_xlabel("Number of Titles")
ax.set_ylabel("Country")
ax.legend(title="Content Type", frameon=False)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)
ax.invert_yaxis()

plt.tight_layout()
plt.savefig(
    os.path.join(REPORT_DIR, "country_type_comparison.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("\nCountry analysis completed successfully!")
print("Both charts and CSV report updated.")
print("Reports saved in reports folder.")
