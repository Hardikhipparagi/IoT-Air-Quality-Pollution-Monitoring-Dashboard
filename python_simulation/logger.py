import csv
import os

FILE_NAME = "../data/air_quality_logs.csv"

def create_file():

    if not os.path.exists(FILE_NAME):

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Timestamp",
                "Temperature",
                "Humidity",
                "Gas",
                "AQI_Status",
                "Alert"
            ])