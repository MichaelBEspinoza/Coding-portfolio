import pandas as pd 

# 1 Load both datasets into pandas DataFrames.
cust = pd.read_csv("customers.csv")
sales = pd.read_csv("sales.csv")

print("")
print("")

# 2 Check basic structure:

#customers
print(cust.head())
print("")
print("")
print(cust.info())
# 5 columns, 10 entries

#sales
print(sales.head())
print("")
print("")
print(sales.info())

print("")
print("")

#check duplicates

#customers
dup_mask = cust.duplicated()#true if it is duplicated
num_dups = dup_mask.sum()

print( "#cust duplicates: ", num_dups)

# cust = cust.drop_duplicates() if it had duplicates

#sales
dup_masks = sales.duplicated()
nums_dups = dup_masks.sum()

print( "#sales duplicates: ", nums_dups)

print("")
print("")
print("")
print("")

print(cust)

print("")
print("")

print(sales)

print("")
print("")
print("")
print("")
print("")
print("")


sales['date'] = pd.to_datetime(sales['date'])

print(sales.info())

#4 Standardize text (capitalize, remove extra spaces).

#customers
for col in [ 'name', 'region']:
    cust[col] =  cust[col].astype(str).str.strip().str.title()
    #convert to a string cust[col].astype(str)
    #.str.strip() delete white spaces
    #.str.title() capitalize correctly

print(cust.head())

print("")
print("")

#sales
for col in['product','category','region']:
    sales[col] =  sales[col].astype(str).str.strip().str.title()

print(sales.dtypes)
print(sales.head())

print("")
print("")

#5 Add a new column total = price × quantity.

sales['total'] = sales['price'] * sales['quantity']
print(sales.head())

print("")
print("")
print("")
print("")


#6 Fill missing loyalty_points with 0.

cust['loyalty_points'] = cust['loyalty_points'].fillna(0)

#7 Merge both datasets on customer_id and region.

merge_df = sales.merge(cust, on =["customer_id","region"],how = "left")

print(merge_df.head())
print("")
print("")
print("")
print("")
print(merge_df.info())
print("")
print("")
print("")
print("")

#sales.merge(...)	start from the sales table
#on=["customer_id", "region"]	merge using both columns as keys
#how="left"	keep all sales, even if a customer is missing in cust

# PART 2 - Exploratory analysis

#How many total sales were made?

total_sales_ans = len(sales)
print("Total sales: ", total_sales_ans)
print("")
print("")


#What is the average total of a sale?

print(sales['total'].describe())
#sales['total'].mean is a command for it
print("Average : mean = 296.75")
print("")
print("")


#Which category generated the most income?

sales_most = sales.groupby('category', as_index=False).agg(income =('total','sum')
                            ).sort_values('income',ascending=False)

print(sales_most)
print("Electronica made the most income and Oficina the lowest income")
print("")
print("")


#Which region had the highest sales volume?

#if later we havent done a merge withing customer and sales, we couldnt do this

region_sales = (sales.groupby('region',as_index=False).agg(squantity = ('quantity','sum')))
print(region_sales)
print("Sur region has the highest volume of sells")

print("")
print("")


#What is the average age of customers who bought Electronics?


# Customers who bought Electronics
electronics_customers = merge_df[merge_df["category"] == "Electrónica"]

# Average age
avg_age = electronics_customers["age"].mean()
print(f"Average age of customers who bought Electronics: {avg_age:.2f}")

print("")
print("")


#What is the total income per day (chronological order)?

daily_income = (sales.groupby('date', as_index=False).agg(income = ('total','sum')).sort_values('date', ascending= False))
print("The daily income is: ", daily_income)

print("Day 2025-02-10 was the most profitable")

print("")
print("")


#Who is the customer with the highest total purchases?

customer_purchases = (merge_df.groupby('name', as_index=False).agg(tquantity=('quantity', 'sum')).sort_values('name',ascending=False))
#top_customers = merge_df.groupby("name", as_index=False)['total'].sum().sort_values('total', ascending=False)

print(customer_purchases)
print("Luis Vega has the highest quantity of products purchased with 17")
print("")
print("")


#Part 3 — Visualizations

#Bar chart of income by category.

import matplotlib.pyplot as plt

plt.figure(figsize=(6,4))#creates a figure and sets a size

plt.bar(sales['category'],sales['total'],color='gold')

plt.title('Income by category')
plt.xlabel('Category')
plt.ylabel('Income')

for i,v in enumerate(sales['total']):
    plt.text(i,v+50, str(v), ha= 'center', fontweight = 'bold')

plt.tight_layout()
plt.show(   )


#Bar chart of income by region.

plt.figure(figsize=(8,6))#creates a figure and sets a size

plt.barh(merge_df['region'],merge_df['total'],color='gold')

plt.title('Income by region')
plt.xlabel('Income')
plt.ylabel('Region')

for i,v in enumerate(sales['total']):
    plt.text( v+50,i, str(v), va= 'center')

plt.tight_layout()
plt.show(   )


#Line chart of total income by day.

plt.figure(figsize=(10,10))#creates a figure and sets a size
plt.plot(sales['date'],sales['total'], color = 'purple', marker = 'o', linestyle = '-', linewidth =2)

plt.title('Income by day')
plt.xlabel('day')
plt.ylabel('income')

plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

#Pie chart showing % of income per category.

