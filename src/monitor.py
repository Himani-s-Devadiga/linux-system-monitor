
import psutil

def get_system_metrics():
     """Collect CPU,memory and disk usage."""

     cpu_usage=psutil.cpu_percent(interval=1)
     memory_usage=psutil.virtual_memory().percent
     disk_usage=psutil.disk_usage("/").percent

     print("\n====SYSTEM MONITOR ===")
     print(f"CPU usuage:{cpu_usage}%")
     print(f"Memory usage:{memory_usage}%")
     print(f"Disk usage:{disk_usage}%")


def get_top_processes():
     processes=[]
     cpu_processes=[]
     for process in psutil.process_iter(["pid","name"]):
         try:
              pid = process.info["pid"]
              name=process.info["name"]
              memory=process.memory_percent()
              cpu=process.cpu_percent(interval=0.1)

              processes.append((pid,name,memory))
              cpu_processes.append((pid,name,cpu))
             
         except (psutil.NoSuchProcess,psutil.AccessDenied):
             continue

     processes.sort(key=lambda x:x[2],reverse=True)

     print("\n====== TOP 5 MEMORY-CONSUMING PROCESS =======")

     for pid,name,memory in processes[:5]:
         print(f"PID : {pid}|Name:{name}|Memory:{memory:.2f}%")

     cpu_processes.sort(key=lambda x:x[2],reverse=True)

     print("\n===== TOP 5 CPU-CONSUMING PROCESSES =====")

     for pid,name,cpu in cpu_processes[:5]:
          print(f"PID: {pid}|Name:{name}| CPU:{cpu:2f}%")

if  __name__=="__main__":
     get_system_metrics()
     get_top_processes()

