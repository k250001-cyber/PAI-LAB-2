logs = ["INFO", "ERROR", "WARNING", "INFO", "ERROR", "INFO", "WARNING", "INFO", "ERROR"]

log_counts = {}

for log in logs:
    if log in log_counts:
        log_counts[log] += 1
    else:
        log_counts[log] = 1

print("Log counts:", log_counts)
print("Log types:", list(log_counts.keys()))

most_frequent = max(log_counts, key=log_counts.get)
print("Most frequent log:", most_frequent)