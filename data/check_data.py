
import pandas as pd

# Load the marketing dataset
df = pd.read_csv("data/marketing_campaign_data.csv")

# Display the first five rows
print("FIRST FIVE ROWS")
print(df.head())

# Check the dataset size
print("\nDATASET SIZE")
print("Rows and columns:", df.shape)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Check for missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

import pandas as pd

# 1. Load the marketing dataset
df = pd.read_csv("data/marketing_campaign_data.csv")

# 2. Display the first five rows
print("\nFIRST FIVE ROWS")
print(df.head())

# 3. Check dataset size
print("\nDATASET SIZE")
print("Rows and columns:", df.shape)

# 4. Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# 5. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 6. Display basic statistical information
print("\nSUMMARY STATISTICS")
print(df.describe())

# 7. Calculate marketing performance metrics
df["CTR (%)"] = (df["clicks"] / df["impressions"]) * 100

df["Conversion Rate (%)"] = (
    df["conversions"] / df["clicks"].replace(0, pd.NA)
) * 100

df["ROI (%)"] = (
    (df["revenue"] - df["spend"]) / df["spend"].replace(0, pd.NA)
) * 100

# 8. Display calculated metrics
print("\nMARKETING PERFORMANCE METRICS")
print(df[[
    "campaign",
    "channel",
    "CTR (%)",
    "Conversion Rate (%)",
    "ROI (%)"
]].head())

# 9. Save the analysed dataset
df.to_csv("data/marketing_analysis_output.csv", index=False)

print("\nAnalysis complete!")
print("Output saved to data/marketing_analysis_output.csv")

# DAY 3: CAMPAIGN PERFORMANCE ANALYSIS

# 1. Compare campaigns by revenue
campaign_revenue = df.groupby("campaign")["revenue"].sum()
campaign_revenue = campaign_revenue.sort_values(ascending=False)

print("\nREVENUE BY CAMPAIGN")
print(campaign_revenue)

# 2. Compare channels by spending
channel_spend = df.groupby("channel")["spend"].sum()
channel_spend = channel_spend.sort_values(ascending=False)

print("\nSPENDING BY CHANNEL")
print(channel_spend)

# 3. Compare channels by revenue
channel_revenue = df.groupby("channel")["revenue"].sum()
channel_revenue = channel_revenue.sort_values(ascending=False)

print("\nREVENUE BY CHANNEL")
print(channel_revenue)

# DAY 3: FIRST REVENUE CHART

import matplotlib.pyplot as plt

campaign_revenue = df.groupby("campaign")["revenue"].sum()
campaign_revenue = campaign_revenue.sort_values(ascending=True)

plt.figure(figsize=(10, 6))
campaign_revenue.plot(kind="barh")

plt.title("Total Revenue by Marketing Campaign")
plt.xlabel("Total Revenue")
import matplotlib.ticker as ticker
plt.gca().xaxis.set_major_formatter(
    ticker.StrMethodFormatter('{x:,.0f}')
)
plt.ylabel("Campaign")
plt.tight_layout()

plt.savefig("data/revenue_by_campaign.png")
plt.show()

# 10. Compare campaign performance

print("\n--- CAMPAIGN PERFORMANCE ---")

campaign_performance = df.groupby("campaign").agg(
    total_spend=("spend", "sum"),
    total_revenue=("revenue", "sum"),
    total_clicks=("clicks", "sum"),
    total_conversions=("conversions", "sum")
).reset_index()

campaign_performance["ROI (%)"] = (
    (campaign_performance["total_revenue"] -
     campaign_performance["total_spend"])
    / campaign_performance["total_spend"] * 100
).round(2)

campaign_performance["Conversion Rate (%)"] = (
    campaign_performance["total_conversions"]
    / campaign_performance["total_clicks"] * 100
).round(2)

campaign_performance = campaign_performance.sort_values(
    "ROI (%)", ascending=False
)

print(campaign_performance.to_string(index=False))

# Save campaign performance results
campaign_performance.to_csv(
    "data/campaign_performance.csv", index=False
)

print("\nCampaign performance saved successfully!")
