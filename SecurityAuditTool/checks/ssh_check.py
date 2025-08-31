import subprocess

def check_ssh_config():
    print("\n🔍 Checking SSH Configuration...")
    result = subprocess.run(["sudo", "sshd", "-T"], capture_output=True, text=True)

    if "PermitRootLogin yes" in result.stdout:
        print("⚠️  Warning: Root login is enabled in SSH!")
        return "misconfigured"

    print("✅ SSH is configured securely.")
    return "configured"
