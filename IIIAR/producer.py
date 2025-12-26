from robocorp.tasks import task
from RPA.Tables import Tables

import logging
import os

from lib import API
from lib import DataManipulation

table = Tables()
out_traffic_file_csv = os.getenv("TRAFFIC_OUTPUT_FILE_CSV")
@task
def produce_traffic_data():
    """Inhuman Insurance, Inc. Artificial Intelligence System automation.
    Produces traffic data work items."""
    logging.basicConfig(level=logging.INFO)
    try:
        logging.info("Downloading traffic data...")
        API.download_traffic_data()
        logging.info("Successfully downloaded traffic data.")
        logging.info("Loading traffic data as table...")
        traffic_data = DataManipulation.load_traffic_data_as_table()
        logging.info("Successfully loaded traffic data as table.")
        logging.info("Writing traffic data to CSV...")
        table.write_table_to_csv(traffic_data, out_traffic_file_csv)
        logging.info(f"Successfully wrote traffic data to {out_traffic_file_csv}.")
        logging.info("Filtering and sorting traffic data...")
        filtered_data = DataManipulation.filter_and_sort_traffic_data(traffic_data)
        logging.info("Successfully filtered and sorted traffic data.")
        logging.info("Getting latest data by country...")
        filtered_data = DataManipulation.get_latest_data_by_country(filtered_data)
        logging.info("Successfully got latest data by country.")
        logging.info("Creating work item payloads...")
        payloads = DataManipulation.create_work_item_payloads(filtered_data)
        logging.info("Successfully created work item payloads.")
        logging.info("Saving work item payloads...")
        DataManipulation.save_work_item_payloads(payloads)
        logging.info("Successfully created and saved work item payloads.")
    except Exception:
        logging.exception("An error occurred during traffic data production.")
        raise