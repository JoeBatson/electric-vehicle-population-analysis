import pandas as pd


def clean_ev_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=lambda col: col.strip().lower().replace(" ", "_"))

    numeric_cols = ["postal_code", "model_year", "electric_range", "base_msrp", "legislative_district", "dol_vehicle_id","2020_census_tract"]

    # Standardize column names (lowercase + underscores)
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Clean vehicle type column (just EV or PHEV)
    if "electric_vehicle_type" in df.columns:
        df["electric_vehicle_type"] = df["electric_vehicle_type"].str.upper().str.strip()

    # Trim whitespace for string columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Remove exact duplicates if any
    df = df.drop_duplicates()

    return df

