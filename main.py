import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv("amazon_products.csv")
print("1. First 5 rows")
print(df.head())
print("---------------------------")

print("2. Dataset Shape:", df.shape)
print("---------------------------")
print("3. Missing Values: \n", df.isnull().sum())
print("---------------------------")

# 2. Basic statistics
print("4. Basic Statistics:")
print(df[["price", "rating", "num_reviews", "stock_quantity"]].describe())
print("---------------------------")
avg_price = np.mean(df["price"])
avg_ratting = np.mean(df["rating"])
print(f"Average Price: {avg_price:.2f}")
print(f"Average Rating: {avg_ratting:.2f}")
print("---------------------------")

# 3. Category wise analysis
category_summary = df.groupby("category").agg(
    total_products = ("product_id", "count"),
    avg_price=("price", "mean"),
    avg_ratting=("rating", "mean"),
    total_reviews=("num_reviews", "sum")
).round(2).sort_values("total_products", ascending=False)
print("5. Category-wise-analysis:")
print(category_summary)
print("---------------------------")

# 4.Top rated Product 
top_rated = df[df["num_reviews"] >= 100].sort_values(
    ["rating", "num_reviews"], ascending=False
).head(10)
print("\n6. Top 10 rated product (min 100 reviews): ")
print(top_rated[["product_name", "category", "rating", "num_reviews"]])
print("---------------------------")

# 5. Charts
# 1. Number of per category
plt.figure(figsize=(8,5))
category_summary["total_products"].plot(kind="bar", color="skyblue")
plt.title("1.Number of per category")
plt.ylabel("Number of Product")
plt.xlabel("Category")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("1.Number_of_per_category.png", dpi=500)
plt.show()

# 2. Average price per Category
plt.figure(figsize=(8,5))
category_summary["avg_price"].plot(kind="bar", color="orange")
plt.title("2.Average Price Per Category")
plt.ylabel("Average Price (Rs.)")
plt.xlabel("Category")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("2.Average_Price_Per_Category.png", dpi=500)
plt.show()

# 3. Rating Distribution
plt.figure(figsize=(8,5))
plt.hist(df["rating"], bins=10, color="Green", edgecolor="Black")
plt.title("3.Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Numbers of Products")
plt.tight_layout()
plt.savefig("3.Rating_Distribution.png", dpi=500)
plt.show()

# 4. Price VS Rating Scatter plot
plt.figure(figsize=(8,5))
plt.scatter(df["price"], df["rating"], alpha=0.5, color="Purple")
plt.title("4.Price VS Rating")
plt.xlabel("Price (Rs.)")
plt.ylabel("Rating")
plt.tight_layout()
plt.savefig("4.Price_VS_Rating.png", dpi=500)
plt.show()

# 5. Average Discount by Brand 
brand_discount = df.groupby("brand")["discount_percent"].mean().round(2).sort_values(ascending=False)
plt.figure(figsize=(8,5))
brand_discount.plot(kind="bar", color="Tomato")
plt.title("5.Average Discount % by Brand")
plt.ylabel("Average Discount (%)")
plt.xlabel("Brand")
plt.xticks(rotation=40)
plt.tight_layout()
plt.savefig("5.Average_Discount_%_by_Brand.png", dpi=500)
plt.show()

# 6. Category Share (pie Chart)
plt.figure(figsize=(8,5))
category_summary["total_products"].plot(kind="pie", autopct="%1.1f%%")
plt.title("6.Category Share")
plt.ylabel("")
plt.tight_layout()
plt.savefig("6.Category_Share.png", dpi=500)
plt.show()