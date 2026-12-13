
import pandas as pd

# Load cleaned inventory
df = pd.read_csv("data/cleaned_inventory.csv")

print("\n====================================")
print("       SPENDOPTIX INVENTORY SEARCH")
print("====================================")

# Planner search requirements
language = input("Enter language (e.g. Hindi): ").strip()
platform = input("Enter platform (App / Web / CTV): ").strip()
max_cpm = float(input("Enter maximum CPM (INR): "))

# Filter by language
results = df[
    df["language"].str.contains(language, case=False, na=False)
].copy()

# Filter by platform
results = results[
    results["platform"].str.contains(platform, case=False, na=False)
]

# Filter by maximum CPM
results = results[
    results["floor_cpm_inr"] <= max_cpm
]

print("\n========== SEARCH RESULTS ==========")

if results.empty:
    print("No inventory matches all supplied filters.")

else:
    results = results.sort_values("floor_cpm_inr")

    print(
        results[
            [
                "site_or_app",
                "platform",
                "language",
                "reach_m",
                "floor_cpm_inr",
                "reach_verification"
            ]
        ].to_string(index=False)
    )

    print("\nTotal matching records:", len(results))

print("\n========== IMPORTANT LIMITATIONS ==========")
print("Geographic targeting data: Not available")
print("Gender and age cross-tabulation: Not available")
print("Programmatic deal availability: Unverified")
print("Publisher category verification: Not available")

print("\nDo not treat these results as confirmed campaign inventory.")
