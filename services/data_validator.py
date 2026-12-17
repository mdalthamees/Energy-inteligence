import pandas as pd
def validate_data(df):
    return {'rows':len(df),'missing_by_column':df.isna().sum().to_dict(),'duplicate_rows':int(df.duplicated().sum()),'invalid_timestamps':int(pd.to_datetime(df.timestamp,errors='coerce').isna().sum()),'negative_energy':int((pd.to_numeric(df.energy_consumption_kwh,errors='coerce')<0).sum())}
