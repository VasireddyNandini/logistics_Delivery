"""
Functions for loading logistics data.
"""

import os
import pandas as pd


def check_file_exists(file_path):
    """Check whether the given file exists."""
    return os.path.exists(file_path)


def load_data(file_path):
    """Load CSV data into a Pandas DataFrame."""

    if not check_file_exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(file_path)

    print(f"Data loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")

    return df