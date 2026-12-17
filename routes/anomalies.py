from flask import Blueprint,render_template
from routes.dashboard import get_data
from ml.anomaly_detection import detect_anomalies
bp=Blueprint('anomalies',__name__)
@bp.get('/anomalies')
def anomalies():
 try: results=detect_anomalies(get_data())
 except Exception: results=[]
 return render_template('anomalies.html',active='anomalies',results=results)
