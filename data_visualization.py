import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

print("All libraries imported successfully!")

# Load the Tips dataset
df = sns.load_dataset("tips")

# Display first 5 rows
print(df.head())

# Display dataset information
df.info()

# Display number of rows and columns
print(df.shape)

# Display statistical summary
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Histogram of Total Bills

plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="total_bill", bins=20, color="skyblue")

plt.title("Distribution of Restaurant Bills")
plt.xlabel("Total Bill (USD)")
plt.ylabel("Number of Bills")

plt.tight_layout()
plt.savefig("histogram.png", dpi=150)
plt.close()

print("Histogram saved successfully!")
# Takeaway:
# Most restaurant bills are concentrated between $10 and $25.

# Box Plot of Tips by Day

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="day", y="tip", color="skyblue")

plt.title("Tip Amounts Across Different Days")
plt.xlabel("Day of the Week")
plt.ylabel("Tip Amount (USD)")

plt.tight_layout()

plt.savefig("boxplot_tips_by_day.png", dpi=150)
plt.close()

print("Box plot saved successfully!")

# Bar Chart of Average Tips by Day

plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="day", y="tip", color="skyblue")

plt.title("Average Tips Across Different Days")
plt.xlabel("Day of the Week")
plt.ylabel("Average Tip (USD)")

plt.tight_layout()

plt.savefig("bar_chart_average_tips.png", dpi=150)
plt.close()

print("Bar chart saved successfully!")
# Scatter Plot of Total Bill vs Tip

plt.figure(figsize=(8, 5))

sns.scatterplot(data=df, x="total_bill", y="tip", hue="time", palette="Set2")

plt.title("Relationship Between Total Bill and Tip")
plt.xlabel("Total Bill (USD)")
plt.ylabel("Tip Amount (USD)")

plt.tight_layout()

plt.savefig("scatter_plot_bill_vs_tip.png", dpi=150)
plt.close()

print("Scatter plot saved successfully!")
# Correlation Heatmap

plt.figure(figsize=(8, 5))

correlation = df.select_dtypes(include="number").corr()

sns.heatmap(correlation, annot=True, cmap="Blues", fmt=".2f")

plt.title("Correlation Heatmap of Tips Dataset")

plt.tight_layout()

plt.savefig("correlation_heatmap.png", dpi=150)
plt.close()

print("Heatmap saved successfully!")

# Combined Data Visualization Dashboard

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Histogram
sns.histplot(data=df, x="total_bill", bins=20,
             color="skyblue", ax=axes[0, 0])
axes[0, 0].set_title("Distribution of Restaurant Bills")
axes[0, 0].set_xlabel("Total Bill (USD)")
axes[0, 0].set_ylabel("Number of Bills")

# 2. Box Plot
sns.boxplot(data=df, x="day", y="tip",
            color="skyblue", ax=axes[0, 1])
axes[0, 1].set_title("Tips Across Different Days")
axes[0, 1].set_xlabel("Day")
axes[0, 1].set_ylabel("Tip Amount (USD)")

# 3. Scatter Plot
sns.scatterplot(data=df, x="total_bill", y="tip",
                hue="time", palette="Set2", ax=axes[1, 0])
axes[1, 0].set_title("Total Bill vs Tip")
axes[1, 0].set_xlabel("Total Bill (USD)")
axes[1, 0].set_ylabel("Tip Amount (USD)")

# 4. Correlation Heatmap
sns.heatmap(correlation, annot=True, cmap="Blues",
            fmt=".2f", ax=axes[1, 1])
axes[1, 1].set_title("Correlation Heatmap")

# Dashboard formatting
plt.suptitle("Restaurant Tips - Data Visualization Dashboard",
             fontsize=16)

plt.tight_layout()

plt.savefig("tips_dashboard.png", dpi=150)
plt.close()

print("Dashboard saved successfully!")
# PROJECT OBSERVATIONS

# 1. Histogram:
# Most restaurant bills are concentrated in the lower-to-middle ranges.

# 2. Box Plot:
# Tip amounts vary across different days of the week.

# 3. Bar Chart:
# Sunday has the highest average tip.

# 4. Scatter Plot:
# Higher restaurant bills generally tend to have higher tips.

# 5. Correlation Heatmap:
# Total bill, tip, and group size show positive correlations.
# Total bill and tip have the strongest relationship.