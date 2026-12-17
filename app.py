from flask import Flask, render_template
from config import Config
from routes.dashboard import bp as dashboard_bp
from routes.analytics import bp as analytics_bp
from routes.forecasting import bp as forecasting_bp
from routes.anomalies import bp as anomalies_bp
from routes.optimization import bp as optimization_bp
from routes.reports import bp as reports_bp

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if test_config: app.config.update(test_config)
    for folder in (app.config['UPLOAD_FOLDER'], app.config['PROCESSED_FOLDER']): folder.mkdir(parents=True, exist_ok=True)
    for bp in (dashboard_bp, analytics_bp, forecasting_bp, anomalies_bp, optimization_bp, reports_bp): app.register_blueprint(bp)
    @app.errorhandler(413)
    def too_large(_): return render_template('error.html', message='File is too large. Maximum upload size is 16 MB.'), 413
    @app.errorhandler(404)
    def not_found(_): return render_template('error.html', message='The requested page was not found.'), 404
    return app

app = create_app()
if __name__ == '__main__': app.run(debug=True)
