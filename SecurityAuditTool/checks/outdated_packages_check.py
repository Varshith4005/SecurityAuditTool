import subprocess

def check_outdated_packages():
    print("\n🔍 Checking for outdated packages...")
    
    try:
        result = subprocess.run(["sudo", "apt", "list", "--upgradable"], capture_output=True, text=True)
        updates = result.stdout.split("\n")

        if len(updates) > 1:
            print("⚠️  Warning: Some packages are outdated!")
            for pkg in updates[1:5]:  # Show first 5 outdated packages
                print(f"   → {pkg}")
            return "misconfigured"
        
        print("✅ All packages are up-to-date.")
        return "configured"
    except Exception as e:
        print(f"Error checking outdated packages: {e}")
        return "error"
