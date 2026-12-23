import math
from flask import Blueprint, flash, render_template, request
from routes.dashboard import get_data
from ml.optimization import recommendations
from services.analytics_engine import daily_totals, monthly_totals, summarize, time_breakdown
from services.cost_engine import calculate_cost_analysis
from services.sustainability_engine import calculate_sustainability
bp = Blueprint('optimization', __name__)


def _read_number(field, label, default=None, maximum=None):
    raw_value = request.form.get(field, '').strip()
    if not raw_value:
        if default is not None:
            return default
        raise ValueError(f'Enter {label}.')
    try:
        value = float(raw_value)
    except ValueError as exc:
        raise ValueError(f'{label.capitalize()} must be a number.') from exc
    if not math.isfinite(value) or value < 0:
        raise ValueError(f'{label.capitalize()} must be a finite, non-negative number.')
    if maximum is not None and value > maximum:
        raise ValueError(f'{label.capitalize()} cannot exceed {maximum}.')
    return value


def _has_uploaded_cost(df):
    return 'electricity_cost' in df.columns and df['electricity_cost'].notna().any()


def _has_uploaded_emission_factor(df):
    return 'carbon_emission_factor' in df.columns and df['carbon_emission_factor'].notna().any()


@bp.get('/optimization')
def optimization():
    df = get_data()
    has_data = not df.empty
    return render_template(
        'optimization.html',
        active='optimization',
        recs=recommendations(df),
        has_data=has_data,
        stats=summarize(df) if has_data else {},
        breakdown=time_breakdown(df) if has_data else {},
        daily_trend=daily_totals(df, periods=30),
        monthly_trend=monthly_totals(df, periods=12),
    )


@bp.route('/cost-analysis', methods=['GET', 'POST'])
def cost_analysis():
    df = get_data()
    has_cost_data = _has_uploaded_cost(df)
    cost = calculate_cost_analysis(df) if has_cost_data else None
    tariff = None
    savings_rate = 15.0

    if request.method == 'POST':
        try:
            tariff = _read_number('tariff', 'the electricity tariff') if request.form.get('tariff', '').strip() else None
            savings_rate = _read_number('savings_rate', 'the potential savings percentage', default=15.0, maximum=100)
            if not has_cost_data and tariff is None:
                raise ValueError('Enter an electricity tariff to calculate expenditure.')
            cost = calculate_cost_analysis(df, tariff=tariff, savings_rate=savings_rate / 100)
        except ValueError as exc:
            cost = None
            flash(str(exc), 'danger')

    return render_template(
        'cost_analysis.html',
        active='cost',
        cost=cost,
        tariff=tariff,
        savings_rate=savings_rate,
        has_data=not df.empty,
        has_cost_data=has_cost_data,
    )


@bp.route('/sustainability', methods=['GET', 'POST'])
def sustainability():
    df = get_data()
    has_factor_data = _has_uploaded_emission_factor(df)
    emissions = calculate_sustainability(df) if has_factor_data else None
    factor = None
    savings_rate = 15.0

    if request.method == 'POST':
        try:
            factor = _read_number('factor', 'the Carbon Dioxide emission factor') if request.form.get('factor', '').strip() else None
            savings_rate = _read_number('savings_rate', 'the potential savings percentage', default=15.0, maximum=100)
            if not has_factor_data and factor is None:
                raise ValueError('Enter a Carbon Dioxide emission factor to calculate sustainability metrics.')
            emissions = calculate_sustainability(df, factor=factor, savings_rate=savings_rate / 100)
        except ValueError as exc:
            emissions = None
            flash(str(exc), 'danger')

    return render_template(
        'sustainability.html',
        active='sustainability',
        emissions=emissions,
        factor=factor,
        savings_rate=savings_rate,
        has_data=not df.empty,
        has_factor_data=has_factor_data,
    )
