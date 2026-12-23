import pandas as pd

def calculate_emissions(kwh, factor):
    if factor is None or float(factor)<0: raise ValueError('Enter a non-negative emission factor in kg CO2e per kWh.')
    return round(float(kwh)*float(factor),3)


def calculate_sustainability(df, factor=None, savings_rate=0.15):
    if df is None or df.empty:
        return None
    if 'carbon_emission_factor' in df.columns and df['carbon_emission_factor'].notna().any():
        factor = float(df['carbon_emission_factor'].dropna().mean())
        factor_source = 'uploaded emission factor'
    elif factor is None:
        factor = 0.0
        factor_source = 'not configured'
    else:
        factor_source = 'configured factor'
    factor = float(factor)
    if factor < 0:
        raise ValueError('Enter a non-negative carbon emission factor.')

    kwh = df['energy_consumption_kwh'].astype(float)
    total_kwh = float(kwh.sum())
    emissions = kwh * factor
    current_emissions = float(emissions.sum())
    observed_days = max((df['timestamp'].max() - df['timestamp'].min()).total_seconds() / 86400, 1.0)
    daily_emissions = current_emissions / observed_days
    annual_emissions = daily_emissions * 365
    avoided_kwh = total_kwh * min(max(float(savings_rate), 0.0), 1.0)
    avoided_emissions = avoided_kwh * factor
    optimized_emissions = max(current_emissions - avoided_emissions, 0.0)
    optimized_annual_emissions = max(annual_emissions - avoided_emissions / observed_days * 365, 0.0)

    renewable_kwh = None
    renewable_percentage = None
    if 'renewable_energy_kwh' in df.columns:
        renewable_kwh = float(df['renewable_energy_kwh'].fillna(0).sum())
    elif 'renewable_percentage' in df.columns:
        shares = df['renewable_percentage'].dropna()
        if not shares.empty:
            renewable_percentage = float(shares.mean())
            renewable_kwh = total_kwh * renewable_percentage / 100.0

    monthly = df.assign(month=df['timestamp'].dt.strftime('%Y-%m')).copy()
    monthly_kwh = monthly.groupby('month')['energy_consumption_kwh'].sum()
    monthly_rows = [
        {
            'month': pd.to_datetime(month, format='%Y-%m').strftime('%b %Y'),
            'emissions': round(float(value * factor), 3),
        }
        for month, value in monthly_kwh.items()
    ]
    efficiency = (avoided_kwh / total_kwh * 100.0) if total_kwh > 0 else 0.0

    return {
        'total_emissions': round(current_emissions, 3),
        'daily_emissions': round(daily_emissions, 3),
        'annual_emissions': round(annual_emissions, 3),
        'optimized_annual_emissions': round(optimized_annual_emissions, 3),
        'avoided_emissions': round(avoided_emissions, 3),
        'potential_reduction': round(avoided_emissions, 3),
        'efficiency': round(efficiency, 2),
        'renewable_kwh': round(renewable_kwh, 2) if renewable_kwh is not None else None,
        'renewable_percentage': round(renewable_percentage, 2) if renewable_percentage is not None else None,
        'factor': factor,
        'monthly': monthly_rows,
        'daily': [
            {'date': date, 'emissions': round(float(value * factor), 3)}
            for date, value in df.assign(date=df['timestamp'].dt.strftime('%Y-%m-%d')).groupby('date')['energy_consumption_kwh'].sum().items()
        ],
        'emission_factor_source': factor_source,
    }
