import os
import psutil
import logging
import time

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/system_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_system_metrics():
    """Collect CPU, memory and disk usage."""

    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage("/").percent

    print("\n==== SYSTEM MONITOR ====")
    print(f"CPU usage: {cpu_usage}%")
    print(f"Memory usage: {memory_usage}%")
    print(f"Disk usage: {disk_usage}%")

    logging.info(f"CPU Usage: {cpu_usage}%")
    logging.info(f"Memory Usage: {memory_usage}%")
    logging.info(f"Disk Usage: {disk_usage}%")
    return {
        "cpu": cpu_usage,
        "memory": memory_usage,
        "disk": disk_usage
    }


def check_thresholds(metrics):
    """Check system metrics and generate alerts."""

    thresholds = {
        "cpu": {"warning": 80, "critical": 95},
        "memory": {"warning": 80, "critical": 95},
        "disk": {"warning": 90, "critical": 98}
    }

    print("\n===== SYSTEM ALERTS =====")

    for metric, value in metrics.items():

        warning = thresholds[metric]["warning"]
        critical = thresholds[metric]["critical"]

        if value >= critical:
            print(f"CRITICAL: {metric.upper()} usage is {value}%")
            logging.critical(f"{metric.upper()} usage is {value}%")

        elif value >= warning:
            print(f"WARNING: {metric.upper()} usage is {value}%")
            logging.warning(f"{metric.upper()} usage is {value}%")

        else:
            print(f"NORMAL: {metric.upper()} usage is {value}%")
            logging.info(f"{metric.upper()} usage is normal at {value}%")

def get_top_processes():
     processes=[]
     cpu_processes=[]
     for process in psutil.process_iter(["pid","name"]):
         try:
              pid = process.info["pid"]
              name = process.info["name"]
              memory = process.memory_percent()
              cpu = process.cpu_percent(interval=None)

              processes.append((pid, name, memory))
              cpu_processes.append((pid, name, cpu))

         except (psutil.NoSuchProcess, psutil.AccessDenied):
             continue

         except Exception as error:
             logging.exception(
                 f"Unexpected error while monitoring process: {error}"
             )
             continue

     processes.sort(key=lambda x:x[2],reverse=True)

     print("\n====== TOP 5 MEMORY-CONSUMING PROCESS =======")

     for pid,name,memory in processes[:5]:
         print(f"PID : {pid}|Name:{name}|Memory:{memory:.2f}%")

     cpu_processes.sort(key=lambda x:x[2],reverse=True)

     print("\n===== TOP 5 CPU-CONSUMING PROCESSES =====")

     for pid,name,cpu in cpu_processes[:5]:
          print(f"PID: {pid}|Name:{name}| CPU:{cpu:.2f}%")

if __name__ == "__main__":
    try:
        while True:
            metrics = get_system_metrics()
            check_thresholds(metrics)
            get_top_processes()

            print("\nNext monitoring cycle in 5 seconds...")
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nSystem monitoring stopped by user.")
        logging.info("System monitoring stopped by user.")
