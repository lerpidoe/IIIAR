from robocorp import workitems
import os
import requests

def process_traffic_data():
    """Processes traffic data work items."""
    for item in workitems.inputs:
        traffic_data = item.payload["traffic_data"]
        if len(traffic_data["country"]) == 3:
            status, return_json = post_traffic_data_to_sales_system(traffic_data)
            if status == 200:
                item.done()
            else:
                item.fail(
                    exception_type="APPLICATION",
                    code="TRAFFIC_DATA_POST_FAILED",
                    message=return_json["message"],
                )
        else:
            item.fail(
                exception_type="BUSINESS",
                code="INVALID_TRAFFIC_DATA",
                message=item.payload,
            )

def post_traffic_data_to_sales_system(traffic_data):
    """Posts the traffic data to the sales system (simulated)."""
    url = os.getenv("SALES_SYSTEM_URL")
    response = requests.post(url, json=traffic_data)
    return response.status_code, response.json()