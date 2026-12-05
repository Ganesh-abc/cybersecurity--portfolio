
import csv
from collections import Counter

LOG_FILE = "sample.log"
OUTPUT_FILE = "report.csv"

failed_ips = Counter()
total_failed = 0
total_success = 0

with open(LOG_FILE, "r") as file:
    for line in file:

        if "Failed password" in line:
            total_failed += 1
            ip = line.strip().split()[-1]
            failed_ips[ip] += 1

        elif "Accepted password" in line:
            total_success += 1

print("\n===== SECURITY LOG REPORT =====")
print("Failed logins:", total_failed)
print("Successful logins:", total_success)

print("\nFailed login attempts by IP:")

for ip, count in failed_ips.items():
    print(ip, ":", count)

    if count >= 3:
        print("WARNING: Repeated failed login attempts!")

with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["IP Address", "Failed Attempts"])

    for ip, count in failed_ips.items():
        writer.writerow([ip, count])

print("\nCSV report generated:", OUTPUT_FILE)
