import numpy as np
# product names
products=np.array([
    "laptop",
    "mobile",
    "tablet",
    "headphones",
    "keyboard"
])
# sales data for 4 days
sales=np.array([
    [50000, 55000, 60000, 52000],
    [20000, 25000, 23000, 28000],
    [15000, 18000, 17000, 16000],
    [3000, 3500, np.nan, 4000],
    [2000, 2500, 2200, 2800]
])
print("=============SALES DATA=========")
print(sales)

# replace missing values
daily_means=np.nanmean(sales,axis=0)
missing_rows, missing_cols=np.where(np.isnan(sales))
sales_clean=sales.copy()
sales_clean[missing_rows, missing_cols]=daily_means[missing_cols]
print("=========CLEAN DATA=========")
print(sales_clean)

# total sales for each product
product_total=np.sum(sales_clean, axis=1)
print("=========Product Total========")
for product, total in zip(products, product_total):
    print(product, ":", total)

# average daily sales for each product
product_averages=np.mean(sales, axis=1)
print("========Product Average======")
for product, average in zip(products, product_averages):  
    print(product, ":", round(average,2))

# highest and lowest sales
highest=np.argmax(product_total)
lowest=np.argmin(product_total)
print("highest selling product:",products[highest])
print("lowest selling product:", products[lowest])

# sort product by total sales
sorted=np.argsort(product_total)[::-1]
print("=======sales ranking=======")
for index in sorted:
    print(product[index],":",product_total[index])

# daily total sales
daily_total=np.sum(sales_clean, axis=0) 
print("=======DAILY TOTALS========")
for day, total in enumerate(daily_total,start=1):
    print("Day", day, ":", total) 

# overall statistics
print("total revenue:", np.sum(sales_clean))
print("average sales:",round(np.mean(sales_clean),2))
print("highest sales:", np.max(sales_clean))
print("lowest sales:", np.min(sales_clean))
print("standard deviation:",round(np.std(sales_clean),2))

# product sales distribution
print("=========sales distribution========")
print("25 percentile:",np.percentile(sales_clean,25))
print("75 percentile:",np.percentile(sales_clean,75))

