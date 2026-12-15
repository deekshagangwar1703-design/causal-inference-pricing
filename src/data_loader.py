Create src/data_loader.py	Paste: import pandas as pd\nfrom src.config import DATA_PATH\n\ndef load_data():\n    df = pd.read_csv(DATA_PATH)\n    df["Date"] = pd.to_datetime(df["Date"])\n    return df
