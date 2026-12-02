
# Linux System Monitoring & Alert Tool
## Project Development Progress

### Stage 1 — Environment Setup
**Status: Completed**

- Set up Ubuntu on Windows Subsystem for Linux 2 (WSL2).
- Created and activated a Python virtual environment.
- Installed and tested the `psutil` library.
- Created the project directory structure.

**Tools used:**
- Ubuntu Linux
- WSL2
- Python 3
- pip
- psutil

### Stage 2 — System Monitoring
**Status: Completed**

Implemented system monitoring using Python and psutil.

**Features implemented:**

1. CPU Usage Monitoring
   - Retrieves CPU utilization percentage.

2. RAM Usage Monitoring
   - Retrieves virtual memory utilization.

3. Disk Usage Monitoring
   - Retrieves disk utilization of the root filesystem.

4. Top 5 Memory-Consuming Processes
   - Identifies processes using the highest memory percentage.

5. Top 5 CPU-Consuming Processes
   - Identifies processes with the highest CPU utilization.

**Execution:**
```bash
python src/monitor.py
```

**Sample Output:**
See `reports/sample_output.txt`.

### Stage 3 — Threshold-Based Alerts
**Status: Pending**

Planned tasks:
- Define CPU, memory and disk usage thresholds.
- Implement warning and critical alerts.
- Test threshold conditions.

---
