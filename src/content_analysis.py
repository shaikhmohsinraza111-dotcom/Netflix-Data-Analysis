import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, "data", "netflix_cleaned.csv")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORT_DIR, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

counts = df["type"].value_counts()
counts.index = counts.index.str.replace("Tv Show", "TV Show")

total = counts.sum()
percentages = counts / total * 100

print("\nNETFLIX CONTENT DISTRIBUTION")
print("=" * 40)

for name, value in counts.items():
    print(f"{name}: {value:,} ({percentages[name]:.2f}%)")

print("\nKEY OBSERVATION")
movie_share = percentages.get("Movie", 0)
tv_share = percentages.get("TV Show", 0)

print(
    f"Movies account for {movie_share:.2f}% of titles, "
    f"while TV Shows account for {tv_share:.2f}%."
)

# Bar chart
fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.barh(
    counts.index,
    counts.values,
    height=0.5,
    color=["#C43B3B", "#526D82"]
)

ax.set_title("Netflix Library: Movies and TV Shows",
             fontsize=15, fontweight="bold", pad=18)
ax.set_xlabel("Number of Titles")
ax.set_ylabel("Content Type")
ax.bar_label(bars, fmt="%,d", padding=8)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(os.path.join(REPORT_DIR, "content_type_bar_chart.png"),
            dpi=300, bbox_inches="tight")
plt.close()

# Donut chart
fig, ax = plt.subplots(figsize=(7, 7))

ax.pie(
    counts.values,
    labels=counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#C43B3B", "#526D82"],
    pctdistance=0.78,
    wedgeprops={"width": 0.42, "edgecolor": "white"}
)

ax.text(0, 0, f"{total:,}\nTitles",
        ha="center", va="center",
        fontsize=17, fontweight="bold")

ax.set_title("Share of Movies and TV Shows",
             fontsize=15, fontweight="bold", pad=18)

plt.tight_layout()
plt.savefig(os.path.join(REPORT_DIR, "content_type_pie_chart.png"),
            dpi=300, bbox_inches="tight")
plt.close()

report = pd.DataFrame({
    "Content Type": counts.index,
    "Total Titles": counts.values,
    "Percentage": percentages.values.round(2)
})

report.to_csv(os.path.join(REPORT_DIR, "content_type_analysis.csv"),
              index=False)

print("\nCharts and report updated successfully.")
