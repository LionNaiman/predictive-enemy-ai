import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

split_df = pd.read_csv( #this line reads the split.csv file into a pandas DataFrame
    PROJECT_ROOT / "data" / "split.csv"
)
#the next line filters the DataFrame to only include rows where the "split" column is equal to "train"
train_sessions = split_df[split_df["split"] == "train"]

for filename in train_sessions["filename"]:
    df = pd.read_csv(DATA_DIR / filename)
    
    #we prepeare to caclucalte the speed
    df["dt"] = df["timestamp"].diff()
    df["dx"] = df["player_x"].diff()
    df["dy"] = df["player_y"].diff()
    
    df["vx"]= df["dx"] / df["dt"]
    df["vy"]= df["dy"] / df["dt"]
    df["speed"] = np.sqrt(df["vx"]**2 + df["vy"]**2)
    
    print(f"Processed {filename}:")
    #the next line prints the first 5 rows of the DataFrame, showing the timestamp, player_x, player_y, and speed columns
    print(df[["timestamp", "player_x", "player_y", "speed"]].head())
    #print the avarage:
    print(f"Average speed: {df['speed'].mean()}\n")
    #print thee maximum speed:
    print(f"Maximum speed: {df['speed'].max()}\n")
    #print the std:
    print(f"Standard deviation of speed: {df['speed'].std()}\n")
    
    # Create one window with three graphs
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), layout="constrained")
    fig.suptitle(f"Session: {Path(filename).stem}")

    # 1. Player trajectory
    ax = axes[0]

    ax.plot(
        df["player_x"], df["player_y"],
        linewidth=0.7, alpha=0.4
    )

    ax.scatter(
        df["player_x"].iloc[0], df["player_y"].iloc[0], #iloc[0] gets the first row of the DataFrame, which corresponds to the starting position of the player
        color="green", label="Start", zorder=3
    )
    ax.scatter(
        df["player_x"].iloc[-1], df["player_y"].iloc[-1], #iloc[-1] gets the last row of the DataFrame, which corresponds to the ending position of the player
        color="red", label="End", zorder=3
    )

    ax.set(
        title="Player trajectory",
        xlabel="X (pixels)",
        ylabel="Y (pixels)",
        xlim=(0, 800),
        ylim=(600, 0)
    )
    ax.set_aspect("equal")
    ax.legend()

    # 2. Speed over time
    ax = axes[1]

    ax.plot(
        df["timestamp"], df["speed"],
        linewidth=0.7, alpha=0.6
    )

    ax.set(
        title="Speed over time",
        xlabel="Time (seconds)",
        ylabel="Speed (pixels/second)"
    )

    # 3. Speed distribution
    ax = axes[2]

    ax.hist(
        df["speed"].dropna(),
        bins=20,
        edgecolor="white"
    )

    ax.set(
        title="Speed distribution",
        xlabel="Speed (pixels/second)",
        ylabel="Number of samples"
    )

    for ax in axes:
        ax.grid(alpha=0.2)

    plt.show()
    plt.close(fig)