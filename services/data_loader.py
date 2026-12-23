from pathlib import Path
import re
import pandas as pd

REQUIRED = ['timestamp', 'energy_consumption_kwh']


def allowed_file(name):
    return Path(name).suffix.lower() in {'.csv', '.xlsx', '.xls'}


def _find_column(columns, candidates):
    for candidate in candidates:
        if candidate in columns:
            return candidate
    for column in columns:
        normalized = re.sub(r'[^a-z0-9]+', ' ', str(column).lower())
        words = normalized.split()
        if any(candidate in normalized for candidate in candidates):
            return column
    return None


def load_dataset(path, sheet_name=0):
    path = Path(path)
    if path.suffix.lower() == '.csv':
        df = pd.read_csv(path)
    elif path.suffix.lower() in {'.xlsx', '.xls'}:
        df = pd.read_excel(path, sheet_name=sheet_name)
    else:
        raise ValueError('Unsupported file type. Upload CSV or Excel.')

    df.columns = [str(c).strip().lower().replace(' ', '_') for c in df.columns]
    columns = list(df.columns)

    timestamp_aliases = ('timestamp', 'datetime', 'date_time', 'date', 'time', 'reading_time', 'meter_date')
    timestamp_column = _find_column(columns, timestamp_aliases)
    consumption_aliases = (
        'energy_consumption_kwh', 'electricity_consumption', 'energy_consumption',
        'electricity_usage', 'energy_usage', 'consumption_kwh', 'power_consumption',
        'units_consumed', 'kwh',
    )
    consumption_column = _find_column(columns, consumption_aliases)

    if timestamp_column is None:
        raise ValueError('Missing a timestamp or date column. Include one of: timestamp, date, datetime, or reading time.')
    if consumption_column is None:
        raise ValueError('Missing an electricity consumption column. Include Kilowatt-hours (kWh), consumption, usage, or energy consumption.')

    df = df.rename(columns={
        timestamp_column: 'timestamp',
        consumption_column: 'energy_consumption_kwh',
    })

    cost_column = _find_column(columns, ('electricity_cost', 'energy_cost', 'total_cost', 'amount', 'bill_amount', 'cost'))
    renewable_column = _find_column(columns, ('renewable_energy_kwh', 'renewable_consumption_kwh', 'renewable_kwh'))
    renewable_percent_column = _find_column(columns, ('renewable_percentage', 'renewable_percent', 'renewable_share'))
    factor_column = _find_column(columns, ('carbon_factor', 'emission_factor', 'co2_factor', 'carbon_dioxide_factor'))

    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df['energy_consumption_kwh'] = pd.to_numeric(df['energy_consumption_kwh'], errors='coerce')
    for source, canonical in (
        (cost_column, 'electricity_cost'),
        (renewable_column, 'renewable_energy_kwh'),
        (renewable_percent_column, 'renewable_percentage'),
        (factor_column, 'carbon_emission_factor'),
    ):
        if source is not None:
            df[canonical] = pd.to_numeric(df[source], errors='coerce')

    for c in ['power_demand_kw', 'voltage', 'current', 'temperature', 'humidity']:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors='coerce')

    df = df.dropna(subset=['timestamp', 'energy_consumption_kwh']).sort_values('timestamp').reset_index(drop=True)
    if df.empty:
        raise ValueError('The file contains no usable timestamp and Kilowatt-hour records.')
    if (df['energy_consumption_kwh'] < 0).any():
        raise ValueError('Negative energy values found. Correct these records before analysis.')
    return df
