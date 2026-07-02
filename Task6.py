import pandas as pd
df = pd.read_csv("Dataset.csv")
cuisine_counts = df["Cuisines"].value_counts().head(10)
print("Top 10 Most Common Cuisine Combinations:")
print(cuisine_counts)
cuisine_ratings = df.groupby("Cuisines").agg(
    Average_Rating=("Aggregate rating", "mean"),
    Restaurant_Count=("Cuisines", "count")
)
cuisine_ratings = cuisine_ratings[cuisine_ratings["Restaurant_Count"] >= 10]
cuisine_ratings = cuisine_ratings.sort_values(by="Average_Rating", ascending=False)
print("\nTop 10 Cuisine Combinations with Highest Average Ratings:")
print(cuisine_ratings.head(10))