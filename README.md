# 🖥️ Linux System Monitoring & Alert Tool

A Python-based system monitoring tool that tracks CPU usage, memory utilization, disk usage, and resource-intensive processes on a Linux system.

## 📌 Project Overview

The **Linux System Monitoring & Alert Tool** is a hands-on project developed to explore Linux system administration, Python-based system monitoring, and process management.

It uses the `psutil` Python library to collect system resource information and identify processes consuming the most CPU and memory.

## ✨ Features

- **CPU Monitoring:** Retrieves current CPU utilization.
- **Memory Monitoring:** Tracks RAM utilization.
- **Disk Monitoring:** Checks disk usage.
- **Top Memory-Consuming Processes:** Displays the top 5 processes by memory usage.
- **Top CPU-Consuming Processes:** Displays the top 5 processes by CPU usage.
- **Process Error Handling:** Handles processes that disappear or cannot be accessed during monitoring.

## 🛠️ Technologies Used

- Python
- Linux (Ubuntu on WSL2)
- psutil
- Git and GitHub
- Bash (planned for automation)

## 📂 Project Structure

```text
linux-system-monitor/
│
├── src/
│   └── monitor.py
│
├── reports/
│   └── sample_output.txt
│
├── docs/
│   └── project_progress.md
│
├── logs/
├── tests/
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

Run the monitoring script:

```bash
python src/monitor.py
```

The program displays:

- CPU usage percentage
- Memory usage percentage
- Disk usage percentage
- Top 5 memory-consuming processes
- Top 5 CPU-consuming processes

## 📊 Sample Output

A sample execution result is available here:

[`reports/sample_output.txt`](reports/sample_output.txt)

## 🚧 Development Roadmap

- [x] Linux environment setup using WSL2
- [x] Python virtual environment setup
- [x] CPU, memory and disk monitoring
- [x] Top 5 memory-consuming process identification
- [x] Top 5 CPU-consuming process identification
- [ ] Threshold-based system alerts
- [ ] System activity logging
- [ ] Bash scripting and cron automation
- [ ] Unit testing and reliability improvements
- [ ] Enhanced reporting

## 🎯 Learning Objectives

Through this project, I aim to strengthen my understanding of:

- Linux commands and system administration
- Python system programming
- Process monitoring and resource management
- Exception handling
- Automation and monitoring workflows
- Git and GitHub version control

## 👩‍💻 Author

**Himani S. Devadiga**

GitHub: [Himani-s-Devadiga](https://github.com/Himani-s-Devadiga)

---

*This project is currently under active development. New features and documentation will be added progressively.*
