import platform
import psutil


def na_gb(bajty: int) -> float:
    return round(bajty / (1024 ** 3), 1)


cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory()
disk = psutil.disk_usage("C:\\")

ram_total_gb = na_gb(ram.total)
ram_percent = round(ram.percent, 1)

disk_free_gb = na_gb(disk.free)
disk_total_gb = na_gb(disk.total)

system_name = platform.system()
system_release = platform.release()

print(f"Zużycie CPU: {cpu}%")
print(f"RAM: {ram_total_gb} GB, zajęte: {ram_percent}%.")
print(f"Dysk C: wolne {disk_free_gb} GB z {disk_total_gb} GB.")
print(f"System: {system_name} {system_release}")