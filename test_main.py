import pytest
from pollution import process_sensor_data

def test_process_sensor_data():
    sensor_data = [
        {'sensor_id': 101, 'value': 45.5, 'status': 'ok'},
        {'sensor_id': 102, 'value': -10,  'status': 'ok'},
        {'sensor_id': 103, 'value': 52.1, 'status': 'ok'},
        {'sensor_id': 101, 'value': 46.2, 'status': 'ok'},
        {'sensor_id': 104, 'value': 99.9, 'status': 'error'},
    ]

    avg, rep = process_sensor_data(sensor_data)

    # ✅ Correct expected average
    assert pytest.approx(avg, rel=1e-5) == 47.93333333333334
    assert "Calculated Average" not in rep  # main() prints that, not process_sensor_data
    assert "Environmental Report" in rep
    # The bug: str + float should still cause a TypeError unless you fixed it
