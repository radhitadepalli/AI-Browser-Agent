import csv
import os

CSV_FILE = "internships.csv"


def initialize_csv():

    if not os.path.exists(CSV_FILE):

        with open(
            CSV_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Company",
                "Job Title",
                "Location",
                "URL"
            ])


def save_job(company, title, location, url):

    with open(
        CSV_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            company,
            title,
            location,
            url
        ])