def calculate_emissions(kwh, factor):
    if factor is None or float(factor)<0: raise ValueError('Enter a non-negative emission factor in kg CO2e per kWh.')
    return round(float(kwh)*float(factor),3)
