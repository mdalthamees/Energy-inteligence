from flask import Blueprint,render_template,request
from routes.dashboard import get_data
from ml.optimization import recommendations
from services.cost_engine import calculate_cost
from services.sustainability_engine import calculate_emissions
bp=Blueprint('optimization',__name__)
@bp.route('/optimization',methods=['GET','POST'])
def optimization():
 df=get_data(); recs=recommendations(df); cost=emissions=None; tariff=factor=None
 if request.method=='POST':
  try:
   tariff=float(request.form['tariff']); factor=float(request.form['factor']); total=float(df.energy_consumption_kwh.sum()); cost=calculate_cost(total,tariff); emissions=calculate_emissions(total,factor)
  except Exception: pass
 return render_template('optimization.html',active='optimization',recs=recs,cost=cost,emissions=emissions,tariff=tariff,factor=factor)
