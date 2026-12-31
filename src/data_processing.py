import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
GROWTH_FILE = DATA_DIR / "growth_measurements.csv"
IRRIGATION_FILE = DATA_DIR / "irrigation_log.csv"


def load_data():
    """تحميل ملفات النمو والري."""
    growth_df = pd.read_csv(GROWTH_FILE)
    irrigation_df = pd.read_csv(IRRIGATION_FILE)
    return growth_df, irrigation_df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """تنظيف البيانات والتحقق من أنواع الأعمدة."""
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df["day"] = pd.to_numeric(df["day"], errors="coerce")
    df["height_cm"] = pd.to_numeric(df["height_cm"], errors="coerce")
    df["num_leaves"] = pd.to_numeric(df["num_leaves"], errors="coerce")
    df["water_ml"] = pd.to_numeric(df["water_ml"], errors="coerce")
    df = df.dropna(subset=["day", "group", "height_cm"])
    return df


def summarize_by_group(df: pd.DataFrame) -> pd.DataFrame:
    """حساب المتوسط والانحراف المعياري لكل مجموعة ويوم."""
    summary = (
        df.groupby(["group", "day"])
        .agg(
            mean_height_cm=("height_cm", "mean"),
            std_height_cm=("height_cm", "std"),
            mean_leaves=("num_leaves", "mean"),
            total_water_ml=("water_ml", "sum"),
        )
        .reset_index()
    )
    return summary


if __name__ == "__main__":
    growth_df, irrigation_df = load_data()
    clean_df = clean_data(growth_df)
    summary_df = summarize_by_group(clean_df)
    print("ملخص النتائج حسب المجموعة واليوم:")
    print(summary_df)
