# 🖥️ Linux System Monitoring & Alert Tool

A Python-based Linux system monitoring application that tracks CPU usage, memory utilization, disk usage, and resource-intensive processes. It generates threshold-based alerts, records system activity, and performs continuous monitoring.

## 📌 Project Overview

The **Linux System Monitoring & Alert Tool** is a hands-on project developed to explore Linux system administration, Python-based system monitoring, process management, automation, and software testing.

It uses the `psutil` Python library to collect system resource information, monitor processes, identify resource-intensive applications, and detect abnormal resource utilization.

## ✨ Features

- **CPU Monitoring:** Tracks current CPU utilization.
- **Memory Monitoring:** Tracks RAM utilization.
- **Disk Monitoring:** Monitors root disk usage.
- **Process Monitoring:** Displays the top 5 CPU-consuming and memory-consuming processes.
- **Threshold-Based Alerts:** Generates NORMAL, WARNING, and CRITICAL alerts based on resource usage.
- **System Logging:** Records monitoring activity and alerts in a log file.
- **Continuous Monitoring:** Automatically collects system metrics every 5 seconds.
- **Process Error Handling:** Handles inaccessible and terminated processes.
- **Error Logging:** Records unexpected process-monitoring errors.
- **Automated Testing:** Uses unittest and pytest to verify monitoring functionality.
- **Bash Automation:** Provides a shell script to launch the monitoring application.

## 🛠️ Technologies Used

- **Python 3:** Core programming language.
- **Linux (Ubuntu on WSL2):** Development and execution environment.
- **psutil:** System and process monitoring.
- **Bash:** Shell scripting and automation.
- **pytest:** Automated testing framework.
- **unittest:** Unit testing framework.
- **Git and GitHub:** Version control and project hosting.

## 📂 Project Structure

```text
linux-system-monitor/
│
├── src/
│   └── monitor.py
│
├── tests/
│   ├── test_monitor.py
│   └── test_pytest_features.py
│
├── scripts/
│   └── run_monitor.sh
│
├── reports/
│   └── sample_output.txt
│
├── docs/
│   └── project_progress.md
│
├── logs/                  # Generated runtime logs
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Himani-s-Devadiga/linux-system-monitor.git
```

### 2. Navigate to the project directory

```bash
cd linux-system-monitor
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Usage

### Run using Python

```bash
python src/monitor.py
```

### Run using the Bash script

```bash
./scripts/run_monitor.sh
```

The monitoring tool:

- Displays CPU, memory, and disk usage.
- Identifies the top 5 memory-consuming processes.
- Identifies the top 5 CPU-consuming processes.
- Generates alerts based on configured thresholds.
- Records monitoring activity in `logs/system_monitor.log`.
- Repeats monitoring every 5 seconds.

Press `Ctrl + C` to stop monitoring safely.

## 🧪 Running Tests

The project uses pytest and unittest for automated testing.

Run all tests:

```bash
python -m pytest -v
```

The test suite covers:

- CPU, memory, and disk metric validation.
- Normal, warning, and critical threshold alerts.
- Threshold boundary conditions.
- Terminated and inaccessible process handling.
- Non-blocking CPU process sampling.
- Unexpected error handling.

**Expected result:** 16 tests passed.

## 📊 Sample Output

A sample execution result is available here:

[View Sample Output](reports/sample_output.txt)

## 🚧 Development Roadmap

- [x] Stage 1: Linux environment and Python virtual environment setup
- [x] Stage 2: CPU, memory, disk, and process monitoring
- [x] Stage 3: Threshold-based system alerts
- [x] Stage 4: System activity logging
- [x] Stage 5: Continuous monitoring and Bash automation
- [x] Stage 6: Automated testing and reliability improvements
- [x] Stage 7: Project documentation

### Future Enhancements

- [ ] Enhanced monitoring reports
- [ ] Additional system metrics
- [ ] Further test coverage and improvements

## 💻 Development and Verification Commands

### Stage 1: Environment Setup

```bash
python3 --version
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Stage 2: System Monitoring

```bash
python src/monitor.py
```

### Stage 3: Threshold-Based Alerts

```bash
python src/monitor.py
```

### Stage 4: Logging

```bash
tail -f logs/system_monitor.log
```

### Stage 5: Automation

```bash
chmod +x scripts/run_monitor.sh
./scripts/run_monitor.sh
bash -n scripts/run_monitor.sh
```

### Stage 6: Testing and Reliability

```bash
python -m unittest tests/test_monitor.py -v
python -m pytest -v
python -m compileall src tests
git diff --check
```

### Stage 7: Documentation

```bash
cat README.md
```

## 🎯 Learning Objectives

Through this project, I gained practical experience in:

- Linux commands and system administration.
- Python-based system monitoring using psutil.
- CPU, memory, disk, and process management.
- Resource threshold configuration and alert generation.
- Logging and exception handling.
- Bash scripting and automation.
- Unit testing using unittest and pytest.
- Writing reliable and maintainable Python code.
- Git and GitHub version control.

## 👩‍💻 Author

**Himani S. Devadiga**

GitHub: [Himani-s-Devadiga](https://github.com/Himani-s-Devadiga)

---

*This project demonstrates practical experience in Linux system monitoring, Python programming, process management, automation, and automated testing.*
