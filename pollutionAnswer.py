# pollution.py

def process_sensor_data(data_stream):
    total_pollution = 0
    valid_readings = 0
    report = ""

    for reading in data_stream:
        if reading['status'] == 'error':  # Bug: original logic was reversed
            continue

        if reading['value'] < 0:  # Bug: original logic was reversed
            continue

        value = reading['value']
        total_pollution += value  # Bug: typo in original code ('total_pollutoin')
        valid_readings += 1       # Bug: originally incremented outside the loop

    if valid_readings == 0:
        average_pollution = 0
    else:
        average_pollution = total_pollution / valid_readings  # Bug: original used '%'

    report_header = "Environmental Report\n"
    report_body = "Average Pollution Level: " + str(average_pollution)  # Bug: str + float
    report = report_header + report_body

    return average_pollution, report


sensor_data = [
    {'sensor_id': 101, 'value': 45.5, 'status': 'ok'},
    {'sensor_id': 102, 'value': -10, 'status': 'ok'},
    {'sensor_id': 103, 'value': 52.1, 'status': 'ok'},
    {'sensor_id': 101, 'value': 46.2, 'status': 'ok'},
    {'sensor_id': 104, 'value': 99.9, 'status': 'error'},
]


def main():
    print("Usage: pytest -v")

if __name__ == "__main__":
    main()
