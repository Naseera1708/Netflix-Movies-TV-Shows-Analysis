import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_netflix.csv")

# Create output folder
os.makedirs("outputs/figures", exist_ok=True)

sns.set_theme(style="whitegrid")

# Create a 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# 1. Movies vs TV Shows
sns.countplot(data=df, x="type", ax=axes[0, 0])
axes[0, 0].set_title("Movies vs TV Shows Distribution")
axes[0, 0].set_xlabel("Content Type")
axes[0, 0].set_ylabel("Number of Titles")

# 2. Top 10 Genres
genres = df["listed_in"].str.split(",").explode().str.strip()
top_genres = genres.value_counts().head(10)

sns.barplot(
    x=top_genres.values,
    y=top_genres.index,
    ax=axes[0, 1]
)
axes[0, 1].set_title("Top 10 Popular Genres")
axes[0, 1].set_xlabel("Number of Titles")
axes[0, 1].set_ylabel("Genre")

# 3. Content released by year
yearly = df["release_year"].value_counts().sort_index()

axes[1, 0].plot(yearly.index, yearly.values)
axes[1, 0].set_title("Netflix Content Released Across Years")
axes[1, 0].set_xlabel("Release Year")
axes[1, 0].set_ylabel("Number of Titles")

# 4. Top 10 Countries
countries = df["country"].str.split(",").explode().str.strip()
countries = countries[countries != "Unknown"]
top_countries = countries.value_counts().head(10)

sns.barplot(
    x=top_countries.values,
    y=top_countries.index,
    ax=axes[1, 1]
)
axes[1, 1].set_title("Top 10 Countries by Netflix Content")
axes[1, 1].set_xlabel("Number of Titles")
axes[1, 1].set_ylabel("Country")

# Adjust spacing
plt.tight_layout(pad=3.0, h_pad=4.0, w_pad=3.0)

# Save dashboard
plt.savefig(
    "outputs/figures/netflix_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Netflix dashboard saved successfully!")