"""Central data loader — reads CSVs from data/ and exposes typed DataFrames."""

from pathlib import Path
import json
import pandas as pd

DATA_DIR = Path(__file__).parent.parent / "data"


def _read(filename: str) -> pd.DataFrame:
    df = pd.read_csv(DATA_DIR / filename)
    df.columns = df.columns.str.strip()
    # Replace string 'NA' with actual NaN
    df.replace("NA", pd.NA, inplace=True)
    df["year"] = df["year"].astype(int)
    return df


def load_gdp() -> pd.DataFrame:
    df = _read("gdp.csv")
    df["gdp_usd_bn"] = pd.to_numeric(df["gdp_usd_bn"])
    df["gdp_growth_pct"] = pd.to_numeric(df["gdp_growth_pct"], errors="coerce")
    df["gdp_per_capita_usd"] = pd.to_numeric(df["gdp_per_capita_usd"])
    return df


def _numeric_cols(df: pd.DataFrame) -> pd.DataFrame:
    for col in df.columns:
        if col != "year":
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def load_population() -> pd.DataFrame:
    return _numeric_cols(_read("population.csv"))


def load_inflation() -> pd.DataFrame:
    return _numeric_cols(_read("inflation.csv"))


def load_trade() -> pd.DataFrame:
    return _numeric_cols(_read("trade.csv"))


def load_fiscal() -> pd.DataFrame:
    return _numeric_cols(_read("fiscal.csv"))


def load_agriculture() -> pd.DataFrame:
    return _numeric_cols(_read("agriculture.csv"))


def load_hdi() -> pd.DataFrame:
    return _numeric_cols(_read("hdi_poverty.csv"))


def load_forex() -> pd.DataFrame:
    return _numeric_cols(_read("forex_reserves.csv"))


def load_sources() -> dict:
    with open(DATA_DIR / "sources.json") as f:
        return json.load(f)
