"""Chargement du dataset UCI « Appliances Energy Prediction » (id=374)."""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CSV_PATH = DATA_DIR / "energydata_complete.csv"
UCI_ID = 374


def load_data(path: Path = CSV_PATH) -> pd.DataFrame:
    """Renvoie le dataset trié par date (colonne `date` en datetime).

    Lit le CSV local s'il existe, sinon le télécharge via ucimlrepo
    et l'enregistre dans data/ pour les fois suivantes.
    """
    path = Path(path)
    if path.exists():
        df = pd.read_csv(path)
    else:
        from ucimlrepo import fetch_ucirepo

        dataset = fetch_ucirepo(id=UCI_ID)
        df = dataset.data.original.copy()
        path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(path, index=False)

    # La version UCI colle date et heure ("2016-01-1117:00:00") : on retire
    # l'espace éventuel pour parser les deux variantes avec un format explicite.
    dates = df["date"].astype(str).str.replace(" ", "", regex=False)
    df["date"] = pd.to_datetime(dates, format="%Y-%m-%d%H:%M:%S")
    return df.sort_values("date").reset_index(drop=True)


if __name__ == "__main__":
    data = load_data()
    print(data.shape)
    print(data.head())
