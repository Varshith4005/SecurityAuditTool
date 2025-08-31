import hashlib
import os

MONITORED_FILES = ["/etc/passwd", "/etc/shadow", "/etc/ssh/sshd_config"]

KNOWN_HASHES = {
    "/etc/passwd": "your_known_hash_here",
    "/etc/shadow": "your_known_hash_here",
    "/etc/ssh/sshd_config": "your_known_hash_here"
}

def get_file_hash(file_path):
    
    if not os.path.exists(file_path):
        return None
    with open(file_path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def check_file_integrity():
    for file_path in MONITORED_FILES:
        current_hash = get_file_hash(file_path)
        if current_hash and current_hash != KNOWN_HASHES.get(file_path):
            return "misconfigured"
    return "secure"
