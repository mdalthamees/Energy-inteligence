from flask import Blueprint, current_app, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from services.data_loader import load_dataset, allowed_file
from services.analytics_engine import summarize
import pandas as pd
bp=Blueprint('dashboard',__name__)
def get_data():
    path=current_app.config.get('ACTIVE_DATASET', current_app.config['SAMPLE_FILE'])
    try: return load_dataset(path)
    except Exception: return pd.DataFrame()
@bp.get('/')
@bp.get('/overview')
def overview():
    df=get_data(); stats=summarize(df) if not df.empty else {}
    return render_template('dashboard.html', active='overview', stats=stats, demo=not bool(current_app.config.get('ACTIVE_DATASET')), rows=len(df))
@bp.post('/upload')
def upload():
    f=request.files.get('dataset')
    if not f or not f.filename: flash('Choose a CSV or Excel file first.','warning'); return redirect(url_for('dashboard.overview'))
    if not allowed_file(f.filename): flash('Only CSV, XLSX and XLS files are supported.','danger'); return redirect(url_for('dashboard.overview'))
    name=secure_filename(f.filename)
    if not name: flash('Invalid filename.','danger'); return redirect(url_for('dashboard.overview'))
    path=current_app.config['UPLOAD_FOLDER']/name; f.save(path)
    try:
        df=load_dataset(path)
        if df.empty: raise ValueError('The file contains no usable rows.')
        current_app.config['ACTIVE_DATASET']=path
        flash(f'Loaded {len(df):,} records from {name}.','success')
    except Exception as e:
        path.unlink(missing_ok=True); flash(str(e),'danger')
    return redirect(url_for('dashboard.overview'))
@bp.get('/reset-demo')
def reset_demo():
    current_app.config.pop('ACTIVE_DATASET',None); flash('Returned to clearly labelled synthetic demo data.','info'); return redirect(url_for('dashboard.overview'))
