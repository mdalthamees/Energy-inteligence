from pathlib import Path
import pandas as pd
REQUIRED=['timestamp','energy_consumption_kwh']
def allowed_file(name): return Path(name).suffix.lower() in {'.csv','.xlsx','.xls'}
def load_dataset(path, sheet_name=0):
    path=Path(path)
    if path.suffix.lower()=='.csv': df=pd.read_csv(path)
    elif path.suffix.lower() in {'.xlsx','.xls'}: df=pd.read_excel(path,sheet_name=sheet_name)
    else: raise ValueError('Unsupported file type. Upload CSV or Excel.')
    df.columns=[str(c).strip().lower().replace(' ','_') for c in df.columns]
    # Friendly aliases are mapped only when unambiguous.
    aliases={'datetime':'timestamp','date_time':'timestamp','date':'timestamp','energy_kwh':'energy_consumption_kwh','consumption_kwh':'energy_consumption_kwh','kwh':'energy_consumption_kwh'}
    df=df.rename(columns={c:aliases[c] for c in df.columns if c in aliases})
    missing=[c for c in REQUIRED if c not in df.columns]
    if missing: raise ValueError('Missing required columns: '+', '.join(missing)+'. Required: timestamp, energy_consumption_kwh.')
    df['timestamp']=pd.to_datetime(df['timestamp'],errors='coerce')
    df['energy_consumption_kwh']=pd.to_numeric(df['energy_consumption_kwh'],errors='coerce')
    for c in ['power_demand_kw','voltage','current','temperature','humidity']:
        if c in df: df[c]=pd.to_numeric(df[c],errors='coerce')
    df=df.dropna(subset=['timestamp','energy_consumption_kwh']).sort_values('timestamp').reset_index(drop=True)
    if (df.energy_consumption_kwh<0).any(): raise ValueError('Negative energy values found. Correct these records before analysis.')
    return df
