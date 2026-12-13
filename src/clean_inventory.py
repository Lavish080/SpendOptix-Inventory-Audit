
import pandas as pd
from pathlib import Path


def clean_inventory():

    # Find project directory
    project_root = Path(__file__).resolve().parent.parent

    input_file = project_root / "data" / "inventory.csv"
    output_file = project_root / "data" / "cleaned_inventory.csv"

    # Load original inventory
    df = pd.read_csv(input_file)

    # Preserve original values
    cleaned = df.copy()

    # Standardize text fields
    text_columns = [
        "site_or_app",
        "platform",
        "environment",
        "media_type",
        "language"
    ]

    for column in text_columns:
        cleaned[column] = cleaned[column].astype(str).str.strip()

    # Standardize environment labels
    environment_mapping = {
        "CTV": "CTV",
        "App": "App",
        "Web/mWeb": "Web/mWeb",
        "App, OTT": "App/OTT - Review Required"
    }

    cleaned["standardized_environment"] = (
        cleaned["environment"]
        .map(environment_mapping)
        .fillna("Unknown - Review Required")
    )

    # Flag ambiguous environment classifications
    cleaned["environment_status"] = cleaned["environment"].apply(
        lambda value: "Review Required"
        if "," in value
        else "Standard"
    )

    # Flag reach figures because source and methodology are missing
    cleaned["reach_verification"] = (
        "Source and methodology not provided"
    )

    # Flag publisher identity for further verification
    cleaned["publisher_identity_status"] = "Requires Verification"

    # Flag commercial information for verification
    cleaned["commercial_status"] = (
        "CPM and deal availability require verification"
    )

    # Save cleaned dataset
    output_file.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_file, index=False)

    print("Cleaned dataset saved successfully!")
    print(f"Original rows: {len(df)}")
    print(f"Cleaned rows: {len(cleaned)}")
    print(f"Output file: {output_file}")

    print("\n--- CLEANED DATA PREVIEW ---")
    print(cleaned.head())

    print("\n--- ENVIRONMENT REVIEW ---")
    print(
        cleaned[
            [
                "site_or_app",
                "environment",
                "standardized_environment",
                "environment_status"
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    clean_inventory()
