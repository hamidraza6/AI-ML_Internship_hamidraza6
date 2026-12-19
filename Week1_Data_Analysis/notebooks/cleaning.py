import pandas as pd
import numpy as np


def clean_data(df):
    """
    Clean a dataset by handling:
    1. Duplicate rows
    2. Invalid values
    3. Missing numeric values (median)
    4. Missing categorical values (mode)

    Returns a cleaned copy without modifying the original DataFrame.
    """

    # Step 1: Create a deep copy
    cleaned = df.copy(deep=True)

    # Step 2: Remove duplicate rows
    cleaned = cleaned.drop_duplicates()

    # Step 3: Define valid ranges
    valid_ranges = {
        "G1": (0, 20),
        "G2": (0, 20),
        "G3": (0, 20),
        "Medu": (0, 4),
        "Fedu": (0, 4),
        "age": (15, 22)
    }

    # Step 4: Replace invalid values with NaN
    for column, (lower, upper) in valid_ranges.items():
        if column in cleaned.columns:
            invalid_mask = ~cleaned[column].between(lower, upper)
            cleaned.loc[invalid_mask, column] = np.nan

    # Step 5: Impute missing numeric values using median
    numeric_columns = cleaned.select_dtypes(include=np.number).columns

    for column in numeric_columns:
        median_value = cleaned[column].median()

        if pd.notna(median_value):
            cleaned[column] = cleaned[column].fillna(median_value)

    # Step 6: Impute missing categorical values using mode
    categorical_columns = cleaned.select_dtypes(
        include=["object", "category"]
    ).columns

    for column in categorical_columns:
        mode_values = cleaned[column].mode(dropna=True)

        if not mode_values.empty:
            cleaned[column] = cleaned[column].fillna(mode_values.iloc[0])

    return cleaned