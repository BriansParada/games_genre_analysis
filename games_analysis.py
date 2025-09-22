import pandas as pd
import matplotlib.pyplot as plt
import ast

games_df = pd.read_csv("games.csv")
print(games_df["Number of Reviews"])
def parse_count(x):
    if isinstance(x, str):
        return int(float(x.replace('K',''))*1000) if 'K' in x else int(x)
    return x

for col in ['Times Listed', 'Number of Reviews', 'Plays', 'Playing', 'Backlogs', 'Wishlist']:
    games_df[col] = games_df[col].apply(parse_count)
print(games_df["Number of Reviews"])
# Clean genres
games_df['Genres'] = games_df['Genres'].apply(ast.literal_eval)
df_exploded = games_df.explode('Genres')

# Group by genre
genre_stats = df_exploded.groupby('Genres').agg({
    'Rating':'mean', 'Plays':'median', 'Wishlist':'median'
}).sort_values('Rating', ascending=False)

# Plot
genre_stats['Rating'].plot(kind='bar', figsize=(10,5), title='Average Rating by Genre')
plt.show(block=False)

# Count the number of games per genre
genre_counts = df_exploded['Genres'].value_counts()
# --- Plot ---
# Define a threshold for rare genres (e.g., fewer than 20 games)
threshold = 20
major_genres = genre_counts[genre_counts >= threshold]
other_count = genre_counts[genre_counts < threshold].sum()

# Add "Other" category
genre_counts_cleaned = major_genres.copy()
genre_counts_cleaned['Other'] = other_count

# --- Plot ---
plt.figure(figsize=(12,6))
genre_counts_cleaned.sort_values(ascending=False).plot(
    kind='bar', color='cornflowerblue'
)

plt.title('Number of Games by Genre (Rare Genres Grouped as "Other")')
plt.xlabel('Genre')
plt.ylabel('Number of Games')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show(block=False)

# --- Plot ---
plt.figure(figsize=(8,6))
plt.scatter(games_df['Rating'], games_df['Number of Reviews'], alpha=0.6)

plt.xlabel('Rating')
plt.ylabel('Number of Reviews')
plt.title('Ratings vs. Number of Reviews')
plt.yscale('log')
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()