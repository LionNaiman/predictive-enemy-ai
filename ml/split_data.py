import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

files = sorted(DATA_DIR.glob("session_*.csv")) #sorted list of all session CSV files in the raw data directory
assert len(files) == 15, "Expected exactly 15 sessions"

#the following indices are used to split the data into training, validation, and test sets based on the session files found in the raw data directory. The indices correspond to the order of the files in the sorted list.
train_indices = [1, 4, 5, 7, 8, 10, 11, 12, 13]
val_indices = [2, 9, 14]
test_indices = [3, 6, 15]

# Create lists of file paths for training, validation, and test sets based on the specified indices. The indices are adjusted by subtracting 1 to account for zero-based indexing in Python.
train_files = [files[i - 1] for i in train_indices]
val_files = [files[i - 1] for i in val_indices]
test_files = [files[i - 1] for i in test_indices]

# we check the file in each sed is unique
assert len(set(train_files) & set(test_files)) == 0
assert len(set(train_files) & set(val_files)) == 0
assert len(set(val_files) & set(test_files)) == 0

rows = []

for file in train_files:
    rows.append({
        "filename": file.name,
        "split": "train"
    })
    
for file in val_files:
    rows.append({
        "filename": file.name,
        "split": "validation"
    })

for file in test_files:
    rows.append({
        "filename": file.name,
        "split": "test"
    })
    
df=pd.DataFrame(rows)
df.to_csv(PROJECT_ROOT / "data" / "split.csv", index=False)