"""Statistics of the financial data: one row per constituent, daily closing prices."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results" / "table3_data_stats.csv"

# Cargotec -> Hiab (3/2025) and Kojamo -> Lumo Homes (3/2026) are recent renames.
NAMES = {
    "ELISA.HE": "Elisa Oyj", "FORTUM.HE": "Fortum Oyj",
    "HIAB.HE": "Hiab Corporation", "HUH1V.HE": "Huhtamäki Oyj",
    "KCR.HE": "Konecranes Plc", "KEMIRA.HE": "Kemira Oyj",
    "KESKOB.HE": "Kesko Corporation B", "KNEBV.HE": "KONE Corporation B",
    "LUMO.HE": "Lumo Homes plc", "METSB.HE": "Metsä Board Corporation B",
    "METSO.HE": "Metso Corporation", "NDA-FI.HE": "Nordea Bank Abp",
    "NESTE.HE": "Neste Corporation", "NOKIA.HE": "Nokia Corporation",
    "ORNBV.HE": "Orion Corporation B", "OUT1V.HE": "Outokumpu Oyj",
    "SAMPO.HE": "Sampo plc A", "STERV.HE": "Stora Enso Oyj R",
    "TELIA1.HE": "Telia Company AB", "TIETO.HE": "Tietoevry Oyj",
    "TYRES.HE": "Nokian Tyres plc", "UPM.HE": "UPM-Kymmene Oyj",
    "WRT1V.HE": "Wärtsilä Corporation",
}

prices = pd.DataFrame({
    f.stem: pd.read_csv(f, index_col=0, parse_dates=True)["close"]
    for f in sorted((ROOT / "data").glob("*.csv"))
}).sort_index()

stats = prices.describe().T.round(2)
stats["count"] = stats["count"].astype(int)
stats.index = pd.Index([NAMES.get(t, t) for t in stats.index], name="Stock")

stats.to_csv(OUT)
print(stats.to_string(), f"\n\n{prices.index[0].date()} to {prices.index[-1].date()} -> {OUT}")
