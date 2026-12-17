import pandas as pd

def summarize(df):
    if df.empty: return {}
    s=df.energy_consumption_kwh
    return {'total':float(s.sum()),'average':float(s.mean()),'maximum':float(s.max()),'minimum':float(s.min()),'peak':df.loc[s.idxmax(),'timestamp'].strftime('%d %b %H:%M'),'daily':df.assign(day=df.timestamp.dt.strftime('%d %b')).groupby('day').energy_consumption_kwh.sum().tail(14).to_dict(),'monthly':df.assign(month=df.timestamp.dt.strftime('%b %Y')).groupby('month').energy_consumption_kwh.sum().to_dict(),'count':len(df)}
def time_breakdown(df):
    x=df.copy(); x['hour']=x.timestamp.dt.hour; x['weekday']=x.timestamp.dt.day_name(); x['month']=x.timestamp.dt.to_period('M').astype(str); x['day_type']=x.timestamp.dt.dayofweek.map(lambda n:'Weekend' if n>=5 else 'Weekday')
    return {'hourly':x.groupby('hour').energy_consumption_kwh.mean().round(2).to_dict(),'weekday':x.groupby('weekday').energy_consumption_kwh.mean().round(2).to_dict(),'day_type':x.groupby('day_type').energy_consumption_kwh.mean().round(2).to_dict()}

def daily_totals(df, periods=14):
    if df.empty:
        return []
    daily=df.assign(date=df.timestamp.dt.strftime('%Y-%m-%d')).groupby('date').energy_consumption_kwh.sum().tail(periods)
    return [{'date':date,'kwh':round(float(value),2)} for date,value in daily.items()]

def monthly_totals(df, periods=12):
    if df.empty:
        return []
    monthly=df.assign(month=df.timestamp.dt.strftime('%Y-%m')).groupby('month').energy_consumption_kwh.sum().tail(periods)
    return [{'month':pd.to_datetime(month,format='%Y-%m').strftime('%b %Y'),'kwh':round(float(value),2)} for month,value in monthly.items()]
