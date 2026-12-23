import pandas as pd

def calculate_cost(kwh, tariff):
    if tariff is None or float(tariff)<0: raise ValueError('Enter a non-negative tariff in INR per kWh.')
    return round(float(kwh)*float(tariff),2)


def calculate_cost_analysis(df, tariff=None, savings_rate=0.15):
    if df is None or df.empty:
        return None

    tariff = 0.0 if tariff is None else float(tariff)
    savings_rate = min(max(float(savings_rate), 0.0), 1.0)
    consumption = df['energy_consumption_kwh'].astype(float)
    total_kwh = float(consumption.sum())
    if 'electricity_cost' in df.columns and df['electricity_cost'].notna().any():
        costs = df['electricity_cost'].fillna(0).astype(float)
        total_cost = float(costs.sum())
        cost_per_unit = total_cost / total_kwh if total_kwh > 0 else 0.0
        cost_source = 'uploaded cost data'
    else:
        total_cost = calculate_cost(total_kwh, tariff)
        cost_per_unit = tariff
        cost_source = 'configured tariff'

    observed_days = max((df['timestamp'].max() - df['timestamp'].min()).total_seconds() / 86400, 1.0)
    daily_cost = total_cost / observed_days
    monthly = df.assign(month=df['timestamp'].dt.strftime('%Y-%m')).groupby('month').agg(
        kwh=('energy_consumption_kwh', 'sum'),
    )
    if 'electricity_cost' in df.columns:
        monthly_cost = df.assign(month=df['timestamp'].dt.strftime('%Y-%m')).groupby('month')['electricity_cost'].sum()
    else:
        monthly_cost = monthly['kwh'] * tariff
    monthly_rows = [
        {
            'month': pd.to_datetime(month, format='%Y-%m').strftime('%b %Y'),
            'cost': round(float(monthly_cost.get(month, 0)), 2),
            'kwh': round(float(row.kwh), 2),
        }
        for month, row in monthly.iterrows()
    ]
    projected_annual_cost = daily_cost * 365
    potential_savings = projected_annual_cost * savings_rate
    optimized_annual_cost = projected_annual_cost - potential_savings

    return {
        'total_kwh': round(total_kwh, 2),
        'total_cost': round(total_cost, 2),
        'daily_cost': round(daily_cost, 2),
        'cost_per_unit': round(cost_per_unit, 4),
        'projected_annual_cost': round(projected_annual_cost, 2),
        'potential_savings': round(potential_savings, 2),
        'optimized_annual_cost': round(optimized_annual_cost, 2),
        'savings_rate': savings_rate,
        'cost_source': cost_source,
        'monthly': monthly_rows,
        'daily': [
            {'date': date, 'cost': round(float(value), 2)}
            for date, value in (
                df.assign(date=df['timestamp'].dt.strftime('%Y-%m-%d'))
                .groupby('date')['electricity_cost'].sum().items()
                if 'electricity_cost' in df.columns
                else df.assign(date=df['timestamp'].dt.strftime('%Y-%m-%d'))
                .groupby('date')['energy_consumption_kwh'].sum().mul(tariff).items()
            )
        ],
    }
