import pandas as pd
df = pd.read_csv("Dataset.csv")
restaurant_chains = df["Restaurant Name"].value_counts()
chains = restaurant_chains[restaurant_chains > 1]
print("Top 10 Restaurant Chains:")
print(chains.head(10))
chain_analysis = df.groupby("Restaurant Name").agg(
    Average_Rating=("Aggregate rating", "mean"),
    Average_Votes=("Votes", "mean"),
    Number_of_Outlets=("Restaurant Name", "count")
)
chain_analysis = chain_analysis[chain_analysis["Number_of_Outlets"] > 1]
chain_analysis = chain_analysis.sort_values(
    by="Average_Rating",
    ascending=False
)
print("\nTop 10 Restaurant Chains Based on Average Rating:")
print(chain_analysis.head(10))