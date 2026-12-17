from flask import Blueprint, current_app, send_file
from routes.dashboard import get_data
from services.analytics_engine import summarize
from services.report_generator import pdf_report,excel_report
bp=Blueprint('reports',__name__)
@bp.get('/reports')
def reports(): return __import__('flask').render_template('reports.html',active='reports')
@bp.get('/reports/pdf')
def pdf():
 df=get_data(); return send_file(pdf_report(summarize(df),len(df)),mimetype='application/pdf',as_attachment=True,download_name='energy_intelligence_report.pdf')
@bp.get('/reports/excel')
def excel():
 df=get_data(); return send_file(excel_report(df,summarize(df)),mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',as_attachment=True,download_name='energy_intelligence_report.xlsx')
@bp.get('/reports/csv')
def csv(): return send_file(current_app.config.get('ACTIVE_DATASET',current_app.config['SAMPLE_FILE']),mimetype='text/csv',as_attachment=True,download_name='energy_data.csv')
