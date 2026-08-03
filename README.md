# Amazon Product Analysis

A beginner-friendly data analytics project that analyzes a synthetic Amazon-style
product dataset using Python (Pandas, NumPy, Matplotlib) and MySQL.

## Objective
To explore product pricing, ratings, discounts, and category trends, and to
practice core data analyst skills: data cleaning, aggregation, SQL querying,
and data visualization.

## Dataset
`amazon_products.csv` — 1000 synthetic products with the following columns:

| Column | Description |
|---|---|
| product_id | Unique product ID |
| product_name | Product name |
| category | Product category (Electronics, Books, Beauty, etc.) |
| brand | Brand name |
| price | Original price (Rs.) |
| discount_percent | Discount offered (%) |
| rating | Product rating (1.0 - 5.0) |
| num_reviews | Number of customer reviews |
| stock_quantity | Units in stock |
| selling_price | Price after discount |

The dataset is generated using `generate_data.py` (NumPy random generation),
so it can be re-created or resized anytime.

## Project Structure
```
amazon_project/
├── amazon_products.csv  # Dataset
├── analysis.sql         # MySQL schema + analysis queries
├── main.py           # Python analysis + chart generation
├── 1.products_per_category.png
├── 2.avg_price_per_category.png
├── 3.rating_distribution.png
├── 4.price_vs_rating.png
├── 5.avg_discount_by_brand.png
├── 6.category_share.png
└── README.md
```

## How to Run
1. Install dependencies: `pip install pandas numpy matplotlib`
2. (Optional) Regenerate the dataset: `python generate_data.py`
3. Run the analysis: `python analysis.py`
4. For SQL analysis, load `amazon_products.csv` into MySQL using
   `analysis.sql` and run the included queries.

## Key Insights
- Average product price across the catalog is ~Rs. 7,436, with an average
  rating of 3.05.
- **Books** and **Grocery** are the largest categories by product count.
- **Home & Kitchen** and **Clothing** products have slightly higher average
  ratings than other categories.
- No strong correlation is visible between price and rating — expensive
  products are not necessarily rated higher.
- Discount percentages vary noticeably by brand, useful for identifying
  which brands run the most promotions.

## Tools Used
- Python: Pandas, NumPy, Matplotlib
- MySQL (schema + analytical queries)

## Author
Harshit Arya — BCA Student, CCSU Meerut
