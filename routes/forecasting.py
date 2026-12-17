from flask import Blueprint, render_template, request, flash
from routes.dashboard import get_data
from ml.forecasting import run_forecast
from services.analytics_engine import daily_totals,summarize
bp=Blueprint('forecasting',__name__)
@bp.route('/forecasting',methods=['GET','POST'])
def forecasting():
 df=get_data()
 stats=summarize(df)
 result=None
 if request.method=='POST':
  try:
   horizon=int(request.form.get('horizon',24))
   if horizon<1: raise ValueError('Forecast horizon must be at least one hour.')
   result=run_forecast(df,horizon)
  except Exception as e: flash(str(e),'warning')
  if result:
   forecast_values=[point['forecast_kwh'] for point in result['forecast']]
   if forecast_values:
    result['forecast_summary']={
     'steps':len(forecast_values),
     'total':round(sum(forecast_values),2),
     'average':round(sum(forecast_values)/len(forecast_values),2),
     'minimum':round(min(forecast_values),2),
     'maximum':round(max(forecast_values),2),
    }
 return render_template(
  'forecasting.html',
  active='forecasting',
  result=result,
  stats=stats,
  rows=len(df),
  history_trend=daily_totals(df,30),
  start_date=df.timestamp.min().strftime('%d %b %Y') if not df.empty else 'No data',
  end_date=df.timestamp.max().strftime('%d %b %Y') if not df.empty else 'No data',
 )
