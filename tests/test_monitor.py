import pytest
import unittest
import psutil
from unittest.mock import patch, MagicMock
from src.monitor import get_system_metrics, check_thresholds, get_top_processes


class TestSystemMetrics(unittest.TestCase):

    def test_metrics_return_valid_values(self):

        metrics = get_system_metrics()

        self.assertIn("cpu", metrics)
        self.assertIn("memory", metrics)
        self.assertIn("disk", metrics)

        self.assertGreaterEqual(metrics["cpu"], 0)
        self.assertLessEqual(metrics["cpu"], 100)

        self.assertGreaterEqual(metrics["memory"], 0)
        self.assertLessEqual(metrics["memory"], 100)

        self.assertGreaterEqual(metrics["disk"], 0)
        self.assertLessEqual(metrics["disk"], 100)

class TestThresholds(unittest.TestCase):

    @patch("src.monitor.logging")
    def test_normal_threshold(self, mock_logging):

        metrics = {
            "cpu": 75,
            "memory": 60,
            "disk": 50
        }

        with patch("builtins.print") as mock_print:
            check_thresholds(metrics)

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("NORMAL", output)

    @patch("src.monitor.logging")
    def test_warning_threshold(self, mock_logging):

        metrics = {
            "cpu": 85,
            "memory": 60,
            "disk": 50
        }

        with patch("builtins.print") as mock_print:
            check_thresholds(metrics)

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("WARNING", output)

    @patch("src.monitor.logging")
    def test_critical_threshold(self, mock_logging):

        metrics = {
            "cpu": 97,
            "memory": 60,
            "disk": 50
        }

        with patch("builtins.print") as mock_print:
            check_thresholds(metrics)

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

      
    @patch("src.monitor.logging")
    def test_warning_boundary(self, mock_logging):

        metrics = {
            "cpu": 80,
            "memory": 50,
            "disk": 40
        }

        with patch("builtins.print") as mock_print:
            check_thresholds(metrics)

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("WARNING", output)

    @patch("src.monitor.logging")
    def test_critical_boundary(self, mock_logging):

        metrics = {
            "cpu": 95,
            "memory": 50,
            "disk": 40
        }

        with patch("builtins.print") as mock_print:
            check_thresholds(metrics)

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("CRITICAL", output)

class TestProcessReliability(unittest.TestCase):

    @patch("src.monitor.psutil.process_iter")
    def test_terminated_process_is_skipped(self, mock_process_iter):

        process = MagicMock()
        process.info = {
            "pid": 123,
            "name": "terminated-process"
        }

        process.memory_percent.side_effect = psutil.NoSuchProcess(123)

        mock_process_iter.return_value = [process]

        with patch("builtins.print") as mock_print:
            get_top_processes()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertNotIn("terminated-process", output)

    @patch("src.monitor.psutil.process_iter")
    def test_inaccessible_process_is_skipped(self, mock_process_iter):

        process = MagicMock()
        process.info = {
            "pid": 456,
            "name": "inaccessible-process"
        }

        process.memory_percent.side_effect = psutil.AccessDenied(456)

        mock_process_iter.return_value = [process]

        with patch("builtins.print") as mock_print:
            get_top_processes()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertNotIn("inaccessible-process", output)

    @patch("src.monitor.psutil.process_iter")
    def test_monitor_continues_after_process_error(self, mock_process_iter):

        failed_process = MagicMock()
        failed_process.info = {
            "pid": 123,
            "name": "failed-process"
        }
        failed_process.memory_percent.side_effect = psutil.NoSuchProcess(123)

        valid_process = MagicMock()
        valid_process.info = {
            "pid": 456,
            "name": "valid-process"
        }
        valid_process.memory_percent.return_value = 5.0
        valid_process.cpu_percent.return_value = 2.0

        mock_process_iter.return_value = [
            failed_process,
            valid_process
        ]

        with patch("builtins.print") as mock_print:
            get_top_processes()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("valid-process", output)
        self.assertNotIn("failed-process", output)

    @patch("src.monitor.psutil.process_iter")
    def test_cpu_sampling_is_non_blocking(self, mock_process_iter):

        process = MagicMock()
        process.info = {
            "pid": 789,
            "name": "cpu-test-process"
        }

        process.memory_percent.return_value = 5.0
        process.cpu_percent.return_value = 2.0

        mock_process_iter.return_value = [process]

        with patch("builtins.print"):
            get_top_processes()

        process.cpu_percent.assert_called_once_with(interval=None)

    @patch("src.monitor.psutil.process_iter")
    @patch("src.monitor.logging")
    def test_unexpected_error_is_logged(self, mock_logging, mock_process_iter):

        failed_process = MagicMock()
        failed_process.info = {
            "pid": 111,
            "name": "unexpected-error-process"
        }
        failed_process.memory_percent.side_effect = RuntimeError("Test error")

        valid_process = MagicMock()
        valid_process.info = {
            "pid": 222,
            "name": "valid-process"
        }
        valid_process.memory_percent.return_value = 5.0
        valid_process.cpu_percent.return_value = 2.0

        mock_process_iter.return_value = [
            failed_process,
            valid_process
        ]

        with patch("builtins.print") as mock_print:
            get_top_processes()

        output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        mock_logging.exception.assert_called_once()
        self.assertIn("valid-process", output)
        self.assertNotIn("unexpected-error-process", output)

if __name__ == "__main__":
    unittest.main()



