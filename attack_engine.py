import random
import time
from datetime import datetime

ATTACK_TYPES = ["Normal", "DoS", "SQLi", "BruteForce"]

def generate_live_log():
    attack = random.choice(ATTACK_TYPES)

    base_log = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "src_ip": f"192.168.1.{random.randint(2,200)}",
        "dest_ip": "192.168.1.10",
        "dest_domain": "internal.local",
        "status": "success"
    }

    if attack == "DoS":
        base_log["src_ip"] = "10.0.0.99"

    if attack == "SQLi":
        base_log["url"] = "/login.php?id=1' OR '1'='1"
        base_log["status"] = "failed"

    if attack == "BruteForce":
        base_log["status"] = "failed"

    base_log["attack_type"] = attack

    return base_log
