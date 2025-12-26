from RPA.HTTP import HTTP
import os

http = HTTP()

def download_traffic_data():
    """Downloads traffic data from a specified URL and saves it to a target file."""
    url = os.getenv("TRAFFIC_DATA_URL")
    target_file = os.getenv("TRAFFIC_OUTPUT_FILE")
    http.download(
        url,
        target_file=target_file,
        overwrite=True,
    )