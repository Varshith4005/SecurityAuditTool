import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
from checks.firewall_check import check_firewall
from checks.ssh_check import check_ssh_config
from checks.password_check import check_weak_passwords
from checks.outdated_packages_check import check_outdated_packages
from checks.running_processes_check import check_suspicious_processes
from checks.check_open_ports import check_open_ports
from checks.check_rootkits import check_rootkits
from checks.check_unused_accounts import check_unused_accounts
from fixes.firewall_fix import apply_firewall_fixes
from fixes.ssh_fix import apply_ssh_fixes
from fixes.password_fix import fix_weak_passwords
from fixes.outdated_packages_fix import fix_outdated_packages
from fixes.running_processes_fix import fix_suspicious_processes
from fixes.fix_open_ports import fix_open_ports
from fixes.fix_rootkits import fix_rootkits
from fixes.fix_unused_accounts import fix_unused_accounts
from utils.security_log import log_event

SECURITY_CHECKS = {
    "Firewall": (check_firewall, apply_firewall_fixes),
    "SSH Configuration": (check_ssh_config, apply_ssh_fixes),
    "Weak Passwords": (check_weak_passwords, fix_weak_passwords),
    "Outdated Packages": (check_outdated_packages, fix_outdated_packages),
    "Suspicious Processes": (check_suspicious_processes, fix_suspicious_processes),
    "Open Ports": (check_open_ports, fix_open_ports),
    "Rootkit Detection": (check_rootkits, fix_rootkits),
    "Unused User Accounts": (check_unused_accounts, fix_unused_accounts),
}

class SecurityAuditGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Security Audit Tool")
        self.root.geometry("600x500")
        
        self.theme_var = tk.StringVar(value="light")

        self.check_vars = {}
        self.check_buttons_frame = tk.Frame(root)
        self.check_buttons_frame.pack()

        for check in SECURITY_CHECKS.keys():
            var = tk.BooleanVar()
            self.check_vars[check] = var
            check_button = tk.Checkbutton(self.check_buttons_frame, text=check, variable=var)
            check_button.pack(anchor="w")
        
        self.run_button = tk.Button(root, text="▶ Run Security Audit", command=self.run_audit)
        self.run_button.pack(pady=10)
        
        self.progress_bar = ttk.Progressbar(root, length=300, mode="determinate")
        self.progress_bar.pack(pady=10)

        self.log_output = scrolledtext.ScrolledText(root, height=10, wrap=tk.WORD)
        self.log_output.pack(padx=10, pady=10, fill="both", expand=True)
        
        self.theme_toggle = tk.Checkbutton(root, text="Dark Mode", variable=self.theme_var, onvalue="dark", offvalue="light", command=self.toggle_theme)
        self.theme_toggle.pack(pady=5)
        
        self.set_theme("light")

    def log_message(self, message):
        self.log_output.insert(tk.END, message + "\n")
        self.log_output.yview(tk.END)
        log_event(message)

    def run_audit(self):
        selected_checks = [name for name, var in self.check_vars.items() if var.get()]
        if not selected_checks:
            messagebox.showwarning("Warning", "Select at least one check to run.")
            return

        self.run_button.config(state=tk.DISABLED)
        self.log_output.delete(1.0, tk.END)
        self.progress_bar["value"] = 0

        threading.Thread(target=self.perform_audit, args=(selected_checks,), daemon=True).start()

    def perform_audit(self, selected_checks):
        step = 100 / len(selected_checks)
        issues_found = []
        for check_name in selected_checks:
            time.sleep(2)
            
            check_function, fix_function = SECURITY_CHECKS[check_name]
            status = check_function()
            
            if status == "misconfigured":
                self.log_message(f"❌ {check_name} issue detected!")
                issues_found.append((check_name, fix_function))
            else:
                self.log_message(f"✅ {check_name} is secure.")
            
            self.progress_bar["value"] += step
            self.root.update_idletasks()
        
        self.ask_for_fix(issues_found)
        self.progress_bar["value"] = 100

    def ask_for_fix(self, issues_found):
        if not issues_found:
            messagebox.showinfo("No Issues", "No security issues detected.")
            self.run_button.config(state=tk.NORMAL)
            return

        for check_name, fix_function in issues_found:
            apply_fix = messagebox.askyesno("Apply Fix", f"{check_name} issue detected! Do you want to fix it?")
            if apply_fix:
                fix_function()
                self.log_message(f"✅ Fix applied for {check_name}!")

        self.run_button.config(state=tk.NORMAL)
    
    def toggle_theme(self):
        self.set_theme(self.theme_var.get())
    
    def set_theme(self, theme):
        if theme == "dark":
            self.root.configure(bg="#2E2E2E")
            self.log_output.configure(bg="#3C3F41", fg="white")
        else:
            self.root.configure(bg="white")
            self.log_output.configure(bg="white", fg="black")

if __name__ == "__main__":
    root = tk.Tk()
    app = SecurityAuditGUI(root)
    root.mainloop()