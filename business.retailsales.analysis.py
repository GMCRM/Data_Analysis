import pandas as pd

# Load the dataset for question 1 (month based data)
df = pd.read_csv("business.retailsales2.csv")

# Load the dataset for question 2 and 3 (product based data)
df_products = pd.read_csv("business.retailsales.csv")


# Question 1: What is the monthly sales trend year over year?
print("Question 1: What is the monthly sales trend year over year?")


# task:
# connect month names to numbers for easier sorting
month_order = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}
df["Month_Num"] = df["Month"].map(month_order)


#Task:
# Create a pivot table to analyze monthly sales trends year over year
monthly_trend = df.pivot_table(
    index="Month_Num",
    columns="Year",
    values="Total Sales",
    aggfunc="sum"
)

# Sort by Month_Num and replace numbers with month names
monthly_trend = monthly_trend.sort_index()
monthly_trend.index = [month for month, num in sorted(month_order.items(), key=lambda item: item[1])]

print("\nMonthly Sales Trend (Year over Year)")
print(monthly_trend)



print("\nAnswer to question 1: there are multiple months with downward trends year over year as shown below.")


# Task:
# Show what months have a downward trend year to year

# 2017 to 2018
downward_17_18 = monthly_trend[monthly_trend[2017] > monthly_trend[2018]][[2017, 2018]]
print("\nMonths in downward trend from 2017 to 2018:")
if downward_17_18.empty:
    print("None")
else:
    print(downward_17_18)

# 2018 to 2019
downward_18_19 = monthly_trend[monthly_trend[2018] > monthly_trend[2019]][[2018, 2019]]
print("\nMonths in downward trend from 2018 to 2019:")
if downward_18_19.empty:
    print("None")
else:
    print(downward_18_19)
    

# Question 2: Are discounted products helping or hindering the bottom line?
print("\nQuestion 2: Are discounted products helping or hindering the bottom line?")
# task:
# Group by Product Type and sum Gross Sales, Discounts, Returns, Net Sales
discount_summary = df_products.groupby("Product Type")[["Gross Sales","Discounts","Returns","Total Net Sales"]].sum()


# task
# Calculate discount percentage and net profit margin
discount_summary["Discount Percentage"] = (discount_summary["Discounts"] / discount_summary["Gross Sales"]) * 100
discount_summary["Net Profit Margin"] = (discount_summary["Total Net Sales"] / discount_summary["Gross Sales"]) * 100

print("\nDiscount Summary by Product Type")
print(discount_summary)

print("\nAnswer to Question 2:")
print("The 'Net Profit Margin' shows the final profitability after discounts and returns.")
print("Higher discount percentages with mostly positive margins suggest discounts are helping drive volume.")


# Question 3: Top products by quantity sold
print("\nQuestion 3: what are the top 10 product categories by sales volume?")


# task:
# calculate which products sold the most units as indicator of where the market demand is highest (top 10).

product_performance = df_products.groupby("Product Type")["Net Quantity"].sum().sort_values(ascending=False)

print("\nTop 10 Product Categories by Sales Volume")

# Convert to DataFrame for cleaner display
top_10 = product_performance.head(10).to_frame("Units Sold")
print(top_10)

print("\nAnswer to Question 3: The top 10 product categories by sales volume are shown above. The business owner may consider discounting the lower selling products to boost sales or focus marketing efforts on the top sellers.")