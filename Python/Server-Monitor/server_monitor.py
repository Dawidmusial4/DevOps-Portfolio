print("==========================")
print("  SERVER MONITORING TOOL")
print("==========================")

print("Starting monitoring system...")

import random
import datetime
import os

check_id = random.randint(1000,9999)

now = datetime.datetime.now()

print("Check ID:", check_id)
print("Check time:", now)
print("Working directory:", os.getcwd())



try:
	cpu_usage = int(input("Enter server CPU usage (%): "))

	if cpu_usage < 0 or cpu_usage > 100:
		raise ValueError("cpu usage must be 0 and 100")

except ValueError as error:
	print("Invalid input:", error)
	exit()



if cpu_usage <=60:
	status = "Healthy"
elif cpu_usage <=80:
	status = "Warning"
else:
	status = "Critical"

print("Server status:", status)

with open("server_report.txt", "a") as file:
	file.write(f"Check ID: {check_id}\n")
	file.write(f"Check time: {now}\n")
	file.write(f"CPU usage: {cpu_usage}%\n")
	file.write(f"Server status: {status}\n")
	file.write("-------------------------\n")

print("Monitoring report saved!")

