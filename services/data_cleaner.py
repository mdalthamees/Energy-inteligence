import pandas as pd
def clean_data(df):
    out=df.copy(); before=len(out); out['timestamp']=pd.to_datetime(out.timestamp,errors='coerce'); out['energy_consumption_kwh']=pd.to_numeric(out.energy_consumption_kwh,errors='coerce')
    invalid=int(out[['timestamp','energy_consumption_kwh']].isna().any(axis=1).sum()); negative=int((out.energy_consumption_kwh<0).sum()); duplicate=int(out.duplicated(subset=['timestamp']).sum())
    out=out.dropna(subset=['timestamp','energy_consumption_kwh']); out=out[out.energy_consumption_kwh>=0]; out=out.drop_duplicates(subset=['timestamp'],keep='first').sort_values('timestamp')
    return out.reset_index(drop=True), {'input_rows':before,'invalid_rows_removed':invalid,'negative_rows_removed':negative,'duplicate_timestamps_removed':duplicate,'output_rows':len(out)}
