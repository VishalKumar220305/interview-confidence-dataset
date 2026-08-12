"""
load_data.py

Loads the labeled interview-confidence dataset and prints basic summary
statistics: label distribution, sample count, unique source videos, and
average clip duration.

Usage:
    python scripts/load_data.py
"""

import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "labeled_samples.csv"


def time_to_seconds(ts: str) -> float:
    """Convert MM:SS (or the occasional malformed HH:MM:SS) to seconds."""
    parts = [int(p) for p in ts.split(":")]
    if len(parts) == 2:
        minutes, seconds = parts
        return minutes * 60 + seconds
    if len(parts) == 3:
        hours, minutes, seconds = parts
        return hours * 3600 + minutes * 60 + seconds
    raise ValueError(f"Unrecognized timestamp format: {ts}")


def load_dataset(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["duration_sec"] = df.apply(
        lambda r: time_to_seconds(r["end_time"]) - time_to_seconds(r["start_time"]),
        axis=1,
    )
    return df


def summarize(df: pd.DataFrame) -> None:
    print(f"Total labeled samples: {len(df)}")
    print(f"Unique source videos:  {df['video_url'].nunique()}")
    print()
    print("Label distribution:")
    print(df["confidence_label"].value_counts())
    print()
    print("Average clip duration (seconds) by label:")
    print(df.groupby("confidence_label")["duration_sec"].mean().round(1))
    print()
    flagged = df[df["timestamp_flag"] == "check_format"]
    if len(flagged):
        print(f"Rows flagged for timestamp format review: {len(flagged)}")
        print(flagged[["sample_id", "video_url", "start_time", "end_time"]])


if __name__ == "__main__":
    dataset = load_dataset()
    summarize(dataset)