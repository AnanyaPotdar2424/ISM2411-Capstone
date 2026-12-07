# ISM2411 Capstone Project
# Ananya Potdar
# Small-Business Loan Portfolio Analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. LOAD DATA

df = pd.read_csv("data/capstone_finance.csv")

print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())
print("Duplicate rows:", df.duplicated().sum())

# 2. CLEAN DATA

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

df = df.drop_duplicates()

df["application_date"] = pd.to_datetime(
    df["application_date"], format="mixed", errors="coerce"
)

df["industry"] = df["industry"].str.strip().str.title()

df["industry"] = df["industry"].rep lace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

df["region"] = df["region"].fillna("Unknown")

for col in ["loan_amount", "profit"]:
    df[col] = df[col].str.replace("$", "", regex=False)
    df[col] = df[col].str.replace(",", "", regex=False)
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("Cleaned shape:", df.shape)
print(df.isnull().sum())
print(df["industry"].value_counts())

df.to_csv("data/clean_data.csv", index=False)

# Check remaining data quality issues

print("\nMissing values:")
print(df.isnull().sum())

print("\nUnusual employee counts:")
print(df[df["employees"] >= 9999])

print("\nLoan statuses:")
print(df["loan_status"].value_counts())

print("\nCredit score range:")
print(df["credit_score"].min())
print(df["credit_score"].max())

# Handle unusual employee counts
df.loc[df["employees"] >= 9999, "employees"] = float("nan")

# 3. FEATURE ENGINEERING

df["default_flag"] = (df["loan_status"] == "Default").astype(int)

df["credit_category"] = pd.cut(
    df["credit_score"],
    bins=[0, 579, 669, 739, 799, 850],
    labels=["Poor", "Fair", "Good", "Very Good", "Excellent"]
)

df.to_csv("data/clean_data.csv", index=False)

print("\nCredit categories:")
print(df["credit_category"].value_counts())

print("\nOverall default rate:")
print(df["default_flag"].mean() * 100)

# 4. ANALYSIS

# Question 1: Default rate by credit score
q1 = df.groupby("credit_category", observed=True)["default_flag"].mean() * 100

# Question 2: Total profit by industry
q2 = df.groupby("industry")["profit"].sum().sort_values()

# Question 3: Interest rates and profitability by credit category
q3 = df.groupby("credit_category", observed=True).agg(
    average_interest=("interest_rate", "mean"),
    average_profit=("profit", "mean"),
    total_profit=("profit", "sum")
)

print("\nQuestion 1 Results:")
print(q1.round(2))

print("\nQuestion 2 Results:")
print(q2.round(2))

print("\nQuestion 3 Results:")
print(q3.round(2))

# 5. VISUALIZATIONS

# Chart 1
plt.figure(figsize=(9, 5))
q1.plot(kind="bar", color="steelblue")
plt.title("Default Rate by Credit Score Category")
plt.xlabel("Credit Score Category")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/question1.png")
plt.close()

# Chart 2
plt.figure(figsize=(10, 6))
q2.plot(kind="barh", color="steelblue")
plt.title("Total Profit by Industry")
plt.xlabel("Total Profit ($)")
plt.ylabel("Industry")
plt.axvline(0, color="black")
plt.tight_layout()
plt.savefig("charts/question2.png")
plt.close()

# Chart 3
fig, axes = plt.subplots(2, 1, figsize=(10, 8))

q3["average_interest"].plot(
    kind="bar", ax=axes[0], color="steelblue"
)
axes[0].set_title("Average Interest Rate by Credit Category")
axes[0].set_ylabel("Interest Rate (%)")
axes[0].tick_params(axis="x", rotation=0)

q3["average_profit"].plot(
    kind="bar", ax=axes[1], color="seagreen"
)
axes[1].set_title("Average Profit by Credit Category")
axes[1].set_ylabel("Average Profit ($)")
axes[1].tick_params(axis="x", rotation=0)
axes[1].axhline(0, color="black")

plt.tight_layout()
plt.savefig("charts/question3.png")
plt.close()

print("\nAll three charts saved successfully.")

# Display final results
print("\nQUESTION 1")
print(q1.round(2))

print("\nQUESTION 2")
print(q2.round(2))

print("\nQUESTION 3")
print(q3.round(2))

# 8. SAVE CLEAN DATA
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete.")