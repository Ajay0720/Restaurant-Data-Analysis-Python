import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Dataset.csv")
price_count = df["Price range"].value_counts().sort_index()
print("Number of Restaurants in Each Price Range:")
print(price_count)
price_percentage = (price_count/len(df))*100
print("\nPercentage of Restaurants in Each Price Range:")
print(price_percentage.round(2))
plt.figure(figsize=(7,5))
plt.bar(price_count.index,price_count.values,color="skyblue")
plt.title("Distribution of Restaurant Price Ranges")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.grid(axis="y",linestyle="--",alpha=0.5)
plt.savefig("Price_Range_Distribution.png")
plt.show()