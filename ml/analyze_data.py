import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

files = sorted(DATA_DIR.glob("session_*.csv"))

print(f"Found {len(files)} sessions")

for file in files:
    df = pd.read_csv(file)

    # Skip sessions with insufficient data
    if len(df) < 2:
        print(f"Not enough samples in {file.name}")
        continue

    # Print session information
    print(f"Session: {file.name}")
    print(f"Number of samples: {len(df)}")

    # Calculate session duration
    session_duration = (
        df['timestamp'].iloc[-1] -
        df['timestamp'].iloc[0]
    )

    # Calculate sampling intervals
    time_diffs = df['timestamp'].diff()
    average_sampling_interval = time_diffs.mean()

    # Check sampling stability
    sampling_std = time_diffs.std()
    min_sampling_interval = time_diffs.min()
    max_sampling_interval = time_diffs.max()
    large_gaps = (time_diffs > 0.15).sum()

    # Check for missing values
    missing_values = df.isnull().sum().sum()

    # Check for duplicate timestamps
    duplicate_timestamps = df['timestamp'].duplicated().sum()

    # Check timestamp order
    invalid_timestamps = (time_diffs <= 0).sum()

    # Check player position boundaries
    out_of_bounds = (
        (df['player_x'] < 15) |
        (df['player_x'] > 785) |
        (df['player_y'] < 15) |
        (df['player_y'] > 585)
    ).sum()

    # Print analysis results
    print(f"Duration: {session_duration:.2f} seconds")
    print(f"Average interval: {average_sampling_interval:.4f}")
    print(f"Sampling std: {sampling_std:.4f}")
    print(f"Minimum interval: {min_sampling_interval:.4f}")
    print(f"Maximum interval: {max_sampling_interval:.4f}")
    print(f"Large gaps: {large_gaps}")
    print(f"Missing values: {missing_values}")
    print(f"Duplicate timestamps: {duplicate_timestamps}")
    print(f"Invalid timestamps: {invalid_timestamps}")
    print(f"Out of bounds: {out_of_bounds}")
    print("-" * 50)