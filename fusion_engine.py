from collections import defaultdict
import time


# ----------------------------------------
# BRUTE FORCE DETECTION
# ----------------------------------------
def detect_bruteforce(logs, threshold=5, window=300):
    """
    threshold = failed attempts
    window = seconds (300 = 5 minutes)
    """

    current_time = time.time()
    failed_attempts = defaultdict(int)
    alerts = []

    for log in logs:
        try:
            if log.get("event_type") == "login" and log.get("status") == "failed":
                timestamp = float(log.get("timestamp", current_time))

                # Only count attempts inside time window
                if current_time - timestamp <= window:
                    ip = log.get("ip", "unknown")
                    failed_attempts[ip] += 1
        except:
            continue

    for ip, count in failed_attempts.items():
        if count >= threshold:
            alerts.append({
                "ip": ip,
                "attempts": count
            })

    return alerts


# ----------------------------------------
# DOS DETECTION
# ----------------------------------------
def detect_dos(logs, threshold=20, window=10):
    """
    threshold = requests
    window = seconds
    """

    request_counter = defaultdict(list)
    alerts = []
    current_time = time.time()

    for log in logs:
        try:
            ip = log.get("ip", "unknown")
            timestamp = float(log.get("timestamp", current_time))
            request_counter[ip].append(timestamp)
        except:
            continue

    for ip, timestamps in request_counter.items():

        recent_requests = [
            t for t in timestamps
            if current_time - t <= window
        ]

        if len(recent_requests) >= threshold:
            alerts.append({
                "ip": ip,
                "requests": len(recent_requests)
            })

    return alerts