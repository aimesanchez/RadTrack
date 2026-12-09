
from pathlib import Path
import pandas as pd

DATA_DIRECTORY = (
    Path(__file__).resolve().parents[1] / "data" / "raw"
)

COLUMN_MAPPING = {
    "LOCATION_NAME": "location",
    "SAMPLE COLLECTION TIME": "timestamp",
    "DOSE EQUIVALENT RATE (nSv/h)": "dose_rate",
    "GAMMA COUNT RATE R02 (CPM)": "gamma_r02",
    "GAMMA COUNT RATE R03 (CPM)": "gamma_r03",
    "GAMMA COUNT RATE R04 (CPM)": "gamma_r04",
    "GAMMA COUNT RATE R05 (CPM)": "gamma_r05",
    "GAMMA COUNT RATE R06 (CPM)": "gamma_r06",
    "GAMMA COUNT RATE R07 (CPM)": "gamma_r07",
    "GAMMA COUNT RATE R08 (CPM)": "gamma_r08",
    "GAMMA COUNT RATE R09 (CPM)": "gamma_r09",
    "STATUS": "status"
}


def load_data(directory=DATA_DIRECTORY):
    directory = Path(directory)

    csv_files = sorted(
        directory.glob("TX_LAREDO_*.csv")
    )

    if not csv_files:
        raise FileNotFoundError(
            "No RadNet CSV files found."
        )

    datasets = []

    for file in csv_files:
        df = pd.read_csv(file)

        missing_columns = (
            set(COLUMN_MAPPING) - set(df.columns)
        )

        if missing_columns:
            raise ValueError(
                f"{file.name}: missing columns "
                f"{missing_columns}"
            )

        df = df.rename(columns=COLUMN_MAPPING)

        df["source_file"] = file.name

        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            format="%m/%d/%Y %H:%M:%S",
            errors="coerce"
        )

        df["year"] = df["timestamp"].dt.year

        datasets.append(df)

    combined = pd.concat(
        datasets,
        ignore_index=True
    )

    combined = combined.sort_values(
        "timestamp"
    ).reset_index(drop=True)

    return combined
