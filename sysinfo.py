import platform
import psutil

cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory()
disk = psutil.disk_usage("C:\\")

ram_total_gb = round(ram.total / (1024 ** 3), 1)
ram_percent = round(ram.percent, 1)

disk_free_gb = round(disk.free / (1024 ** 3), 1)
disk_total_gb = round(disk.total / (1024 ** 3), 1)

print(f"Zużycie CPU: {cpu}%")
print(f"RAM: {ram_total_gb} GB, zajęte: {ram_percent}%.")
print(f"Dysk C: wolne {disk_free_gb} GB z {disk_total_gb} GB.")
print(platform.system())
print(platform.release())