import random
import time
import pandas as pd
from datetime import datetime

from aqi_classifier import classify_aqi
from logger import create_file

create_file()

while True:

    temperature = round(random.uniform(20, 40), 2)

    humidity = round(random.uniform(30, 80), 2)

    gas = random.randint(50, 400)

    status = classify_aqi(gas)

    alert = "YES" if gas > 250 else "NO"

    timestamp = datetime.now()

    row = [
        timestamp,
        temperature,
        humidity,
        gas,
        status,
        alert
    ]

    df = pd.DataFrame([row])

    df.to_csv(
        "../data/air_quality_logs.csv",
        mode="a",
        header=False,
        index=False
    )

    print(
        f"Temp:{temperature}°C "
        f"Humidity:{humidity}% "
        f"Gas:{gas} "
        f"Status:{status}"
    )

    time.sleep(5)