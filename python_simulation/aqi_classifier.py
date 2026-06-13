def classify_aqi(gas_value):

    if gas_value < 100:
        return "Good"

    elif gas_value < 200:
        return "Moderate"

    elif gas_value < 300:
        return "Poor"

    else:
        return "Hazardous"