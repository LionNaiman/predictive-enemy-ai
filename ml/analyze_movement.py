import pandas as pd
import numpy as np
from pathlib import Path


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