import pandas as pd, numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from services.feature_engineering import make_features
from ml.model_evaluation import evaluate
FEATURES=['hour','day','dayofweek','month','is_weekend','lag_1','lag_24','lag_168','rolling_24']
def run_forecast(df, horizon=24):
    x=make_features(df)
    if len(x)<80: raise ValueError('Forecasting needs at least 80 usable hourly observations after feature creation.')
    split=max(int(len(x)*.8),len(x)-min(24*7,max(12,len(x)//5)))
    train,test=x.iloc[:split],x.iloc[split:]
    if len(test)<2: raise ValueError('Not enough held-out observations for chronological evaluation.')
    models={'Linear Regression':LinearRegression(),'Random Forest':RandomForestRegressor(n_estimators=120,max_depth=10,random_state=42,n_jobs=-1),'Gradient Boosting':GradientBoostingRegressor(random_state=42)}
    metrics={}; fitted={}
    for name,m in models.items():
        m.fit(train[FEATURES],train.energy_consumption_kwh); pred=m.predict(test[FEATURES]); metrics[name]=evaluate(test.energy_consumption_kwh,pred); fitted[name]=(m,pred)
    best=min(metrics,key=lambda k:metrics[k]['MAE']); model=fitted[best][0]
    # Recursive hourly forecasts use only prior observed/predicted values.
    hist=df.sort_values('timestamp').copy().reset_index(drop=True); future=[]
    for _ in range(int(horizon)):
        last=hist.iloc[-1]; ts=last.timestamp+pd.Timedelta(hours=1); vals=hist.energy_consumption_kwh
        row={'hour':ts.hour,'day':ts.day,'dayofweek':ts.dayofweek,'month':ts.month,'is_weekend':int(ts.dayofweek>=5),'lag_1':vals.iloc[-1],'lag_24':vals.iloc[-24] if len(vals)>=24 else vals.iloc[-1],'lag_168':vals.iloc[-168] if len(vals)>=168 else vals.iloc[-1],'rolling_24':vals.tail(24).mean()}
        y=max(0,float(model.predict(pd.DataFrame([row])[FEATURES])[0])); future.append({'timestamp':ts,'forecast_kwh':y}); hist.loc[len(hist)]={'timestamp':ts,'energy_consumption_kwh':y}
    return {'best_model':best,'metrics':metrics,'actual':[round(float(v),3) for v in test.energy_consumption_kwh],'predicted':[round(float(v),3) for v in fitted[best][1]],'forecast':future}
