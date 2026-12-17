import pandas as pd
from sklearn.ensemble import IsolationForest
def detect_anomalies(df):
    x=df.copy(); s=x.energy_consumption_kwh; q1,q3=s.quantile(.25),s.quantile(.75); iqr=q3-q1
    x['lower_bound']=max(0,float(q1-1.5*iqr)); x['upper_bound']=float(q3+1.5*iqr); x['anomaly']=(s<x.lower_bound)|(s>x.upper_bound)
    if len(x)>=30:
        iso=IsolationForest(contamination='auto',random_state=42); iso_flag=iso.fit_predict(x[['energy_consumption_kwh']])==-1; x['isolation_flag']=iso_flag
        x['anomaly']=x['anomaly']|x['isolation_flag']
    x['severity']=x.apply(lambda r:'High' if r.energy_consumption_kwh>q3+3*iqr else ('Medium' if r.anomaly else 'Normal'),axis=1)
    return x[x.anomaly][['timestamp','energy_consumption_kwh','severity']].to_dict('records')
