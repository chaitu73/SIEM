import random
import time

# --------------------------------------
# NORMAL TRAFFIC
# --------------------------------------

def generate_normal_logs():
    return [
        {
            "timestamp": "2026-02-10T10:20:00",
            "src_ip": "192.168.1.10",
            "dest_ip": "8.8.8.8",
            "dest_domain": "google.com",
            "status": "success"
        }
    ]


# --------------------------------------
# DOS ATTACK SIMULATION
# --------------------------------------

def generate_dos_logs():
    logs = []
    for i in range(200):
        logs.append({
            "timestamp": f"2026-02-10T10:20:{i%60:02d}",
            "src_ip": "10.0.0.99",
            "dest_ip": "192.168.1.10",
            "dest_domain": "internal-server.local",
            "status": "success"
        })
    return logs


# --------------------------------------
# SQL INJECTION SIMULATION
# --------------------------------------

def generate_sqli_logs():
    return [
        {
            "timestamp": "2026-02-10T10:20:00",
            "src_ip": "203.0.113.5",
            "dest_ip": "192.168.1.20",
            "dest_domain": "app.local",
            "url": "/login.php?id=1' OR '1'='1",
            "status": "failed"
        }
    ]


# --------------------------------------
# BRUTE FORCE SIMULATION
# --------------------------------------

def generate_bruteforce_logs():
    logs = []
    for i in range(20):
        logs.append({
            "timestamp": f"2026-02-10T10:21:{i:02d}",
            "src_ip": "198.51.100.77",
            "dest_ip": "192.168.1.50",
            "dest_domain": "auth.local",
            "status": "failed"
        })
    return logs


# --------------------------------------
# DETECTION ENGINE
# --------------------------------------

def detect_dos(logs):
    counter = {}
    for log in logs:
        ip = log.get("src_ip")
        counter[ip] = counter.get(ip, 0) + 1

    return [ip for ip, count in counter.items() if count > 100]


def detect_sql_injection(log):
    if "url" in log and "' OR '" in log["url"]:
        return True
    return False


def detect_bruteforce(logs):
    counter = {}
    for log in logs:
        if log.get("status") == "failed":
            ip = log.get("src_ip")
            counter[ip] = counter.get(ip, 0) + 1

    return [ip for ip, count in counter.items() if count > 10]
