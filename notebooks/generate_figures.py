import os
import pandas as pd
import matplotlib.pyplot as plt

data_path = r"D:\bda_lab16_project\data\cleaned_data.csv"
fig_dir = r"D:\bda_lab16_project\output\figures"
os.makedirs(fig_dir, exist_ok=True)

df = pd.read_csv(data_path)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

plt.rcParams.update({"figure.dpi": 150, "axes.grid": True, "grid.alpha": 0.3})

# Figure 1: Dish Distribution by Clean_VibeTag (matches MapReduce output)
vibe_counts = df["Clean_VibeTag"].dropna().value_counts()
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(vibe_counts.index, vibe_counts.values, color=["#2b6cb0", "#38a169", "#dd6b20", "#805ad5"])
ax.set_title("FoodRank Islamabad: Dish Count by VibeTag", fontsize=13, fontweight="bold")
ax.set_xlabel("VibeTag Category")
ax.set_ylabel("Number of Dishes")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1, int(bar.get_height()), ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "fig1_vibetag_distribution.png"))
plt.close()

# Figure 2: Average Dish Price (PKR) by Islamabad Sector (Top 10)
sector_price = df.groupby("Sector")["Price"].mean().dropna().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(9, 5))
sector_price.sort_values().plot(kind="barh", ax=ax, color="#3182ce")
ax.set_title("Average Dish Price (PKR) by Top 10 Islamabad Sectors", fontsize=13, fontweight="bold")
ax.set_xlabel("Average Price (PKR)")
ax.set_ylabel("Sector")
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "fig2_avg_price_by_sector.png"))
plt.close()

# Figure 3: Price vs Rating Scatter Plot colored by Clean_VibeTag
fig, ax = plt.subplots(figsize=(8.5, 5.5))
for vibe, group in df.dropna(subset=["Price", "Rating", "Clean_VibeTag"]).groupby("Clean_VibeTag"):
    ax.scatter(group["Price"], group["Rating"], label=vibe, alpha=0.75, s=45)
ax.set_title("Dish Price (PKR) vs Rating by VibeTag", fontsize=13, fontweight="bold")
ax.set_xlabel("Price (PKR)")
ax.set_ylabel("Rating (out of 5.0)")
ax.legend(title="Clean_VibeTag")
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "fig3_price_vs_rating.png"))
plt.close()

print("Saved 3 new figures to", fig_dir)
for f in sorted(os.listdir(fig_dir)):
    print(" -", f)
