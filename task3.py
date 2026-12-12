import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("commerce_cleaned.csv")

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Display dataset information
print("\n--- TASK 3: VISUALIZATION CHALLENGE ---")

print("\nDataset Shape:")
print(df.shape)

print("\nAvailable Columns:")
print(df.columns.tolist())

print("\nDataset Loaded Successfully!")

# STEP 2: BAR CHART - CATEGORY-WISE SALES

category_sales = df.groupby("Category")["Total Amount"].sum()

plt.figure(figsize=(10, 6))

category_sales.plot(kind="bar")

plt.title("Category-wise Sales Revenue")
plt.xlabel("Product Category")
plt.ylabel("Total Sales Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("task3_category_bar_chart.png")
plt.show()

print("\nCategory-wise Sales:")
print(category_sales)


# STEP 3: LINE CHART - MONTHLY SALES TREND

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Total Amount"].sum()

monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales Revenue")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.5)

# Highlight highest sales month
highest_month = monthly_sales.idxmax()
highest_value = monthly_sales.max()

plt.annotate(
    f"Highest: {highest_month}",
    xy=(highest_month, highest_value)
)

plt.tight_layout()
plt.savefig("task3_monthly_line_chart.png")
plt.show()

print("\nMonthly Sales Trend:")
print(monthly_sales)
print("\nHighest Sales Month:", highest_month)

# STEP 4: PIE CHART - PAYMENT MODE DISTRIBUTION

payment_counts = df["Payment Mode"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    payment_counts,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Orders Distribution by Payment Mode")
plt.tight_layout()

plt.savefig("task3_payment_pie_chart.png")
plt.show()

print("\nPayment Mode Distribution:")
print(payment_counts)


# STEP 4: PIE CHART - PAYMENT MODE DISTRIBUTION

payment_counts = df["Payment Mode"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    payment_counts,
    labels=payment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Orders Distribution by Payment Mode")
plt.tight_layout()

plt.savefig("task3_payment_pie_chart.png")
plt.show()

print("\nPayment Mode Distribution:")
print(payment_counts)


# STEP 6: CHART FINDINGS AND INTERPRETATIONS

print("\n========== TASK 3: VISUALIZATION INSIGHTS ==========")

# Bar Chart Insight
top_category = category_sales.idxmax()
top_category_sales = category_sales.max()

print("\n1. CATEGORY-WISE SALES INSIGHT")
print(f"Top performing category: {top_category}")
print(f"Sales revenue: Rs. {top_category_sales:,.2f}")

# Line Chart Insight
highest_month = monthly_sales.idxmax()
highest_value = monthly_sales.max()

lowest_month = monthly_sales.idxmin()
lowest_value = monthly_sales.min()

print("\n2. MONTHLY SALES TREND INSIGHT")
print(f"Highest sales month: {highest_month}")
print(f"Highest revenue: Rs. {highest_value:,.2f}")
print(f"Lowest sales month: {lowest_month}")
print(f"Lowest revenue: Rs. {lowest_value:,.2f}")

# Pie Chart Insight
top_payment = payment_counts.idxmax()
top_payment_count = payment_counts.max()

print("\n3. PAYMENT MODE INSIGHT")
print(f"Most commonly used payment mode: {top_payment}")
print(f"Number of orders: {top_payment_count}")

print("\nAll visualization insights generated successfully!")


# STEP 7: SALES DASHBOARD MOCKUP

# Calculate KPIs
total_revenue = df["Total Amount"].sum()
total_orders = df["Order ID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_revenue / total_orders

# Region-wise sales
region_sales = df.groupby("City or Region")["Total Amount"].sum()

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

fig.suptitle(
    "E-COMMERCE SALES ANALYTICS DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

# KPI Cards
fig.text(0.15, 0.88, f"Revenue\nRs. {total_revenue:,.0f}",
         ha="center", fontsize=13, fontweight="bold")

fig.text(0.38, 0.88, f"Orders\n{total_orders}",
         ha="center", fontsize=13, fontweight="bold")

fig.text(0.62, 0.88, f"Units Sold\n{total_units:,.0f}",
         ha="center", fontsize=13, fontweight="bold")

fig.text(0.85, 0.88, f"Average Order Value\nRs. {average_order_value:,.2f}",
         ha="center", fontsize=13, fontweight="bold")

# Monthly Sales Trend
monthly_sales.plot(ax=axes[0, 0], marker="o")
axes[0, 0].set_title("Monthly Sales Trend")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].grid(True, alpha=0.3)

# Category Sales
category_sales.sort_values().plot(
    kind="bar", ax=axes[0, 1]
)
axes[0, 1].set_title("Category-wise Sales")
axes[0, 1].set_xlabel("Category")
axes[0, 1].set_ylabel("Revenue")
axes[0, 1].tick_params(axis="x", rotation=45)

# Region Sales
region_sales.sort_values().plot(
    kind="bar", ax=axes[1, 0]
)
axes[1, 0].set_title("Region-wise Sales")
axes[1, 0].set_xlabel("City or Region")
axes[1, 0].set_ylabel("Revenue")
axes[1, 0].tick_params(axis="x", rotation=45)

# Payment Mode Distribution
payment_counts.plot(
    kind="pie",
    ax=axes[1, 1],
    autopct="%1.1f%%"
)
axes[1, 1].set_title("Payment Mode Distribution")
axes[1, 1].set_ylabel("")

plt.tight_layout(rect=[0, 0, 1, 0.82])

plt.savefig("task3_sales_dashboard.png", dpi=300)
plt.show()

print("\nSales Dashboard Created Successfully!")

# STEP 8: SAVE FINAL TASK 3 REPORTS

# Save KPI Summary
kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Revenue",
        "Total Orders",
        "Total Units Sold",
        "Average Order Value"
    ],
    "Value": [
        total_revenue,
        total_orders,
        total_units,
        average_order_value
    ]
})

kpi_summary.to_csv("task3_kpi_summary.csv", index=False)

# Save Visualization Insights
with open("task3_visualization_insights.txt", "w") as file:

    file.write("TASK 3 - VISUALIZATION CHALLENGE\n\n")

    file.write("1. CATEGORY-WISE SALES\n")
    file.write(f"Top Category: {top_category}\n")
    file.write(f"Revenue: Rs. {top_category_sales:.2f}\n\n")

    file.write("2. MONTHLY SALES TREND\n")
    file.write(f"Highest Month: {highest_month}\n")
    file.write(f"Highest Revenue: Rs. {highest_value:.2f}\n")
    file.write(f"Lowest Month: {lowest_month}\n")
    file.write(f"Lowest Revenue: Rs. {lowest_value:.2f}\n\n")

    file.write("3. PAYMENT MODE\n")
    file.write(f"Most Used: {top_payment}\n")
    file.write(f"Number of Orders: {top_payment_count}\n\n")

    file.write("4. DASHBOARD KPIs\n")
    file.write(f"Total Revenue: Rs. {total_revenue:.2f}\n")
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Total Units: {total_units}\n")
    file.write(f"Average Order Value: Rs. {average_order_value:.2f}\n")

print("\nFinal reports saved successfully!")
print("Task 3 Visualization Challenge completed!")