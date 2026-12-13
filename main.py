import pandas as pd

# Load dataset
df = pd.read_csv("data/inventory.csv")

# 1. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 2. Column data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 3. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 4. Duplicate rows
print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

# 5. Summary statistics
print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())

# 6. Unique values in important columns
print("\n--- UNIQUE PLATFORMS ---")
print(df["platform"].unique())

print("\n--- UNIQUE ENVIRONMENTS ---")
print(df["environment"].unique())

print("\n--- UNIQUE MEDIA TYPES ---")
print(df["media_type"].unique())

# 7. Check repeated websites/apps
print("\n--- REPEATED INVENTORY NAMES ---")
print(
    df.groupby("site_or_app")
      .size()
      .reset_index(name="record_count")
      .query("record_count > 1")
)

# 8. Check platform and environment combinations
print("\n--- PLATFORM vs ENVIRONMENT ---")
print(df[["site_or_app", "platform", "environment", "media_type"]].to_string(index=False))

# 9. Check highest reach inventory
print("\n--- TOP 5 BY REACH ---")
print(
    df.nlargest(5, "reach_m")[
        ["site_or_app", "platform", "reach_m", "floor_cpm_inr"]
    ].to_string(index=False)
)

# 10. Check highest CPM inventory
print("\n--- TOP 5 BY CPM ---")
print(
    df.nlargest(5, "floor_cpm_inr")[
        ["site_or_app", "platform", "reach_m", "floor_cpm_inr"]
    ].to_string(index=False)
)

# 11. Check unusual environment labels
print("\n--- ENVIRONMENT LABELS CONTAINING COMMAS ---")
print(
    df[df["environment"].str.contains(",", na=False)][
        ["site_or_app", "platform", "environment", "media_type"]
    ].to_string(index=False)
)
# =====================================
# AUDIENCE DATA VALIDATION
# =====================================

print("\n========== AUDIENCE DATA AUDIT ==========")

# Load audience audit file
audience = pd.read_csv("data/audience_audit.csv")
# Display audience data
print("\n--- AUDIENCE DATA ---")
print(audience)

# Calculate percentage totals for each dimension
print("\n--- PERCENTAGE TOTALS ---")

totals = audience.groupby("dimension")["percentage"].sum()

print(totals)

# Check whether each dimension totals 100%
print("\n--- VALIDATION RESULTS ---")

for dimension, total in totals.items():

    if total == 100:
        print(f"{dimension}: PASS ({total}%)")

    else:
        print(f"{dimension}: REVIEW ({total}%)")

# Identify dimensions that do not total 100%
print("\n--- DATA QUALITY ISSUES ---")

for dimension, total in totals.items():

    if total != 100:
        print(
            f"{dimension} percentages total {total}%, "
            "instead of 100%."
        )
# =====================================
# CLEANED INVENTORY DATASET
# =====================================

print("\n========== CREATING CLEANED DATASET ==========")

# Create a separate copy; preserve the original dataset
cleaned_df = df.copy()

# Standardize environment labels
environment_mapping = {
    "App, OTT": "App/OTT - Review Required",
    "CTV": "CTV",
    "Web/mWeb": "Web/mWeb",
    "App": "App"
}

cleaned_df["standardized_environment"] = (
    cleaned_df["environment"].map(environment_mapping)
)

# Flag ambiguous environment labels
cleaned_df["environment_status"] = cleaned_df["environment"].apply(
    lambda x: "Review Required" if "," in x else "Standard"
)

# Flag reach figures that need supporting evidence
cleaned_df["reach_verification"] = "Source and methodology not provided"

# Save cleaned dataset
cleaned_df.to_csv("data/cleaned_inventory.csv", index=False)

print("Cleaned dataset saved successfully!")
print("\n--- CLEANED DATA PREVIEW ---")
print(cleaned_df.head())

print("\n--- ENVIRONMENT REVIEW ---")
print(
    cleaned_df[
        ["site_or_app", "environment", "standardized_environment",
         "environment_status"]
    ]
)