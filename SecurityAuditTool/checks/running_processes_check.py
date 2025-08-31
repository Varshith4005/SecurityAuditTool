import subprocess

SUSPICIOUS_PROCESSES = ["minerd", "klogd", "netcat", "nc", "nmap"]

def check_suspicious_processes():
    print("\n🔍 Checking for suspicious processes...")

    try:
        result = subprocess.run(["ps", "aux"], capture_output=True, text=True)
        processes = result.stdout.lower()

        found = [proc for proc in SUSPICIOUS_PROCESSES if proc in processes]

        if found:
            print("⚠️  Warning: Suspicious processes detected!")
            for proc in found:
                print(f"   → {proc} is running!")
            return "misconfigured"

        print("✅ No suspicious processes found.")
        return "configured"
    except Exception as e:
        print(f"Error checking processes: {e}")
        return "error"
