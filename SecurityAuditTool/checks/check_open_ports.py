import subprocess

def check_open_ports():
    """Detects open network ports."""
    try:
        result = subprocess.run(["netstat", "-tuln"], capture_output=True, text=True)
        open_ports = [line for line in result.stdout.split("\n") if "LISTEN" in line]
        return "misconfigured" if open_ports else "secure"
    except Exception:
        return "error"
