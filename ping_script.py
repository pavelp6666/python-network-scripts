import os
import platform

host = input("Enter IP or hostname to ping: ")

# Detect OS for correct ping parameter
param = "-n" if platform.system().lower() == "windows" else "-c"

command = f"ping {param} 4 {host}"

print(f"\nRunning: {command}\n")

response = os.system(command)

if response == 0:
    print("\nHost is reachable")
else:
    print("\nHost is unreachable")
