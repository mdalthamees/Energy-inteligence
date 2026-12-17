def calculate_cost(kwh, tariff):
    if tariff is None or float(tariff)<0: raise ValueError('Enter a non-negative tariff in INR per kWh.')
    return round(float(kwh)*float(tariff),2)
