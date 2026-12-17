import pandas as pd
def make_features(df):
    x=df.copy().sort_values('timestamp'); t=x.timestamp
    x['hour']=t.dt.hour; x['day']=t.dt.day; x['dayofweek']=t.dt.dayofweek; x['month']=t.dt.month; x['is_weekend']=(t.dt.dayofweek>=5).astype(int)
    for lag in (1,24,168): x[f'lag_{lag}']=x.energy_consumption_kwh.shift(lag)
    x['rolling_24']=x.energy_consumption_kwh.shift(1).rolling(24,min_periods=1).mean()
    return x.dropna().reset_index(drop=True)
