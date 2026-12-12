
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw/jobspiq")

files = {
    "Skills Demand": DATA_DIR / "skills-demand-india.csv",
    "Salary Data": DATA_DIR / "tech-salaries-stated-india.csv",
}

for name, file_path in files.items():
    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    df = pd.read_csv(file_path)

    print("\nShape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nFirst 10 Records:")
    print(df.head(10).to_string(index=False))

    if "group_type" in df.columns:
        print("\nGroup Types:")
        print(df["group_type"].value_counts().to_string())

    print("\n" + "=" * 60)
