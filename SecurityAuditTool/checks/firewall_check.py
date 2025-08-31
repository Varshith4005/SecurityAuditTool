import subprocess

def check_firewall():
    print("\n🔍 Checking Firewall Status...")
    result = subprocess.run(["sudo", "ufw", "status"], capture_output=True, text=True)

    if "inactive" in result.stdout:
        print("⚠️  Warning: Firewall is disabled!")
        return "misconfigured"

    print("✅ Firewall is active.")
    return "configured"
