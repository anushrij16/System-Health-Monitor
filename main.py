import psutil
import platform

print("===== SYSTEM HEALTH MONITOR =====")

print("OS:", platform.system())
print("CPU Usage:", psutil.cpu_percent(interval=1), "%")
print("RAM Usage:", psutil.virtual_memory().percent, "%")
print("Disk Usage:", psutil.disk_usage("C:\\").percent, "%")

battery = psutil.sensors_battery()

if battery:
    print("Battery:", battery.percent, "%")

if psutil.virtual_memory().percent > 80:
    print("Warning: High RAM Usage!")
else:
    print("RAM Status: Normal")