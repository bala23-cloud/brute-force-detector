import subprocess
import re
from collections import defaultdict

def get_ssh_logs():
    """Fetch SSH logs from system journal (works on Kali Linux)."""
    cmd = ["journalctl", "-u", "ssh", "--no-pager", "--no-hostname"]
    output = subprocess.check_output(cmd).decode("utf-8", errors="ignore")
    return output.split("\n")


def analyze_logs(lines):
    failed_attempts = []
    successful_attempts = []
    brute_force_ips = defaultdict(int)

    ip_pattern = re.compile(r"(\d+\.\d+\.\d+\.\d+)")

    for line in lines:
        # Detect FAILED login
        if "Failed password" in line:
            failed_attempts.append(line)
            ip_match = ip_pattern.search(line)
            if ip_match:
                brute_force_ips[ip_match.group()] += 1

        # Detect SUCCESS login
        if "Accepted password" in line:
            successful_attempts.append(line)

    return failed_attempts, successful_attempts, brute_force_ips


def detect_bruteforce(brute_force_ips):
    """Find IPs with more than 5 failed attempts."""
    attackers = {ip: count for ip, count in brute_force_ips.items() if count > 5}
    return attackers


# --------------------------
# Main Program Execution
# --------------------------
print("\nFetching SSH logs...")

lines = get_ssh_logs()
failed, success, fail_ips = analyze_logs(lines)
attackers = detect_bruteforce(fail_ips)

print("\n==============================")
print("  FAILED LOGIN ATTEMPTS")
print("==============================")
for f in failed:
    print(f)

print("\n==============================")
print("  SUCCESSFUL LOGIN ATTEMPTS")
print("==============================")
for s in success:
    print(s)

print("\n==============================")
print("  BRUTE FORCE ATTACK DETECTED")
print("==============================")

if attackers:
    for ip, count in attackers.items():
        print(f"[!] IP: {ip} - {count} failed attempts (!!!)")
else:
    print("No brute-force activity detected.")

print("\nDone.")
