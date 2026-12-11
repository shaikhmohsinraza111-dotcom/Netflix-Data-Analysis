import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "data", "netflix_cleaned.csv")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(INPUT_FILE)

# Release year analysis
year_counts = df["release_year"].dropna().astype(int).value_counts().sort_index()

print("\nTOP 10 RELEASE YEARS")
print("=" * 40)
print(df["release_year"].value_counts().head(10))

# Save yearly report
year_counts.rename_axis("Release Year").reset_index(
    name="Total Titles"
).to_csv(
    os.path.join(REPORT_DIR, "release_year_analysis.csv"),
    index=False
)

# Chart 1: Overall release year trend
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    year_counts.index,
    year_counts.values,
    color="#526D82",
    linewidth=2,
    marker="o",
    markersize=4
)

ax.set_title(
    "Netflix Titles by Release Year",
    fontsize=15,
    fontweight="bold",
    pad=16
)
ax.set_xlabel("Release Year")
ax.set_ylabel("Number of Titles")

ax.set_xticks(year_counts.index[::2])
ax.tick_params(axis="x", rotation=45)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(
    os.path.join(REPORT_DIR, "release_year_trend.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

# Chart 2: Movies vs TV Shows by release year
year_type = df.groupby(
    ["release_year", "type"]
).size().unstack(fill_value=0)

year_type = year_type.loc[2000:2021]

# Ensure both content types are available
for content_type in ["Movie", "TV Show"]:
    if content_type not in year_type.columns:
        year_type[content_type] = 0

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    year_type.index,
    year_type["Movie"],
    label="Movies",
    color="#C43B3B",
    linewidth=2,
    marker="o",
    markersize=4
)

ax.plot(
    year_type.index,
    year_type["TV Show"],
    label="TV Shows",
    color="#526D82",
    linewidth=2,
    marker="o",
    markersize=4
)

ax.set_title(
    "Movies vs TV Shows by Release Year (2000–2021)",
    fontsize=15,
    fontweight="bold",
    pad=16
)
ax.set_xlabel("Release Year")
ax.set_ylabel("Number of Titles")

ax.set_xticks(year_type.index[::2])
ax.legend(title="Content Type", frameon=False)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(
    os.path.join(REPORT_DIR, "yearly_movies_tv_comparison.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("\nRelease year analysis completed successfully!")
print("Both charts and CSV report updated.")
print("Reports saved in reports folder.")
