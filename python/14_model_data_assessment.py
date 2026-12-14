import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

assessment = pd.DataFrame({
    "column_name": df.columns,
    "data_type": df.dtypes.astype(str).values,
    "missing_values": df.isna().sum().values,
    "unique_values": df.nunique().values
})

assessment.to_csv(
    project_path / "outputs" /
    "model_data_assessment.csv",
    index=False
)

print("PRIVATE CREDIT - MODEL DATA ASSESSMENT")
print("----------------------------------------")

print(assessment.to_string(index=False))

print("----------------------------------------")
print("Total Records:", len(df))
print("Available Variables:", len(df.columns))

print("----------------------------------------")
print("MODEL DATA ASSESSMENT COMPLETED")