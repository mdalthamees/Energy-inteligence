def recommendations(df):
    if df.empty:return []
    x=df.copy(); x['hour']=x.timestamp.dt.hour; avg=x.energy_consumption_kwh.mean(); night=x[x.hour.between(0,5)].energy_consumption_kwh.mean(); peak=x[x.hour.between(18,21)].energy_consumption_kwh.mean(); out=[]
    if peak>avg*1.15: out.append({'title':'Review evening peak demand','issue':f'18:00–21:00 average is {peak:.2f} kWh vs overall {avg:.2f} kWh.','action':'Shift flexible loads to lower-demand periods where operationally practical.','priority':'High','impact':'Potential reduction; quantify after a controlled trial.'})
    if night>avg*1.1: out.append({'title':'Investigate overnight baseload','issue':f'00:00–05:00 average is {night:.2f} kWh.','action':'Check schedules and standby equipment during unoccupied hours.','priority':'Medium','impact':'Potential avoidable usage; validate against operating hours.'})
    if not out: out.append({'title':'Maintain current consumption profile','issue':'No strong peak/night pattern was identified by these simple rules.','action':'Continue monitoring and review the profile monthly.','priority':'Low','impact':'No savings estimate made.'})
    return out
