from io import BytesIO
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

def pdf_report(stats, rows):
    buf=BytesIO(); doc=SimpleDocTemplate(buf,pagesize=A4); st=getSampleStyleSheet(); story=[Paragraph('Energy Intelligence – Analysis Report',st['Title']),Spacer(1,16),Paragraph(f'Dataset records: {rows}',st['Normal']),Spacer(1,12)]
    data=[['Metric','Value']]+[[k,str(v)] for k,v in stats.items() if not isinstance(v,dict)]
    t=Table(data); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#173b31')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.4,colors.grey),('PADDING',(0,0),(-1,-1),7)])); story.append(t); doc.build(story); buf.seek(0); return buf

def excel_report(df, stats):
    wb=Workbook(); ws=wb.active; ws.title='Executive Summary'; ws.append(['Energy Intelligence – Summary']); ws.append(['Metric','Value'])
    for k,v in stats.items():
        if not isinstance(v,dict): ws.append([k,v])
    raw=wb.create_sheet('Processed Data')
    for row in [list(df.columns)]+df.astype(str).values.tolist(): raw.append(row)
    for sh in wb:
        sh.freeze_panes='A2'; sh.auto_filter.ref=sh.dimensions
        for c in sh[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='173B31')
        for col in sh.columns:
            letter=col[0].column_letter; sh.column_dimensions[letter].width=min(28,max(12,max(len(str(c.value or '')) for c in col)+2))
    buf=BytesIO(); wb.save(buf); buf.seek(0); return buf
