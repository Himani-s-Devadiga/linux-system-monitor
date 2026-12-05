import pytest
from unittest.mock import patch
from src.monitor import check_thresholds


@pytest.mark.parametrize(
    "cpu_usage, expected_alert",
    [
        (75, "NORMAL"),
        (80, "WARNING"),
        (85, "WARNING"),
        (95, "CRITICAL"),
        (97, "CRITICAL"),
    ]
)
def test_threshold_alert(cpu_usage, expected_alert):

    metrics = {
        "cpu": cpu_usage,
        "memory": 50,
        "disk": 40
    }

    with patch("src.monitor.logging"):
        with patch("builtins.print") as mock_print:
            check_thresholds(metrics)

    output = " ".join(
        str(call) for call in mock_print.call_args_list
    )

    assert expected_alert in output
