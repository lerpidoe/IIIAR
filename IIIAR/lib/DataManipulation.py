from robocorp import workitems

from RPA.JSON import JSON
from RPA.Tables import Tables
import os

json = JSON()
table = Tables()
country_key = os.getenv("country_key")
json_file = os.getenv("TRAFFIC_OUTPUT_FILE")
rate_key = os.getenv("rate_key")
max_rate = float(os.getenv("max_rate"))
gender_key = os.getenv("gender_key")
both_genders = os.getenv("both_genders")
year_key = os.getenv("year_key")

def load_traffic_data_as_table():
    """Loads traffic data from a JSON file and converts it into a table."""
    json_data = json.load_json_from_file(json_file)
    table_from_json = table.create_table(json_data["value"])
    return table_from_json

def filter_and_sort_traffic_data(data):
    """Filters and sorts the traffic data table based on environment variables."""
    table.filter_table_by_column(data, rate_key, "<", max_rate)
    table.filter_table_by_column(data, gender_key, "==", both_genders)
    table.sort_table_by_column(data, year_key, False)
    return data

def get_latest_data_by_country(data):
    """Gets the latest traffic data entry for each country."""
    data = table.group_table_by_column(data, country_key)
    latest_data_by_country = []
    for group in data:
        first_row = table.pop_table_row(group)
        latest_data_by_country.append(first_row)
    return latest_data_by_country

def create_work_item_payloads(traffic_data):
    """Creates work item payloads from the traffic data."""
    payloads = []
    for row in traffic_data:
        payload = dict(
            country=row[country_key],
            year=row[year_key],
            rate=row[rate_key],
        )
        payloads.append(payload)
    return payloads

def save_work_item_payloads(payloads):
    """Saves the work item payloads."""
    for payload in payloads:
        variables = dict(traffic_data=payload)
        workitems.outputs.create(variables)