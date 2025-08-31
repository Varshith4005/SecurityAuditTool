import subprocess

def check_rootkits():
    """Runs rkhunter to detect rootkits."""
    try:
        result = subprocess.run(["rkhunter", "--check", "--sk"], capture_output=True, text=True)
        if "Warning" in result.stdout or "Found" in result.stdout:
            return "misconfigured"
        return "secure"
    except Exception:
        return "error"
