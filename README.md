
# SpendOptix – Inventory Audit & Data Quality Assessment

A Python-based inventory auditing project developed for the SpendOptix Junior Product Manager (Builder) assessment.

## Project Overview

This project evaluates advertising inventory data to identify data-quality issues, classification inconsistencies, missing verification details and potential publisher identity overlaps.

The objective is to improve inventory reliability and help media planners make informed campaign decisions.

## Technology Stack

- Python
- Pandas
- CSV
- VS Code

## Project Structure

```text
SpendOptix-Inventory-Audit/
├── data/
│   ├── inventory.csv
│   ├── cleaned_inventory.csv
│   └── audience_audit.csv
├── src/
│   └── clean_inventory.py
├── research/
│   ├── source_evidence.md
│   ├── planner_search.md
│   └── assessment_report.md
├── main.py
├── README.md
└── assessment_report.pdf
```

## How to Run

### 1. Create a virtual environment

```powershell
python -m venv .venv
```

### 2. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install pandas
```

### 4. Run the inventory audit

```powershell
python main.py
```

### 5. Generate the cleaned inventory

```powershell
python src/clean_inventory.py
```

The cleaner reads `data/inventory.csv` and generates `data/cleaned_inventory.csv`.

## Key Findings

- Audited 16 advertising inventory records.
- Identified two ambiguous environment classifications.
- Found an audience income distribution total of 101%.
- Identified missing reach measurement methodology.
- Flagged publisher identity and commercial availability for verification.
- Proposed a planner search ranking approach based on relevance, audience, geography, availability and CPM.

## Research Documentation

- `research/assessment_report.md` – Overall audit findings and recommendations.
- `research/source_evidence.md` – Public-source verification of selected publishers.
- `research/planner_search.md` – Product thinking and search-ranking recommendations.

## Important Data Limitations

The supplied dataset is assessment scenario data, not independently verified company inventory.

Reach figures, CPM values, publisher identity relationships, authorised sellers and active deal availability should be independently verified before campaign planning.

## AI Disclosure

ChatGPT was used to assist with code structuring, data analysis and documentation. Code was executed locally and outputs were reviewed.

## Conclusion

The project demonstrates how data validation, public-source research and product-oriented thinking can improve advertising inventory quality and media planner trust.
```
