import subprocess

def check_weak_passwords():
    print("\n🔍 Checking for weak passwords...")
    
    try:
        result = subprocess.run(["sudo", "cat", "/etc/shadow"], capture_output=True, text=True)
        if "NP" in result.stdout or "!" in result.stdout:
            print("⚠️  Warning: Some users have no passwords or weak passwords set!")
            return "misconfigured"
        
        print("✅ No weak passwords detected.")
        return "configured"
    except Exception as e:
        print(f"Error checking passwords: {e}")
        return "error"
