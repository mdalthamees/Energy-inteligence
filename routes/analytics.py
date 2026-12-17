from flask import Blueprint, current_app, render_template
from routes.dashboard import get_data
from services.analytics_engine import daily_totals,monthly_totals,summarize,time_breakdown
bp=Blueprint('analytics',__name__)
@bp.get('/analytics')
def analytics():
 df=get_data()
 return render_template(
  'analytics.html',
  active='analytics',
  stats=summarize(df),
  breakdown=time_breakdown(df) if not df.empty else {},
  daily_trend=daily_totals(df),
  monthly_trend=monthly_totals(df),
  consumption_values=df.energy_consumption_kwh.round(2).tolist() if not df.empty else [],
  rows=len(df),
  start_date=df.timestamp.min().strftime('%d %b %Y') if not df.empty else 'No data',
  end_date=df.timestamp.max().strftime('%d %b %Y') if not df.empty else 'No data',
 )
