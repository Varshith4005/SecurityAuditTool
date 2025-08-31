import subprocess

def check_unused_accounts():
    """Checks for user accounts that haven't logged in for 90+ days."""
    try:
        result = subprocess.run(["lastlog", "-b", "90"], capture_output=True, text=True)
        if "Never logged in" in result.stdout:
            return "misconfigured"
        return "secure"
    except Exception:
        return "error"
