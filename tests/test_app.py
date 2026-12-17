import pandas as pd
from app import create_app
from services.data_cleaner import clean_data
from services.cost_engine import calculate_cost
from services.sustainability_engine import calculate_emissions
from services.analytics_engine import daily_totals, monthly_totals, summarize
from ml.model_evaluation import evaluate

def test_routes():
 app=create_app({'TESTING':True}); c=app.test_client()
 for path in ['/','/analytics','/forecasting','/anomalies','/optimization','/reports']:
  assert c.get(path).status_code==200

def test_cleaning():
 d=pd.DataFrame({'timestamp':['2024-01-01','2024-01-01','bad'],'energy_consumption_kwh':[1,2,3]})
 out,log=clean_data(d); assert len(out)==1 and log['duplicate_timestamps_removed']==1

def test_calculators():
 assert calculate_cost(10,5)==50
 assert calculate_emissions(10,.5)==5

def test_summary_and_metrics():
 d=pd.DataFrame({'timestamp':pd.date_range('2024-01-01',periods=3,freq='h'),'energy_consumption_kwh':[1,2,3]})
 assert summarize(d)['total']==6
 assert evaluate([1,2],[1,2])['MAE']==0

def test_daily_and_monthly_totals_are_chronological():
 d=pd.DataFrame({
     'timestamp':pd.to_datetime(['2025-01-01 01:00','2024-12-31 23:00','2025-01-01 00:00']),
     'energy_consumption_kwh':[3,2,1],
 })
 assert daily_totals(d)==[
     {'date':'2024-12-31','kwh':2.0},
     {'date':'2025-01-01','kwh':4.0},
 ]
 assert monthly_totals(d)==[
     {'month':'Dec 2024','kwh':2.0},
     {'month':'Jan 2025','kwh':4.0},
 ]
