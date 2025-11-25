"""
U.S. Federal Oil & Gas Production Analysis
Phase 1: Data Loading and Price Integration

Author: [Your Name]
Purpose: Load production data and integrate market price information
Dataset: U.S. Federal Oil & Gas Monthly Production (2015-2025)
"""

import pandas as pd
import pandas_datareader as pdr
import numpy as np
import warnings

warnings.filterwarnings("ignore")

print("=" * 80)
print("PHASE 1: DATA LOADING AND PRICE INTEGRATION")
print("=" * 80)

# ========================================
# STEP 1: LOAD KAGGLE PRODUCTION DATA
# ========================================
print("\n[1/9] Loading production data from Kaggle...")

try:
    df_kaggle = pd.read_csv("production.csv")
    print(f"    Success: Loaded {len(df_kaggle):,} records")
except FileNotFoundError:
    print(
        "    Error: production.csv not found. Please ensure file is in working directory."
    )
    raise

# Convert date strings to datetime objects for time series analysis
df_kaggle["Production Date"] = pd.to_datetime(df_kaggle["Production Date"])

print(
    f"    Date range: {df_kaggle['Production Date'].min().strftime('%Y-%m-%d')} to {df_kaggle['Production Date'].max().strftime('%Y-%m-%d')}"
)
print(f"    Columns: {df_kaggle.shape[1]}")
print(f"    Unique commodities: {df_kaggle['Commodity'].nunique()}")

# Display basic structure
print("\n    Dataset structure:")
print(df_kaggle.head(2).to_string())

# ========================================
# STEP 2: FETCH MARKET PRICE DATA
# ========================================
print("\n[2/9] Fetching market price data from Federal Reserve Economic Data (FRED)...")

try:
    # WTI Crude Oil Spot Price (dollars per barrel)
    df_oil_price = pdr.get_data_fred("DCOILWTICO", start="2015-01-01")
    print(f"    Oil (WTI): {len(df_oil_price):,} daily observations")

    # Henry Hub Natural Gas Spot Price (dollars per million BTU)
    df_gas_price = pdr.get_data_fred("DHHNGSP", start="2015-01-01")
    print(f"    Gas (Henry Hub): {len(df_gas_price):,} daily observations")

except Exception as e:
    print(f"    Error fetching price data: {e}")
    print("    Note: Requires internet connection and pandas_datareader library")
    raise

# ========================================
# STEP 3: RESAMPLE TO MONTHLY FREQUENCY
# ========================================
print("\n[3/9] Resampling daily prices to monthly averages...")

# Aggregate daily prices to monthly mean (Month Start alignment)
oil_monthly = df_oil_price.resample("MS").median()
gas_monthly = df_gas_price.resample("MS").median()

# Rename columns for clarity
oil_monthly.columns = ["Oil_Price_USD_per_bbl"]
gas_monthly.columns = ["Gas_Price_USD_per_MMBtu"]

print(f"    Oil price: {len(oil_monthly)} monthly observations")
print(f"    Gas price: {len(gas_monthly)} monthly observations")
print(
    f"    Price data range: {oil_monthly.index.min().strftime('%Y-%m')} to {oil_monthly.index.max().strftime('%Y-%m')}"
)

# ========================================
# STEP 4: MERGE PRICES WITH PRODUCTION DATA
# ========================================
print("\n[4/9] Merging price data with production records...")

# Left join: Keep all production records, match prices where available
df_final = pd.merge(
    df_kaggle, oil_monthly, left_on="Production Date", right_index=True, how="left"
)

df_final = pd.merge(
    df_final, gas_monthly, left_on="Production Date", right_index=True, how="left"
)

print(f"    Merged dataset: {df_final.shape[0]:,} rows x {df_final.shape[1]} columns")

# ========================================
# STEP 5: ASSIGN COMMODITY-SPECIFIC PRICES
# ========================================
print("\n[5/9] Creating commodity-specific price mapping...")


def assign_relevant_price(row):
    """
    Maps the appropriate market price to each production record.
    Oil production records receive WTI crude prices.
    Gas production records receive Henry Hub natural gas prices.
    """
    commodity = str(row["Commodity"]).lower()

    if "oil" in commodity:
        return row["Oil_Price_USD_per_bbl"]
    elif "gas" in commodity:
        return row["Gas_Price_USD_per_MMBtu"]
    else:
        return None


df_final["Relevant_Price"] = df_final.apply(assign_relevant_price, axis=1)
print("    Created 'Relevant_Price' column with commodity-specific pricing")

# ========================================
# STEP 6: INITIAL DATA QUALITY ASSESSMENT
# ========================================
print("\n[6/9] Conducting initial data quality assessment...")

# Check missing values in key columns
missing_summary = df_final.isnull().sum()
print("\n    Missing values by column:")
for col in df_final.columns:
    missing_count = missing_summary[col]
    if missing_count > 0:
        missing_pct = (missing_count / len(df_final)) * 100
        print(f"      {col}: {missing_count:,} ({missing_pct:.2f}%)")

# Validate price assignment by commodity
print("\n    Price coverage by commodity:")
for commodity in df_final["Commodity"].unique():
    commodity_data = df_final[df_final["Commodity"] == commodity]
    total = len(commodity_data)
    with_price = commodity_data["Relevant_Price"].notna().sum()
    coverage = (with_price / total) * 100
    print(
        f"      {commodity}: {with_price:,}/{total:,} records ({coverage:.1f}% coverage)"
    )

# ========================================
# STEP 7: PRICE SUMMARY STATISTICS
# ========================================
print("\n[7/9] Price summary statistics by commodity...")

for commodity in df_final["Commodity"].unique():
    subset = df_final[df_final["Commodity"] == commodity]

    if "Oil" in commodity:
        price_col = "Oil_Price_USD_per_bbl"
        unit = "$/bbl"
    else:
        price_col = "Gas_Price_USD_per_MMBtu"
        unit = "$/MMBtu"

    prices = subset[price_col].dropna()

    print(f"\n    {commodity} ({unit}):")
    print(f"      Count: {len(subset):,} production records")
    print(f"      Min: ${prices.min():.2f}")
    print(f"      Mean: ${prices.mean():.2f}")
    print(f"      Median: ${prices.median():.2f}")
    print(f"      Max: ${prices.max():.2f}")
    print(f"      Std Dev: ${prices.std():.2f}")

# ========================================
# STEP 8: SAMPLE DATA VERIFICATION
# ========================================
print("\n[8/9] Sample data verification...")

print("\n    Oil production sample (first 3 records):")
oil_cols = [
    "Production Date",
    "Commodity",
    "Volume",
    "Oil_Price_USD_per_bbl",
    "Relevant_Price",
]
oil_sample = df_final[df_final["Commodity"].str.contains("Oil", case=False, na=False)][
    oil_cols
].head(3)
print(oil_sample.to_string(index=False))

print("\n    Gas production sample (first 3 records):")
gas_cols = [
    "Production Date",
    "Commodity",
    "Volume",
    "Gas_Price_USD_per_MMBtu",
    "Relevant_Price",
]
gas_sample = df_final[df_final["Commodity"].str.contains("Gas", case=False, na=False)][
    gas_cols
].head(3)
print(gas_sample.to_string(index=False))

# ========================================
# STEP 9: SAVE INTERMEDIATE OUTPUT
# ========================================
print("\n[9/9] Saving merged dataset...")

output_filename = "production_with_prices.csv"
df_final.to_csv(output_filename, index=False)
print(f"    Saved to: {output_filename}")
print(f"    File size: {df_final.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

print("\n" + "=" * 80)
print("PHASE 1 PART 1 COMPLETE: Data loaded and prices integrated")
print("=" * 80)
print(f"\nNext step: Review output above, then proceed to data cleaning")
print(f"Key items to verify:")
print(f"  - Price coverage is adequate (should be near 100%)")
print(f"  - No unexpected missing values in critical columns")
print(f"  - Price ranges appear reasonable for 2015-2025 timeframe")


# ---------------------------------------------------------------------------------------------

"""
U.S. Federal Oil & Gas Production Analysis
Phase 1 Part 2: Data Cleaning and Standardization

Purpose: Clean and standardize production data for analysis
"""

import pandas as pd
import numpy as np

print("=" * 80)
print("PHASE 1 PART 2: DATA CLEANING AND STANDARDIZATION")
print("=" * 80)

# ========================================
# STEP 1: LOAD MERGED DATASET
# ========================================
print("\n[1/8] Loading merged dataset...")

df = pd.read_csv("production_with_prices.csv")
df["Production Date"] = pd.to_datetime(df["Production Date"])

print(f"    Loaded: {len(df):,} records")
print(f"    Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

# ========================================
# STEP 2: HANDLE MISSING GEOGRAPHIC DATA
# ========================================
print("\n[2/8] Handling missing geographic identifiers...")

# Count records before cleaning
state_missing_before = df["State"].isna().sum()
offshore_missing_before = df["Offshore Region"].isna().sum()

# Logic: If Land Category is Offshore, geographic fields should be blank
# Fill State/County/FIPS with 'Offshore' for offshore records
offshore_mask = df["Land Category"] == "Offshore"
df.loc[offshore_mask & df["State"].isna(), "State"] = "Offshore"
df.loc[offshore_mask & df["County"].isna(), "County"] = "Offshore"
df.loc[offshore_mask & df["FIPS Code"].isna(), "FIPS Code"] = "Offshore"

# Fill Offshore Region with 'Onshore' for onshore records
onshore_mask = df["Land Category"] == "Onshore"
df.loc[onshore_mask & df["Offshore Region"].isna(), "Offshore Region"] = "Onshore"

print(f"    State/County/FIPS filled: {state_missing_before:,} offshore records")
print(f"    Offshore Region filled: {offshore_missing_before:,} onshore records")

# Verify remaining missing values
remaining_state = df["State"].isna().sum()
remaining_offshore = df["Offshore Region"].isna().sum()

if remaining_state > 0 or remaining_offshore > 0:
    print(
        f"    WARNING: {remaining_state:,} State and {remaining_offshore:,} Offshore Region still missing"
    )
    print("    These may indicate data quality issues - flagging for review")
    df["Geographic_Data_Issue"] = (df["State"].isna()) | (df["Offshore Region"].isna())
else:
    print("    SUCCESS: All geographic fields populated")
    df["Geographic_Data_Issue"] = False

# ========================================
# STEP 3: CLEAN AND CONVERT VOLUME DATA
# ========================================
print("\n[3/8] Converting volume from string to numeric...")

# Check current data type
print(f"    Current Volume dtype: {df['Volume'].dtype}")

# Remove commas and convert to numeric
# Handle any non-numeric values gracefully
df["Volume_Original"] = df["Volume"].astype(str)
df["Volume"] = df["Volume"].astype(str).str.replace(",", "")
df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce")

# Check for conversion issues
conversion_failures = df["Volume"].isna().sum()
if conversion_failures > 0:
    print(f"    WARNING: {conversion_failures:,} records failed numeric conversion")
    failed_records = df[df["Volume"].isna()]["Volume_Original"].unique()
    print(f"    Sample failed values: {failed_records[:5]}")
else:
    print(f"    SUCCESS: All {len(df):,} volumes converted to numeric")

print(f"    New Volume dtype: {df['Volume'].dtype}")
print(f"    Volume range: {df['Volume'].min():,.0f} to {df['Volume'].max():,.0f}")

# ========================================
# STEP 4: INVESTIGATE ZERO AND NEGATIVE VOLUMES
# ========================================
print("\n[4/8] Analyzing volume data quality...")

# Count zero and negative volumes
zero_volumes = (df["Volume"] == 0).sum()
negative_volumes = (df["Volume"] < 0).sum()
total_records = len(df)

print(f"    Zero volumes: {zero_volumes:,} ({zero_volumes/total_records*100:.2f}%)")
print(
    f"    Negative volumes: {negative_volumes:,} ({negative_volumes/total_records*100:.2f}%)"
)
print(
    f"    Positive volumes: {(df['Volume'] > 0).sum():,} ({(df['Volume'] > 0).sum()/total_records*100:.2f}%)"
)

# Flag problematic volumes
df["Volume_Issue"] = (df["Volume"] <= 0) | (df["Volume"].isna())

# Analyze zero volumes by disposition code
if zero_volumes > 0:
    print("\n    Zero volume breakdown by disposition:")
    zero_disposition = (
        df[df["Volume"] == 0]["Disposition Description"].value_counts().head(5)
    )
    for desc, count in zero_disposition.items():
        print(f"      {desc}: {count:,}")

# Statistics on valid volumes only
valid_volumes = df[df["Volume"] > 0]["Volume"]
print(f"\n    Valid volume statistics (excluding zeros/negatives):")
print(f"      Count: {len(valid_volumes):,}")
print(f"      Min: {valid_volumes.min():,.0f}")
print(f"      Mean: {valid_volumes.mean():,.0f}")
print(f"      Median: {valid_volumes.median():,.0f}")
print(f"      Max: {valid_volumes.max():,.0f}")

# ========================================
# STEP 5: STANDARDIZE CATEGORICAL VARIABLES
# ========================================
print("\n[5/8] Standardizing categorical variables...")

# Trim whitespace from all string columns
string_columns = df.select_dtypes(include=["object"]).columns
for col in string_columns:
    df[col] = df[col].astype(str).str.strip()

print(f"    Trimmed whitespace from {len(string_columns)} text columns")

# Standardize commodity labels
print("\n    Commodity standardization:")
print(f"      Before: {df['Commodity'].unique()}")
df["Commodity"] = df["Commodity"].str.title()
print(f"      After: {df['Commodity'].unique()}")

# Check for inconsistencies in Land Class
print(f"\n    Land Class values: {df['Land Class'].unique()}")
print(f"    Land Category values: {df['Land Category'].unique()}")

# Count unique disposition codes
unique_dispositions = df["Disposition Description"].nunique()
print(f"\n    Unique disposition types: {unique_dispositions}")
print("    Top 5 disposition codes:")
top_dispositions = df["Disposition Description"].value_counts().head(5)
for desc, count in top_dispositions.items():
    pct = (count / len(df)) * 100
    print(f"      {desc}: {count:,} ({pct:.1f}%)")

# ========================================
# STEP 6: CREATE DATA QUALITY FLAGS
# ========================================
print("\n[6/8] Creating comprehensive data quality flags...")

# Create master quality flag
df["Data_Quality_Flag"] = "Clean"

# Flag various issues
df.loc[df["Volume_Issue"], "Data_Quality_Flag"] = "Volume Issue"
df.loc[df["Geographic_Data_Issue"], "Data_Quality_Flag"] = "Geographic Issue"
df.loc[df["Relevant_Price"].isna(), "Data_Quality_Flag"] = "Missing Price"

# Summary of data quality
quality_summary = df["Data_Quality_Flag"].value_counts()
print("\n    Data quality summary:")
for flag, count in quality_summary.items():
    pct = (count / len(df)) * 100
    print(f"      {flag}: {count:,} ({pct:.2f}%)")

# ========================================
# STEP 7: VALIDATE DATA COMPLETENESS
# ========================================
print("\n[7/8] Final data completeness validation...")

# Check remaining missing values in critical columns
critical_columns = [
    "Production Date",
    "Land Class",
    "Land Category",
    "Commodity",
    "Volume",
    "Relevant_Price",
]

print("\n    Critical column completeness:")
for col in critical_columns:
    missing = df[col].isna().sum()
    complete = len(df) - missing
    pct_complete = (complete / len(df)) * 100
    status = "OK" if pct_complete == 100 else "CHECK"
    print(f"      {col}: {complete:,}/{len(df):,} ({pct_complete:.2f}%) [{status}]")

# Date range confirmation
print(
    f"\n    Date range: {df['Production Date'].min().strftime('%Y-%m-%d')} to {df['Production Date'].max().strftime('%Y-%m-%d')}"
)
print(f"    Unique months: {df['Production Date'].nunique()}")

# Expected months calculation
expected_months = (
    df["Production Date"].max().year - df["Production Date"].min().year
) * 12
expected_months += (
    df["Production Date"].max().month - df["Production Date"].min().month
) + 1
print(f"    Expected months: {expected_months}")

# ========================================
# STEP 8: SAVE CLEANED DATASET
# ========================================
print("\n[8/8] Saving cleaned dataset...")

# Create clean version (excluding flagged records) and full version
df_clean = df[df["Data_Quality_Flag"] == "Clean"].copy()

# Save both versions
output_full = "production_cleaned_full.csv"
output_clean = "production_cleaned.csv"

df.to_csv(output_full, index=False)
df_clean.to_csv(output_clean, index=False)

print(f"    Full dataset saved to: {output_full}")
print(f"      Records: {len(df):,}")
print(f"      Size: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

print(f"\n    Clean dataset saved to: {output_clean}")
print(f"      Records: {len(df_clean):,}")
print(f"      Size: {df_clean.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
print(
    f"      Records removed: {len(df) - len(df_clean):,} ({(len(df) - len(df_clean))/len(df)*100:.2f}%)"
)

print("\n" + "=" * 80)
print("PHASE 1 PART 2 COMPLETE: Data cleaned and standardized")
print("=" * 80)
print("\nCleaned dataset ready for exploratory analysis")
print("Key improvements:")
print("  - Geographic fields populated (Offshore/Onshore labels)")
print("  - Volume converted to numeric format")
print("  - Quality flags created for problematic records")
print("  - Two versions saved: full (with flags) and clean (flagged records removed)")


# ----------------------------------------------------------------------------------------------------------\
"""
U.S. Federal Oil & Gas Production Analysis
Phase 1 Part 3: Dataset Preparation and Segmentation

Purpose: Understand disposition patterns and create appropriate analysis datasets
"""

import pandas as pd
import numpy as np

print("=" * 80)
print("PHASE 1 PART 3: DATASET PREPARATION & SEGMENTATION")
print("=" * 80)

# ========================================
# STEP 1: LOAD CLEANED FULL DATASET
# ========================================
print("\n[1/5] Loading full cleaned dataset...")

df_full = pd.read_csv("production_cleaned_full.csv")
df_full["Production Date"] = pd.to_datetime(df_full["Production Date"])

print(f"    Total records: {len(df_full):,}")
print(f"    Columns: {df_full.shape[1]}")
print(
    f"    Date range: {df_full['Production Date'].min().strftime('%Y-%m-%d')} to {df_full['Production Date'].max().strftime('%Y-%m-%d')}"
)

# ========================================
# STEP 2: DISPOSITION ANALYSIS
# ========================================
print("\n[2/5] Analyzing all disposition types...")

print("\n    All disposition descriptions (count and percentage):")
disposition_counts = df_full["Disposition Description"].value_counts()
for desc, count in disposition_counts.head(15).items():
    pct = (count / len(df_full)) * 100
    print(f"      {desc}: {count:,} ({pct:.2f}%)")

print(
    f"\n    Total unique dispositions: {df_full['Disposition Description'].nunique()}"
)


# Create disposition category mapping
def categorize_disposition(description):
    """
    Categorizes disposition descriptions into business-relevant groups.
    """
    desc_lower = str(description).lower()

    if "sales" in desc_lower:
        return "Sales"
    elif "inventory" in desc_lower or "storage" in desc_lower:
        return "Inventory"
    elif "water" in desc_lower:
        return "Water Operations"
    elif "used on" in desc_lower or "fuel" in desc_lower:
        return "Operational Use"
    elif "flared" in desc_lower or "vented" in desc_lower:
        return "Flaring/Venting"
    elif "not measured" in desc_lower:
        return "Not Measured"
    elif "transferred" in desc_lower:
        return "Transfers"
    else:
        return "Other"


df_full["Disposition_Category"] = df_full["Disposition Description"].apply(
    categorize_disposition
)

print("\n    Disposition by category:")
for category in sorted(df_full["Disposition_Category"].unique()):
    cat_data = df_full[df_full["Disposition_Category"] == category]
    count = len(cat_data)
    pct = (count / len(df_full)) * 100
    total_vol = cat_data["Volume"].sum()

    print(f"\n      {category}:")
    print(f"        Records: {count:,} ({pct:.2f}%)")
    print(f"        Total volume: {total_vol:,.0f}")
    print(
        f"        Volume range: {cat_data['Volume'].min():,.0f} to {cat_data['Volume'].max():,.0f}"
    )

# ========================================
# STEP 3: CREATE ANALYSIS DATASETS
# ========================================
print("\n[3/5] Creating segmented datasets for analysis...")

# Dataset A: Sales Only (for price-production analysis)
sales_mask = (df_full["Disposition_Category"] == "Sales") & (df_full["Volume"] > 0)
df_sales = df_full[sales_mask].copy()

print(f"\n    Dataset A - Sales Analysis:")
print(
    f"      Records: {len(df_sales):,} ({len(df_sales)/len(df_full)*100:.2f}% of full data)"
)
print(f"      Purpose: Price-production analysis, revenue forecasting")

# Check commodity split
for commodity in df_sales["Commodity"].unique():
    comm_count = (df_sales["Commodity"] == commodity).sum()
    print(f"      {commodity}: {comm_count:,} records")

# Dataset B: Operational (all positive volumes, all dispositions)
operations_mask = df_full["Volume"] > 0
df_operations = df_full[operations_mask].copy()

print(f"\n    Dataset B - Operational Analysis:")
print(
    f"      Records: {len(df_operations):,} ({len(df_operations)/len(df_full)*100:.2f}% of full data)"
)
print(f"      Purpose: Field operations, disposition patterns, compliance")

# Show operational breakdown
print("\n      Operational records by category:")
op_categories = df_operations["Disposition_Category"].value_counts()
for cat, count in op_categories.items():
    pct = (count / len(df_operations)) * 100
    print(f"        {cat}: {count:,} ({pct:.2f}%)")

# Dataset C: Complete (for comprehensive analysis if needed)
df_complete = df_full.copy()

print(f"\n    Dataset C - Complete:")
print(f"      Records: {len(df_complete):,}")
print(f"      Purpose: Full transparency, includes zeros and negatives")

# ========================================
# STEP 4: DATA QUALITY SUMMARY BY DATASET
# ========================================
print("\n[4/5] Data quality summary by dataset...")

datasets = {"Sales": df_sales, "Operational": df_operations, "Complete": df_complete}

for name, df in datasets.items():
    print(f"\n    {name} Dataset Quality Check:")

    # Missing values in critical columns
    missing_state = df["State"].isna().sum()
    missing_price = df["Relevant_Price"].isna().sum()

    if missing_state > 0 or missing_price > 0:
        print(f"      Missing State: {missing_state:,}")
        print(f"      Missing Price: {missing_price:,}")
    else:
        print(f"      All critical fields complete")

    # Volume statistics
    print(f"      Volume stats:")
    print(f"        Min: {df['Volume'].min():,.0f}")
    print(f"        Median: {df['Volume'].median():,.0f}")
    print(f"        Mean: {df['Volume'].mean():,.0f}")
    print(f"        Max: {df['Volume'].max():,.0f}")

    # Date coverage
    unique_months = df["Production Date"].nunique()
    print(f"      Temporal coverage: {unique_months} unique months")

# ========================================
# STEP 5: SAVE SEGMENTED DATASETS
# ========================================
print("\n[5/5] Saving segmented datasets...")

# Save all three versions
output_files = {
    "production_sales.csv": df_sales,
    "production_operational.csv": df_operations,
    "production_complete.csv": df_complete,
}

for filename, dataframe in output_files.items():
    dataframe.to_csv(filename, index=False)
    size_mb = dataframe.memory_usage(deep=True).sum() / 1024**2
    print(f"\n    {filename}")
    print(f"      Records: {len(dataframe):,}")
    print(f"      Columns: {dataframe.shape[1]}")
    print(f"      Size: {size_mb:.2f} MB")

# Create dataset comparison summary
summary_data = {
    "Dataset": ["Sales", "Operational", "Complete"],
    "Records": [len(df_sales), len(df_operations), len(df_complete)],
    "Oil_Records": [
        (df_sales["Commodity"].str.contains("Oil")).sum(),
        (df_operations["Commodity"].str.contains("Oil")).sum(),
        (df_complete["Commodity"].str.contains("Oil")).sum(),
    ],
    "Gas_Records": [
        (df_sales["Commodity"].str.contains("Gas")).sum(),
        (df_operations["Commodity"].str.contains("Gas")).sum(),
        (df_complete["Commodity"].str.contains("Gas")).sum(),
    ],
    "Use_Case": [
        "Price-production analysis, revenue forecasting",
        "Field operations, disposition patterns",
        "Comprehensive analysis with all records",
    ],
}

df_summary = pd.DataFrame(summary_data)
df_summary.to_csv("dataset_comparison.csv", index=False)
print(f"\n    dataset_comparison.csv (reference guide)")

print("\n" + "=" * 80)
print("PHASE 1 PART 3 COMPLETE: Datasets prepared and segmented")
print("=" * 80)
print("\nThree datasets created:")
print("  1. production_sales.csv - Sales only (primary for Baker Hughes analysis)")
print("  2. production_operational.csv - All positive volumes (operational insights)")
print("  3. production_complete.csv - Full dataset (transparency)")
print("\nNext: PHASE 1 PART 4 - Feature Engineering")

# ------------------------------------------------------------------------------------------------------------------------
"""
U.S. Federal Oil & Gas Production Analysis
Phase 1 Part 4: Feature Engineering

Purpose: Create temporal, price, and production features for advanced analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime

print("=" * 80)
print("PHASE 1 PART 4: FEATURE ENGINEERING")
print("=" * 80)

# ========================================
# STEP 1: LOAD PRIMARY DATASETS
# ========================================
print("\n[1/7] Loading datasets for feature engineering...")

df_sales = pd.read_csv("production_sales.csv")
df_sales["Production Date"] = pd.to_datetime(df_sales["Production Date"])

df_operational = pd.read_csv("production_operational.csv")
df_operational["Production Date"] = pd.to_datetime(df_operational["Production Date"])

print(f"    Sales dataset: {len(df_sales):,} records")
print(f"    Operational dataset: {len(df_operational):,} records")

# ========================================
# STEP 2: TEMPORAL FEATURES
# ========================================
print("\n[2/7] Creating temporal features...")


def add_temporal_features(df):
    """
    Adds comprehensive time-based features for temporal analysis.
    """
    # Basic temporal components
    df["Year"] = df["Production Date"].dt.year
    df["Month"] = df["Production Date"].dt.month
    df["Quarter"] = df["Production Date"].dt.quarter
    df["Month_Name"] = df["Production Date"].dt.month_name()

    # Year-Month for easy aggregation
    df["Year_Month"] = df["Production Date"].dt.to_period("M").astype(str)

    # Days in month (for potential volume normalization)
    df["Days_in_Month"] = df["Production Date"].dt.days_in_month

    # Elapsed time metrics (for trend analysis)
    min_date = df["Production Date"].min()
    df["Months_Since_Start"] = (df["Production Date"].dt.year - min_date.year) * 12 + (
        df["Production Date"].dt.month - min_date.month
    )

    return df


df_sales = add_temporal_features(df_sales)
df_operational = add_temporal_features(df_operational)

print("    Created features:")
print("      - Year, Month, Quarter, Month_Name")
print("      - Year_Month (for grouping)")
print("      - Days_in_Month (for normalization)")
print("      - Months_Since_Start (for trend modeling)")

# Verify temporal coverage
print(f"\n    Temporal range:")
print(f"      Sales: {df_sales['Year'].min()}-{df_sales['Year'].max()}")
print(f"      Unique months: {df_sales['Year_Month'].nunique()}")

# ========================================
# STEP 3: PRICE FEATURES (LAGGED)
# ========================================
print("\n[3/7] Creating lagged price features...")


def add_lagged_price_features(df):
    """
    Creates lagged price features to capture delayed production responses.
    Oil/gas production decisions are based on past prices due to planning cycles.
    """
    # Sort by commodity and date to ensure proper lagging
    df = df.sort_values(["Commodity", "Production Date"])

    # Create price lags by commodity (production responds to historical prices)
    for lag_months in [1, 3, 6, 12]:
        col_name = f"Price_Lag_{lag_months}M"
        df[col_name] = df.groupby("Commodity")["Relevant_Price"].shift(lag_months)

    # Price moving averages (smoothed price signals)
    for window in [3, 6, 12]:
        col_name = f"Price_MA_{window}M"
        df[col_name] = df.groupby("Commodity")["Relevant_Price"].transform(
            lambda x: x.rolling(window=window, min_periods=1).mean()
        )

    # Price volatility (rolling standard deviation)
    df["Price_Volatility_6M"] = df.groupby("Commodity")["Relevant_Price"].transform(
        lambda x: x.rolling(window=6, min_periods=1).std()
    )

    # Price momentum (rate of change)
    df["Price_Change_3M"] = df.groupby("Commodity")["Relevant_Price"].transform(
        lambda x: x.pct_change(periods=3)
    )

    return df


df_sales = add_lagged_price_features(df_sales)
df_operational = add_lagged_price_features(df_operational)

print("    Created features:")
print("      - Price lags: 1M, 3M, 6M, 12M (production responds to past prices)")
print("      - Price moving averages: 3M, 6M, 12M (trend indicators)")
print("      - Price volatility: 6M rolling std (market uncertainty)")
print("      - Price momentum: 3M rate of change (price direction)")

# Show sample of price features
print("\n    Sample price features (first oil record with complete data):")
sample_cols = [
    "Production Date",
    "Commodity",
    "Relevant_Price",
    "Price_Lag_6M",
    "Price_MA_6M",
]
sample_row = (
    df_sales[df_sales["Commodity"].str.contains("Oil")]
    .dropna(subset=["Price_Lag_6M"])
    .head(1)
)
if len(sample_row) > 0:
    for col in sample_cols:
        print(f"      {col}: {sample_row[col].values[0]}")

# ========================================
# STEP 4: PRODUCTION VALUE & METRICS
# ========================================
print("\n[4/7] Creating production value and efficiency metrics...")


def add_production_metrics(df):
    """
    Calculates production value and derived efficiency metrics.
    """
    # Gross production value
    df["Production_Value_USD"] = df["Volume"] * df["Relevant_Price"]

    # Volume per day (normalized by month length)
    df["Volume_Per_Day"] = df["Volume"] / df["Days_in_Month"]

    # Value per day
    df["Value_Per_Day_USD"] = df["Production_Value_USD"] / df["Days_in_Month"]

    # Log transform volume (for modeling - handles wide range)
    df["Log_Volume"] = np.log1p(df["Volume"])

    return df


df_sales = add_production_metrics(df_sales)
df_operational = add_production_metrics(df_operational)

print("    Created features:")
print("      - Production_Value_USD (Volume × Price)")
print("      - Volume_Per_Day (normalized by month length)")
print("      - Value_Per_Day_USD (daily revenue estimate)")
print("      - Log_Volume (for statistical modeling)")

# Summary statistics
total_value = df_sales["Production_Value_USD"].sum()
print(f"\n    Total production value (2015-2025): ${total_value:,.0f}")
print(
    f"    Mean monthly value per record: ${df_sales['Production_Value_USD'].mean():,.0f}"
)

# ========================================
# STEP 5: AGGREGATED PRODUCTION FEATURES
# ========================================
print("\n[5/7] Creating aggregated production features...")

# Monthly totals by commodity (for market-level analysis)
monthly_totals = (
    df_sales.groupby(["Production Date", "Commodity"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum", "Relevant_Price": "first"})
    .reset_index()
)

monthly_totals.columns = [
    "Production Date",
    "Commodity",
    "Total_Monthly_Volume",
    "Total_Monthly_Value",
    "Price",
]

# Add year-over-year growth
monthly_totals = monthly_totals.sort_values(["Commodity", "Production Date"])
monthly_totals["Volume_YoY_Growth"] = monthly_totals.groupby("Commodity")[
    "Total_Monthly_Volume"
].pct_change(periods=12)
monthly_totals["Value_YoY_Growth"] = monthly_totals.groupby("Commodity")[
    "Total_Monthly_Value"
].pct_change(periods=12)

# Merge back to main dataset
df_sales = df_sales.merge(
    monthly_totals[
        ["Production Date", "Commodity", "Total_Monthly_Volume", "Volume_YoY_Growth"]
    ],
    on=["Production Date", "Commodity"],
    how="left",
)

print("    Created features:")
print("      - Total_Monthly_Volume (aggregate by month/commodity)")
print("      - Volume_YoY_Growth (year-over-year % change)")

# Show recent YoY growth
recent_growth = monthly_totals[monthly_totals["Production Date"] >= "2024-01-01"]
print("\n    Recent YoY volume growth (2024 onwards):")
for commodity in recent_growth["Commodity"].unique():
    comm_data = recent_growth[recent_growth["Commodity"] == commodity]
    avg_growth = comm_data["Volume_YoY_Growth"].mean() * 100
    if pd.notna(avg_growth):
        print(f"      {commodity}: {avg_growth:.2f}% average growth")

# ========================================
# STEP 6: GEOGRAPHIC AGGREGATION FEATURES
# ========================================
print("\n[6/7] Creating geographic aggregation features...")

# Regional production share (what % of total federal production is this region?)
regional_totals = (
    df_sales.groupby(["Production Date", "Commodity", "State"])
    .agg({"Volume": "sum"})
    .reset_index()
)

monthly_commodity_totals = (
    df_sales.groupby(["Production Date", "Commodity"])
    .agg({"Volume": "sum"})
    .reset_index()
)
monthly_commodity_totals.columns = ["Production Date", "Commodity", "National_Volume"]

regional_totals = regional_totals.merge(
    monthly_commodity_totals, on=["Production Date", "Commodity"], how="left"
)

regional_totals["Regional_Production_Share"] = (
    regional_totals["Volume"] / regional_totals["National_Volume"]
)

# Merge back
df_sales = df_sales.merge(
    regional_totals[
        ["Production Date", "Commodity", "State", "Regional_Production_Share"]
    ],
    on=["Production Date", "Commodity", "State"],
    how="left",
)

print("    Created features:")
print("      - Regional_Production_Share (state % of total federal production)")

# Top producing states
print("\n    Top 5 producing states by total volume:")
state_totals = (
    df_sales.groupby("State")["Volume"].sum().sort_values(ascending=False).head(5)
)
for state, volume in state_totals.items():
    print(f"      {state}: {volume:,.0f}")

# ========================================
# STEP 7: SAVE FEATURE-ENGINEERED DATASETS
# ========================================
print("\n[7/7] Saving feature-engineered datasets...")

# Save both datasets with all features
output_sales = "production_sales_features.csv"
output_operational = "production_operational_features.csv"

df_sales.to_csv(output_sales, index=False)
df_operational.to_csv(output_operational, index=False)

print(f"\n    {output_sales}")
print(f"      Records: {len(df_sales):,}")
print(f"      Columns: {df_sales.shape[1]} (added {df_sales.shape[1] - 19} features)")
print(f"      Size: {df_sales.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

print(f"\n    {output_operational}")
print(f"      Records: {len(df_operational):,}")
print(
    f"      Columns: {df_operational.shape[1]} (added {df_operational.shape[1] - 19} features)"
)
print(f"      Size: {df_operational.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

# Create feature dictionary for reference
feature_info = {
    "Feature_Category": [
        "Temporal",
        "Temporal",
        "Temporal",
        "Temporal",
        "Temporal",
        "Temporal",
        "Temporal",
        "Price_Lagged",
        "Price_Lagged",
        "Price_Lagged",
        "Price_Lagged",
        "Price_Trend",
        "Price_Trend",
        "Price_Trend",
        "Price_Volatility",
        "Price_Momentum",
        "Production_Value",
        "Production_Value",
        "Production_Value",
        "Production_Transform",
        "Aggregate",
        "Growth",
        "Geographic",
    ],
    "Feature_Name": [
        "Year",
        "Month",
        "Quarter",
        "Month_Name",
        "Year_Month",
        "Days_in_Month",
        "Months_Since_Start",
        "Price_Lag_1M",
        "Price_Lag_3M",
        "Price_Lag_6M",
        "Price_Lag_12M",
        "Price_MA_3M",
        "Price_MA_6M",
        "Price_MA_12M",
        "Price_Volatility_6M",
        "Price_Change_3M",
        "Production_Value_USD",
        "Volume_Per_Day",
        "Value_Per_Day_USD",
        "Log_Volume",
        "Total_Monthly_Volume",
        "Volume_YoY_Growth",
        "Regional_Production_Share",
    ],
    "Use_Case": [
        "Seasonality, trend analysis",
        "Seasonality",
        "Quarterly reporting",
        "Visualization",
        "Grouping/aggregation",
        "Volume normalization",
        "Time series modeling",
        "Short-term price impact",
        "Quarterly planning response",
        "Semi-annual response",
        "Annual planning cycle",
        "Short-term trend",
        "Medium-term trend",
        "Long-term trend",
        "Market uncertainty",
        "Price direction indicator",
        "Revenue calculation",
        "Daily production rate",
        "Daily revenue",
        "Statistical modeling",
        "Market share analysis",
        "Growth rate tracking",
        "Geographic distribution",
    ],
}

df_feature_guide = pd.DataFrame(feature_info)
df_feature_guide.to_csv("feature_engineering_guide.csv", index=False)
print(f"\n    feature_engineering_guide.csv (reference documentation)")

print("\n" + "=" * 80)
print("PHASE 1 COMPLETE: DATA PREPARATION & FEATURE ENGINEERING FINISHED")
print("=" * 80)
print("\nFinal datasets ready for analysis:")
print("  1. production_sales_features.csv - Sales with all engineered features")
print("  2. production_operational_features.csv - Operations with features")
print("  3. feature_engineering_guide.csv - Feature documentation")
print("\nKey features added:")
print("  - 7 temporal features (year, month, quarter, etc.)")
print("  - 10 price features (lags, moving averages, volatility, momentum)")
print("  - 4 production metrics (value, normalized volumes, log transform)")
print("  - 3 aggregate features (monthly totals, YoY growth, regional share)")
print("\nNext: PHASE 2 - EXPLORATORY DATA ANALYSIS (EDA)")
print("  Ready to begin trend analysis, visualizations, and statistical insights")


# -------------------------------------------------------------------------------------------------------
"""
U.S. Federal Oil & Gas Production Analysis
Phase 2 Part 1: Production Trends and Time Series Analysis

Purpose: Analyze temporal patterns, trends, and seasonality in federal production
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings

warnings.filterwarnings("ignore")

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (14, 8)
plt.rcParams["font.size"] = 10

print("=" * 80)
print("PHASE 2 PART 1: PRODUCTION TRENDS & TIME SERIES ANALYSIS")
print("=" * 80)

# ========================================
# STEP 1: LOAD FEATURE-ENGINEERED DATA
# ========================================
print("\n[1/8] Loading feature-engineered sales data...")

df = pd.read_csv("production_sales_features.csv")
df["Production Date"] = pd.to_datetime(df["Production Date"])

print(f"    Records loaded: {len(df):,}")
print(
    f"    Date range: {df['Production Date'].min().strftime('%Y-%m')} to {df['Production Date'].max().strftime('%Y-%m')}"
)
print(f"    Features available: {df.shape[1]}")

# ========================================
# STEP 2: AGGREGATE MONTHLY PRODUCTION
# ========================================
print("\n[2/8] Aggregating production by month and commodity...")

monthly_production = (
    df.groupby(["Production Date", "Commodity"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum", "Relevant_Price": "first"})
    .reset_index()
)

monthly_production.columns = [
    "Date",
    "Commodity",
    "Total_Volume",
    "Total_Value",
    "Price",
]

print(f"    Monthly aggregations created: {len(monthly_production)} records")

# Summary statistics by commodity
print("\n    Production summary by commodity:")
for commodity in monthly_production["Commodity"].unique():
    comm_data = monthly_production[monthly_production["Commodity"] == commodity]
    total_vol = comm_data["Total_Volume"].sum()
    avg_monthly = comm_data["Total_Volume"].mean()

    print(f"\n      {commodity}:")
    print(f"        Total volume (2015-2025): {total_vol:,.0f}")
    print(f"        Average monthly volume: {avg_monthly:,.0f}")
    print(f"        Min monthly volume: {comm_data['Total_Volume'].min():,.0f}")
    print(f"        Max monthly volume: {comm_data['Total_Volume'].max():,.0f}")

# ========================================
# STEP 3: OVERALL TREND ANALYSIS
# ========================================
print("\n[3/8] Analyzing overall production trends...")

# Calculate year-over-year changes
monthly_production = monthly_production.sort_values(["Commodity", "Date"])
monthly_production["Volume_YoY_Change"] = (
    monthly_production.groupby("Commodity")["Total_Volume"].pct_change(periods=12) * 100
)

# Recent vs historical comparison
historical_period = monthly_production[monthly_production["Date"] < "2020-01-01"]
covid_period = monthly_production[
    (monthly_production["Date"] >= "2020-01-01")
    & (monthly_production["Date"] < "2022-01-01")
]
recent_period = monthly_production[monthly_production["Date"] >= "2022-01-01"]

print("\n    Average monthly production by period:")
for period_name, period_data in [
    ("2015-2019 (Pre-COVID)", historical_period),
    ("2020-2021 (COVID Era)", covid_period),
    ("2022-2025 (Recovery/Current)", recent_period),
]:
    print(f"\n      {period_name}:")
    for commodity in period_data["Commodity"].unique():
        avg_vol = period_data[period_data["Commodity"] == commodity][
            "Total_Volume"
        ].mean()
        print(f"        {commodity}: {avg_vol:,.0f}")

# ========================================
# STEP 4: IDENTIFY KEY EVENTS
# ========================================
print("\n[4/8] Identifying significant production events...")

# Find major production drops and spikes
for commodity in monthly_production["Commodity"].unique():
    comm_data = monthly_production[monthly_production["Commodity"] == commodity].copy()
    comm_data["Volume_MoM_Change"] = comm_data["Total_Volume"].pct_change() * 100

    # Largest drops
    largest_drops = comm_data.nsmallest(3, "Volume_MoM_Change")[
        ["Date", "Volume_MoM_Change", "Total_Volume"]
    ]

    # Largest increases
    largest_increases = comm_data.nlargest(3, "Volume_MoM_Change")[
        ["Date", "Volume_MoM_Change", "Total_Volume"]
    ]

    print(f"\n    {commodity} - Largest monthly changes:")
    print(f"      Top 3 decreases:")
    for idx, row in largest_drops.iterrows():
        print(
            f"        {row['Date'].strftime('%Y-%m')}: {row['Volume_MoM_Change']:.1f}% (Volume: {row['Total_Volume']:,.0f})"
        )

    print(f"      Top 3 increases:")
    for idx, row in largest_increases.iterrows():
        print(
            f"        {row['Date'].strftime('%Y-%m')}: {row['Volume_MoM_Change']:.1f}% (Volume: {row['Total_Volume']:,.0f})"
        )

# ========================================
# STEP 5: SEASONALITY ANALYSIS
# ========================================
print("\n[5/8] Analyzing seasonal patterns...")

# Average production by month across all years
seasonal_pattern = (
    df.groupby(["Month", "Commodity"]).agg({"Volume": "mean"}).reset_index()
)

seasonal_pattern.columns = ["Month", "Commodity", "Avg_Volume"]

print("\n    Average production by month (across all years):")
for commodity in seasonal_pattern["Commodity"].unique():
    print(f"\n      {commodity}:")
    comm_seasonal = seasonal_pattern[
        seasonal_pattern["Commodity"] == commodity
    ].sort_values("Month")

    for idx, row in comm_seasonal.iterrows():
        month_name = pd.Timestamp(f'2024-{int(row["Month"]):02d}-01').strftime("%B")
        print(f"        {month_name}: {row['Avg_Volume']:,.0f}")

    # Identify highest and lowest production months
    highest_month = comm_seasonal.loc[comm_seasonal["Avg_Volume"].idxmax()]
    lowest_month = comm_seasonal.loc[comm_seasonal["Avg_Volume"].idxmin()]

    high_month_name = pd.Timestamp(
        f'2024-{int(highest_month["Month"]):02d}-01'
    ).strftime("%B")
    low_month_name = pd.Timestamp(f'2024-{int(lowest_month["Month"]):02d}-01').strftime(
        "%B"
    )

    print(f"        Peak month: {high_month_name}")
    print(f"        Lowest month: {low_month_name}")
    print(
        f"        Seasonal variation: {((highest_month['Avg_Volume'] - lowest_month['Avg_Volume']) / lowest_month['Avg_Volume'] * 100):.1f}%"
    )

# ========================================
# STEP 6: GROWTH RATE ANALYSIS
# ========================================
print("\n[6/8] Analyzing growth rates over time...")

# Annual growth rates
annual_production = (
    df.groupby(["Year", "Commodity"]).agg({"Volume": "sum"}).reset_index()
)

annual_production = annual_production.sort_values(["Commodity", "Year"])
annual_production["Annual_Growth_Rate"] = (
    annual_production.groupby("Commodity")["Volume"].pct_change() * 100
)

print("\n    Annual growth rates:")
for commodity in annual_production["Commodity"].unique():
    print(f"\n      {commodity}:")
    comm_annual = annual_production[annual_production["Commodity"] == commodity]

    for idx, row in comm_annual.iterrows():
        if pd.notna(row["Annual_Growth_Rate"]):
            print(f"        {int(row['Year'])}: {row['Annual_Growth_Rate']:.2f}%")

# Calculate CAGR (Compound Annual Growth Rate)
for commodity in annual_production["Commodity"].unique():
    comm_annual = annual_production[annual_production["Commodity"] == commodity]
    first_year_vol = comm_annual.iloc[0]["Volume"]
    last_year_vol = comm_annual.iloc[-1]["Volume"]
    years = len(comm_annual) - 1

    if years > 0 and first_year_vol > 0:
        cagr = (pow(last_year_vol / first_year_vol, 1 / years) - 1) * 100
        print(f"\n    {commodity} CAGR (2015-2025): {cagr:.2f}%")

# ========================================
# STEP 7: LAND CATEGORY COMPARISON
# ========================================
print("\n[7/8] Comparing onshore vs offshore production trends...")

onshore_offshore = (
    df.groupby(["Production Date", "Land Category", "Commodity"])
    .agg({"Volume": "sum"})
    .reset_index()
)

print("\n    Production share by land category:")
for commodity in onshore_offshore["Commodity"].unique():
    comm_data = onshore_offshore[onshore_offshore["Commodity"] == commodity]

    print(f"\n      {commodity}:")
    for category in comm_data["Land Category"].unique():
        cat_total = comm_data[comm_data["Land Category"] == category]["Volume"].sum()
        cat_pct = (cat_total / comm_data["Volume"].sum()) * 100
        print(f"        {category}: {cat_total:,.0f} ({cat_pct:.1f}%)")

# Trend comparison
recent_onshore_offshore = onshore_offshore[
    onshore_offshore["Production Date"] >= "2022-01-01"
]
print("\n    Recent trends (2022-2025) by land category:")
for commodity in recent_onshore_offshore["Commodity"].unique():
    print(f"\n      {commodity}:")
    comm_data = recent_onshore_offshore[
        recent_onshore_offshore["Commodity"] == commodity
    ]

    for category in comm_data["Land Category"].unique():
        cat_data = comm_data[comm_data["Land Category"] == category]
        avg_monthly = cat_data["Volume"].mean()
        print(f"        {category} avg monthly: {avg_monthly:,.0f}")

# ========================================
# STEP 8: SAVE ANALYSIS RESULTS
# ========================================
print("\n[8/8] Saving temporal analysis results...")

# Save monthly aggregated data
monthly_production.to_csv("eda_monthly_production.csv", index=False)
print(f"    eda_monthly_production.csv saved ({len(monthly_production)} records)")

# Save seasonal patterns
seasonal_pattern.to_csv("eda_seasonal_patterns.csv", index=False)
print(f"    eda_seasonal_patterns.csv saved")

# Save annual summary
annual_production.to_csv("eda_annual_summary.csv", index=False)
print(f"    eda_annual_summary.csv saved")

print("\n" + "=" * 80)
print("PHASE 2 PART 1 COMPLETE: Production Trends Analyzed")
print("=" * 80)
print("\nKey findings:")
print("  - Production patterns across 2015-2025 identified")
print("  - COVID-19 impact quantified")
print("  - Seasonal patterns documented")
print("  - Growth rates calculated (annual and CAGR)")
print("  - Onshore vs Offshore trends compared")
print("\nNext: PHASE 2 PART 2 - Price-Production Relationships")


# -------------------------------------------------------------------------------------
"""
U.S. Federal Oil & Gas Production Analysis
Phase 2 Part 2: Price-Production Relationships

Purpose: Analyze correlation between market prices and federal production volumes
"""

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

print("=" * 80)
print("PHASE 2 PART 2: PRICE-PRODUCTION RELATIONSHIPS")
print("=" * 80)

# ========================================
# STEP 1: LOAD DATA
# ========================================
print("\n[1/7] Loading monthly production and price data...")

monthly_prod = pd.read_csv("eda_monthly_production.csv")
monthly_prod["Date"] = pd.to_datetime(monthly_prod["Date"])

print(f"    Records loaded: {len(monthly_prod)}")
print(
    f"    Date range: {monthly_prod['Date'].min().strftime('%Y-%m')} to {monthly_prod['Date'].max().strftime('%Y-%m')}"
)

# ========================================
# STEP 2: CONTEMPORANEOUS CORRELATION
# ========================================
print("\n[2/7] Analyzing contemporaneous price-production correlation...")

print("\n    Current month correlation (Production vs Price):")
for commodity in monthly_prod["Commodity"].unique():
    comm_data = monthly_prod[monthly_prod["Commodity"] == commodity].copy()

    # Calculate Pearson correlation
    correlation = comm_data["Total_Volume"].corr(comm_data["Price"])

    # Statistical significance
    corr_coef, p_value = stats.pearsonr(comm_data["Total_Volume"], comm_data["Price"])

    print(f"\n      {commodity}:")
    print(f"        Correlation coefficient: {correlation:.3f}")
    print(f"        P-value: {p_value:.4f}")
    print(
        f"        Interpretation: {'Significant' if p_value < 0.05 else 'Not significant'} at 95% confidence"
    )

    if abs(correlation) < 0.3:
        strength = "Weak"
    elif abs(correlation) < 0.7:
        strength = "Moderate"
    else:
        strength = "Strong"

    direction = "positive" if correlation > 0 else "negative"
    print(f"        Relationship: {strength} {direction}")

# ========================================
# STEP 3: LAGGED CORRELATION ANALYSIS
# ========================================
print("\n[3/7] Analyzing lagged price effects (production responds to past prices)...")

# Load full feature dataset to access lagged prices
df_features = pd.read_csv("production_sales_features.csv")
df_features["Production Date"] = pd.to_datetime(df_features["Production Date"])

# Aggregate with lagged prices
lagged_analysis = (
    df_features.groupby(["Production Date", "Commodity"])
    .agg(
        {
            "Volume": "sum",
            "Relevant_Price": "first",
            "Price_Lag_1M": "first",
            "Price_Lag_3M": "first",
            "Price_Lag_6M": "first",
            "Price_Lag_12M": "first",
        }
    )
    .reset_index()
)

print("\n    Correlation with lagged prices:")
for commodity in lagged_analysis["Commodity"].unique():
    comm_data = lagged_analysis[lagged_analysis["Commodity"] == commodity].dropna()

    print(f"\n      {commodity}:")

    lag_periods = {
        "Current (0M)": "Relevant_Price",
        "1 Month Lag": "Price_Lag_1M",
        "3 Month Lag": "Price_Lag_3M",
        "6 Month Lag": "Price_Lag_6M",
        "12 Month Lag": "Price_Lag_12M",
    }

    correlations = {}
    for lag_name, price_col in lag_periods.items():
        if price_col in comm_data.columns:
            corr = comm_data["Volume"].corr(comm_data[price_col])
            correlations[lag_name] = corr
            print(f"        {lag_name}: {corr:.3f}")

    # Identify strongest lag
    if correlations:
        strongest_lag = max(correlations, key=lambda k: abs(correlations[k]))
        print(
            f"        Strongest correlation: {strongest_lag} ({correlations[strongest_lag]:.3f})"
        )

# ========================================
# STEP 4: PRICE ELASTICITY ESTIMATION
# ========================================
print("\n[4/7] Estimating price elasticity of production...")

print("\n    Price elasticity analysis:")
print("    (Elasticity = % change in production / % change in price)")

for commodity in lagged_analysis["Commodity"].unique():
    comm_data = lagged_analysis[lagged_analysis["Commodity"] == commodity].copy()

    # Calculate percentage changes
    comm_data = comm_data.sort_values("Production Date")
    comm_data["Volume_Pct_Change"] = comm_data["Volume"].pct_change()
    comm_data["Price_Lag_6M_Pct_Change"] = comm_data["Price_Lag_6M"].pct_change()

    # Remove outliers and invalid values
    comm_data = comm_data.replace([np.inf, -np.inf], np.nan).dropna()

    # Simple elasticity estimate (median of ratios)
    comm_data["Elasticity"] = (
        comm_data["Volume_Pct_Change"] / comm_data["Price_Lag_6M_Pct_Change"]
    )

    # Filter extreme values
    elasticity_filtered = comm_data[
        (comm_data["Elasticity"] > -5) & (comm_data["Elasticity"] < 5)
    ]

    if len(elasticity_filtered) > 0:
        median_elasticity = elasticity_filtered["Elasticity"].median()
        mean_elasticity = elasticity_filtered["Elasticity"].mean()

        print(f"\n      {commodity}:")
        print(f"        Median elasticity: {median_elasticity:.3f}")
        print(f"        Mean elasticity: {mean_elasticity:.3f}")
        print(f"        Observations: {len(elasticity_filtered)}")

        # Interpretation
        if abs(median_elasticity) < 0.5:
            sensitivity = "Inelastic (low price sensitivity)"
        elif abs(median_elasticity) < 1.5:
            sensitivity = "Unit elastic (moderate sensitivity)"
        else:
            sensitivity = "Elastic (high price sensitivity)"

        print(f"        Interpretation: {sensitivity}")
        print(
            f"        Practical meaning: A 10% price increase leads to ~{median_elasticity * 10:.1f}% production change"
        )

# ========================================
# STEP 5: PRICE REGIME ANALYSIS
# ========================================
print("\n[5/7] Analyzing production behavior in different price regimes...")

for commodity in monthly_prod["Commodity"].unique():
    comm_data = monthly_prod[monthly_prod["Commodity"] == commodity].copy()

    # Define price regimes (tertiles)
    low_threshold = comm_data["Price"].quantile(0.33)
    high_threshold = comm_data["Price"].quantile(0.67)

    print(f"\n      {commodity} price regimes:")
    print(f"        Low price: < ${low_threshold:.2f}")
    print(f"        Medium price: ${low_threshold:.2f} - ${high_threshold:.2f}")
    print(f"        High price: > ${high_threshold:.2f}")

    # Production by regime
    low_price = comm_data[comm_data["Price"] < low_threshold]
    mid_price = comm_data[
        (comm_data["Price"] >= low_threshold) & (comm_data["Price"] <= high_threshold)
    ]
    high_price = comm_data[comm_data["Price"] > high_threshold]

    print(f"\n        Average production by price regime:")
    print(f"          Low price regime: {low_price['Total_Volume'].mean():,.0f}")
    print(f"          Medium price regime: {mid_price['Total_Volume'].mean():,.0f}")
    print(f"          High price regime: {high_price['Total_Volume'].mean():,.0f}")

    # Calculate regime response
    regime_response = (
        (high_price["Total_Volume"].mean() - low_price["Total_Volume"].mean())
        / low_price["Total_Volume"].mean()
        * 100
    )

    print(f"          Production increase (low to high regime): {regime_response:.1f}%")

# ========================================
# STEP 6: COVID-19 PRICE CRASH ANALYSIS
# ========================================
print("\n[6/7] Analyzing COVID-19 price crash impact...")

covid_period = monthly_prod[
    (monthly_prod["Date"] >= "2020-01-01") & (monthly_prod["Date"] <= "2021-12-31")
]

print("\n    COVID-19 period (2020-2021) analysis:")

for commodity in covid_period["Commodity"].unique():
    comm_covid = covid_period[covid_period["Commodity"] == commodity].copy()

    # Find lowest price month
    min_price_idx = comm_covid["Price"].idxmin()
    min_price_row = comm_covid.loc[min_price_idx]

    # Pre-COVID baseline (2019 average)
    pre_covid = monthly_prod[
        (monthly_prod["Date"] >= "2019-01-01")
        & (monthly_prod["Date"] < "2020-01-01")
        & (monthly_prod["Commodity"] == commodity)
    ]
    baseline_production = pre_covid["Total_Volume"].mean()
    baseline_price = pre_covid["Price"].mean()

    print(f"\n      {commodity}:")
    print(f"        2019 baseline price: ${baseline_price:.2f}")
    print(
        f"        Lowest COVID price: ${min_price_row['Price']:.2f} ({min_price_row['Date'].strftime('%Y-%m')})"
    )
    print(
        f"        Price decline: {((min_price_row['Price'] - baseline_price) / baseline_price * 100):.1f}%"
    )

    print(f"\n        2019 baseline production: {baseline_production:,.0f}")
    print(f"        Production at lowest price: {min_price_row['Total_Volume']:,.0f}")
    print(
        f"        Production decline: {((min_price_row['Total_Volume'] - baseline_production) / baseline_production * 100):.1f}%"
    )

    # Recovery analysis
    recovery = comm_covid[comm_covid["Date"] >= "2021-06-01"]
    if len(recovery) > 0:
        recovery_production = recovery["Total_Volume"].mean()
        recovery_price = recovery["Price"].mean()

        print(f"\n        Late 2021 recovery:")
        print(f"          Average price: ${recovery_price:.2f}")
        print(f"          Average production: {recovery_production:,.0f}")
        print(
            f"          vs 2019 baseline: {((recovery_production - baseline_production) / baseline_production * 100):.1f}%"
        )

# ========================================
# STEP 7: SAVE PRICE-PRODUCTION ANALYSIS
# ========================================
print("\n[7/7] Saving price-production analysis results...")

# Save lagged correlation data
lagged_analysis.to_csv("eda_price_production_lagged.csv", index=False)
print(f"    eda_price_production_lagged.csv saved ({len(lagged_analysis)} records)")

# Create summary statistics
price_summary = []
for commodity in monthly_prod["Commodity"].unique():
    comm_data = monthly_prod[monthly_prod["Commodity"] == commodity]

    summary_row = {
        "Commodity": commodity,
        "Correlation_Current": comm_data["Total_Volume"].corr(comm_data["Price"]),
        "Avg_Price": comm_data["Price"].mean(),
        "Price_Std": comm_data["Price"].std(),
        "Avg_Production": comm_data["Total_Volume"].mean(),
        "Production_Std": comm_data["Total_Volume"].std(),
    }
    price_summary.append(summary_row)

df_price_summary = pd.DataFrame(price_summary)
df_price_summary.to_csv("eda_price_summary.csv", index=False)
print(f"    eda_price_summary.csv saved")

print("\n" + "=" * 80)
print("PHASE 2 PART 2 COMPLETE: Price-Production Relationships Analyzed")
print("=" * 80)
print("\nKey findings:")
print("  - Price-production correlation quantified")
print("  - Optimal lag periods identified")
print("  - Price elasticity estimated")
print("  - COVID-19 impact assessed")
print("  - Price regime behavior documented")
print("\nNext: PHASE 2 PART 3 - Geographic & Regional Analysis")


# ---------------------------------------------------------------------------------------------------------------

"""
U.S. Federal Oil & Gas Production Analysis
Phase 2 Part 3: Geographic and Regional Analysis

Purpose: Analyze production patterns across states, regions, and offshore areas
"""

import pandas as pd
import numpy as np
import warnings

warnings.filterwarnings("ignore")

print("=" * 80)
print("PHASE 2 PART 3: GEOGRAPHIC & REGIONAL ANALYSIS")
print("=" * 80)

# ========================================
# STEP 1: LOAD FEATURE DATA
# ========================================
print("\n[1/7] Loading geographic production data...")

df = pd.read_csv("production_sales_features.csv")
df["Production Date"] = pd.to_datetime(df["Production Date"])

print(f"    Records loaded: {len(df):,}")
print(f"    Unique states/regions: {df['State'].nunique()}")
print(
    f"    Date range: {df['Production Date'].min().strftime('%Y-%m')} to {df['Production Date'].max().strftime('%Y-%m')}"
)

# ========================================
# STEP 2: STATE-LEVEL PRODUCTION RANKING
# ========================================
print("\n[2/7] Analyzing production by state...")

state_production = (
    df.groupby(["State", "Commodity"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum"})
    .reset_index()
)

state_production = state_production.sort_values("Volume", ascending=False)

print("\n    Top 10 producing states by total volume:")
state_totals = df.groupby("State")["Volume"].sum().sort_values(ascending=False).head(10)
for rank, (state, volume) in enumerate(state_totals.items(), 1):
    pct_of_total = (volume / df["Volume"].sum()) * 100
    print(f"      {rank}. {state}: {volume:,.0f} ({pct_of_total:.1f}%)")

# Commodity-specific rankings
for commodity in df["Commodity"].unique():
    print(f"\n    Top 5 states for {commodity}:")
    comm_states = state_production[state_production["Commodity"] == commodity].nlargest(
        5, "Volume"
    )

    for rank, row in enumerate(comm_states.itertuples(), 1):
        total_comm_vol = state_production[state_production["Commodity"] == commodity][
            "Volume"
        ].sum()
        pct = (row.Volume / total_comm_vol) * 100
        print(f"      {rank}. {row.State}: {row.Volume:,.0f} ({pct:.1f}%)")

# ========================================
# STEP 3: OFFSHORE REGION ANALYSIS
# ========================================
print("\n[3/7] Analyzing offshore production by region...")

offshore_data = df[df["Land Category"] == "Offshore"]

print(f"\n    Total offshore records: {len(offshore_data):,}")

offshore_regions = (
    offshore_data.groupby(["Offshore Region", "Commodity"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum"})
    .reset_index()
)

print("\n    Offshore production by region:")
for region in offshore_data["Offshore Region"].unique():
    if region != "Onshore":
        region_data = offshore_regions[offshore_regions["Offshore Region"] == region]
        total_vol = region_data["Volume"].sum()
        total_value = region_data["Production_Value_USD"].sum()

        print(f"\n      {region}:")
        print(f"        Total volume: {total_vol:,.0f}")
        print(f"        Total value: ${total_value:,.0f}")

        for commodity in region_data["Commodity"].unique():
            comm_vol = region_data[region_data["Commodity"] == commodity][
                "Volume"
            ].values[0]
            pct = (comm_vol / total_vol) * 100
            print(f"        {commodity}: {comm_vol:,.0f} ({pct:.1f}%)")

# Gulf of Mexico deep dive
gulf_data = offshore_data[offshore_data["Offshore Region"] == "Offshore Gulf"]
if len(gulf_data) > 0:
    print(f"\n    Gulf of Mexico detailed analysis:")
    print(f"      Total records: {len(gulf_data):,}")
    print(
        f"      Date range: {gulf_data['Production Date'].min().strftime('%Y-%m')} to {gulf_data['Production Date'].max().strftime('%Y-%m')}"
    )

    # Monthly average
    gulf_monthly = (
        gulf_data.groupby(["Production Date", "Commodity"])
        .agg({"Volume": "sum"})
        .reset_index()
    )

    for commodity in gulf_monthly["Commodity"].unique():
        comm_gulf = gulf_monthly[gulf_monthly["Commodity"] == commodity]
        avg_monthly = comm_gulf["Volume"].mean()
        print(f"      {commodity} avg monthly: {avg_monthly:,.0f}")

# ========================================
# STEP 4: ONSHORE vs OFFSHORE COMPARISON
# ========================================
print("\n[4/7] Comparing onshore vs offshore production characteristics...")

land_comparison = (
    df.groupby(["Land Category", "Commodity"])
    .agg(
        {
            "Volume": ["sum", "mean", "std"],
            "Production_Value_USD": ["sum", "mean"],
            "Relevant_Price": "mean",
        }
    )
    .reset_index()
)

print("\n    Production statistics by land category:")
for category in df["Land Category"].unique():
    cat_data = df[df["Land Category"] == category]

    print(f"\n      {category}:")
    print(f"        Total records: {len(cat_data):,}")
    print(f"        Total volume: {cat_data['Volume'].sum():,.0f}")
    print(f"        Total value: ${cat_data['Production_Value_USD'].sum():,.0f}")
    print(f"        Average record volume: {cat_data['Volume'].mean():,.0f}")
    print(f"        Median record volume: {cat_data['Volume'].median():,.0f}")

    # Breakdown by commodity
    for commodity in cat_data["Commodity"].unique():
        comm_vol = cat_data[cat_data["Commodity"] == commodity]["Volume"].sum()
        cat_commodity_total = cat_data["Volume"].sum()
        pct = (comm_vol / cat_commodity_total) * 100
        print(f"        {commodity}: {pct:.1f}% of {category} production")

# ========================================
# STEP 5: TEMPORAL TRENDS BY STATE
# ========================================
print("\n[5/7] Analyzing production trends for top states...")

# Focus on top 5 producing states
top_states = df.groupby("State")["Volume"].sum().nlargest(5).index.tolist()

print(f"\n    Production trends (2015-2025) for top states:")

for state in top_states:
    state_data = df[df["State"] == state]

    # Annual production
    state_annual = state_data.groupby("Year")["Volume"].sum()

    # Calculate growth
    first_year_vol = state_annual.iloc[0] if len(state_annual) > 0 else 0
    last_year_vol = (
        state_annual.iloc[-2] if len(state_annual) > 1 else 0
    )  # Exclude incomplete 2025

    if first_year_vol > 0 and last_year_vol > 0:
        total_growth = ((last_year_vol - first_year_vol) / first_year_vol) * 100
    else:
        total_growth = 0

    print(f"\n      {state}:")
    print(f"        2015 production: {first_year_vol:,.0f}")
    print(f"        2024 production: {last_year_vol:,.0f}")
    print(f"        Total growth: {total_growth:.1f}%")

    # Recent trend (2022-2024)
    recent_data = state_data[
        (state_data["Year"] >= 2022) & (state_data["Year"] <= 2024)
    ]
    recent_avg = recent_data["Volume"].sum() / 3  # 3 years

    print(f"        Recent avg (2022-2024): {recent_avg:,.0f}/year")

# ========================================
# STEP 6: LAND CLASS ANALYSIS
# ========================================
print("\n[6/7] Analyzing production by land ownership class...")

land_class_summary = (
    df.groupby(["Land Class", "Commodity"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum"})
    .reset_index()
)

print("\n    Production by land ownership:")
for land_class in df["Land Class"].unique():
    lc_data = df[df["Land Class"] == land_class]
    total_vol = lc_data["Volume"].sum()
    total_value = lc_data["Production_Value_USD"].sum()
    pct_of_total = (total_vol / df["Volume"].sum()) * 100

    print(f"\n      {land_class}:")
    print(f"        Total volume: {total_vol:,.0f} ({pct_of_total:.1f}%)")
    print(f"        Total value: ${total_value:,.0f}")
    print(f"        Records: {len(lc_data):,}")

    # Commodity breakdown
    for commodity in lc_data["Commodity"].unique():
        comm_vol = lc_data[lc_data["Commodity"] == commodity]["Volume"].sum()
        comm_pct = (comm_vol / total_vol) * 100
        print(f"        {commodity}: {comm_vol:,.0f} ({comm_pct:.1f}%)")

# ========================================
# STEP 7: REGIONAL CONCENTRATION METRICS
# ========================================
print("\n[7/7] Calculating regional concentration metrics...")

# Herfindahl-Hirschman Index (market concentration)
for commodity in df["Commodity"].unique():
    comm_data = df[df["Commodity"] == commodity]

    state_shares = comm_data.groupby("State")["Volume"].sum()
    total_volume = state_shares.sum()
    state_market_shares = (state_shares / total_volume) * 100

    # HHI calculation
    hhi = (state_market_shares**2).sum()

    print(f"\n    {commodity} geographic concentration:")
    print(f"      Herfindahl-Hirschman Index (HHI): {hhi:.1f}")

    if hhi < 1500:
        concentration = "Low (competitive/dispersed)"
    elif hhi < 2500:
        concentration = "Moderate"
    else:
        concentration = "High (concentrated)"

    print(f"      Market concentration: {concentration}")

    # Top 3 concentration ratio
    top3_share = state_market_shares.nlargest(3).sum()
    print(f"      Top 3 states control: {top3_share:.1f}% of {commodity} production")

# Save geographic analysis
geographic_summary = (
    df.groupby(["State", "Commodity", "Land Category"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum"})
    .reset_index()
)

geographic_summary.to_csv("eda_geographic_summary.csv", index=False)
print(f"\n    eda_geographic_summary.csv saved ({len(geographic_summary)} records)")

# Save offshore analysis
offshore_summary = (
    offshore_data.groupby(["Offshore Region", "Commodity", "Year"])
    .agg({"Volume": "sum", "Production_Value_USD": "sum"})
    .reset_index()
)

offshore_summary.to_csv("eda_offshore_analysis.csv", index=False)
print(f"    eda_offshore_analysis.csv saved ({len(offshore_summary)} records)")

print("\n" + "=" * 80)
print("PHASE 2 PART 3 COMPLETE: Geographic Analysis Finished")
print("=" * 80)
print("\nKey findings:")
print("  - State production rankings established")
print("  - Offshore region patterns documented")
print("  - Onshore vs offshore characteristics compared")
print("  - Geographic concentration measured (HHI)")
print("  - Regional growth trends identified")
