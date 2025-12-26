from robocorp.tasks import task

from lib import WorkItems

import logging

@task
def consume_traffic_data():
    try:
        """Inhuman Insurance, Inc. Artificial Intelligence System automation.
        Consumes traffic data work items."""
        logging.basicConfig(level=logging.INFO)
        logging.info("Processing traffic data work items...")
        WorkItems.process_traffic_data()
        logging.info("Successfully processed traffic data work items.")
    except Exception:
        logging.exception("An error occurred during traffic data consumption.")
        raise