"""Download symbol universes: NSE equities, Nifty 50/500, S&P 500, SGX STI, indices."""
import io
import pandas as pd
import requests

from config import SYMBOLS_DIR, HEADERS, get_logger

log = get_logger("symbols")

NSE_EQUITY_URL = "https://archives.nseindia.com/content/equities/EQUITY_L.csv"
NIFTY50_URL = "https://archives.nseindia.com/content/indices/ind_nifty50list.csv"
NIFTY500_URL = "https://archives.nseindia.com/content/indices/ind_nifty500list.csv"
SP500_URL = "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/main/data/constituents.csv"

# STI constituents (approximate; index is rebalanced quarterly - verify periodically).
STI = {
    "D05": "DBS Group", "O39": "OCBC Bank", "U11": "UOB", "Z74": "Singtel",
    "C38U": "CapitaLand Integrated Commercial Trust", "A17U": "CapitaLand Ascendas REIT",
    "9CI": "CapitaLand Investment", "BN4": "Keppel", "C6L": "Singapore Airlines",
    "S68": "Singapore Exchange", "S63": "ST Engineering", "Y92": "Thai Beverage",
    "F34": "Wilmar International", "G13": "Genting Singapore", "U96": "Sembcorp Industries",
    "V03": "Venture Corp", "C09": "City Developments", "H78": "Hongkong Land",
    "J36": "Jardine Matheson", "BS6": "Yangzijiang Shipbuilding",
    "N2IU": "Mapletree Pan Asia Commercial Trust", "M44U": "Mapletree Logistics Trust",
    "ME8U": "Mapletree Industrial Trust", "U14": "UOL Group", "S58": "SATS",
    "5E2": "Seatrium", "D01": "DFI Retail Group", "AJBU": "Keppel DC REIT",
    "C52": "ComfortDelGro", "BUOU": "Frasers Logistics & Commercial Trust",
}

INDICES = {
    "^NSEI": "NIFTY 50", "^NSEBANK": "NIFTY BANK", "^BSESN": "SENSEX", "^INDIAVIX": "India VIX",
    "^CNXIT": "NIFTY IT", "^GSPC": "S&P 500", "^IXIC": "NASDAQ Composite", "^DJI": "Dow Jones",
    "^VIX": "CBOE VIX", "^STI": "Straits Times Index", "USDINR=X": "USD/INR",
    "GC=F": "Gold", "CL=F": "Crude Oil WTI", "BZ=F": "Brent Crude",
}


def _get_csv(url: str) -> pd.DataFrame:
    r = requests.get(url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return pd.read_csv(io.StringIO(r.text))


def build() -> dict[str, pd.DataFrame]:
    out = {}

    nse = _get_csv(NSE_EQUITY_URL)
    nse.columns = [c.strip() for c in nse.columns]
    nse = nse[nse["SERIES"].str.strip().isin(["EQ", "BE"])]
    out["nse"] = pd.DataFrame({
        "symbol": nse["SYMBOL"].str.strip(),
        "name": nse["NAME OF COMPANY"].str.strip(),
        "yahoo": nse["SYMBOL"].str.strip() + ".NS",
        "isin": nse["ISIN NUMBER"].str.strip(),
        "market": "NSE",
    })

    for key, url in (("nifty50", NIFTY50_URL), ("nifty500", NIFTY500_URL)):
        df = _get_csv(url)
        out[key] = pd.DataFrame({
            "symbol": df["Symbol"], "name": df["Company Name"], "industry": df["Industry"],
            "yahoo": df["Symbol"] + ".NS", "market": "NSE",
        })

    sp = _get_csv(SP500_URL)
    out["sp500"] = pd.DataFrame({
        "symbol": sp["Symbol"], "name": sp["Security"], "industry": sp["GICS Sector"],
        "yahoo": sp["Symbol"].str.replace(".", "-", regex=False), "market": "US",
    })

    out["sti"] = pd.DataFrame({
        "symbol": list(STI), "name": list(STI.values()),
        "yahoo": [s + ".SI" for s in STI], "market": "SGX",
    })

    out["indices"] = pd.DataFrame({
        "symbol": list(INDICES), "name": list(INDICES.values()),
        "yahoo": list(INDICES), "market": "INDEX",
    })

    for key, df in out.items():
        df.to_csv(SYMBOLS_DIR / f"{key}.csv", index=False)
        log.info("%s: %d symbols", key, len(df))
    return out


def load(key: str) -> pd.DataFrame:
    return pd.read_csv(SYMBOLS_DIR / f"{key}.csv")


if __name__ == "__main__":
    build()
