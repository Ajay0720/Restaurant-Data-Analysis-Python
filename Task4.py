import pandas as pd
df = pd.read_csv("Dataset.csv")
delivery_count=df["Has Online delivery"].value_counts()
print("Restaurants with Online Delivery:")
print(delivery_count)
delivery_percentage=(delivery_count/len(df))*100
print("\nPercentage of Restaurants with Online Delivery:")
print(delivery_percentage.round(2))
average_rating=df.groupby("Has Online delivery")["Aggregate rating"].mean()
print("\nAverage Rating Based on Online Delivery:")
print(average_rating.round(2))