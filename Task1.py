import pandas as pd
df = pd.read_csv("Dataset.csv")
top_cuisines = df["Cuisines"].value_counts().head(3)
print("Top 3 Most Common Cuisines:")
print(top_cuisines)
total_restaurants = len(df)
print("\nPercentage of Restaurants Serving Each Top Cuisine:")

for cuisine, count in top_cuisines.items():
    percentage = (count / total_restaurants) * 100
    print(f"{cuisine}: {percentage:.2f}%")