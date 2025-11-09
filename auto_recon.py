import subprocess
import argparse
import datetime
import os
import sys
import shutil  # ✅ Added this import

def run_cmd(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return result.stdout.strip() or result.stderr.strip()
    except Exception as e:
        return f"Error running {cmd}: {e}"

def whois_lookup(target):
    return run_cmd(f"whois {target}")

def dig_lookup(target):
    sections = []
    for record in ["A", "MX", "NS"]:
        out = run_cmd(f"dig {target} {record} +short")
        sections.append(f"\n--- {record} RECORDS ---\n{out if out else 'No data'}")
    return "\n".join(sections)

def nmap_scan(target):
    return run_cmd(f"nmap -Pn -T4 --top-ports 20 {target}")

def save_report(target, content):
    os.makedirs("results", exist_ok=True)
    filename = f"results/recon_{target}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return filename

def main():
    parser = argparse.ArgumentParser(description="AutoRecon - Domain/IP reconnaissance tool")
    parser.add_argument("target", help="Domain or IP to analyze")
    parser.add_argument("--nmap", action="store_true", help="Include nmap top-20 port scan")
    args = parser.parse_args()

    if not shutil.which("whois"):
        print("[-] 'whois' command not found. Install it first (apt install whois / choco install whois).")
        sys.exit(1)

    print(f"[+] Running recon on: {args.target}\n")
    report = [f"=== AutoRecon Report ===\nTarget: {args.target}\n"]

    print("[+] Running WHOIS lookup...")
    report.append("\n\n--- WHOIS ---\n" + whois_lookup(args.target))

    print("[+] Running DIG lookup...")
    report.append("\n\n--- DIG ---\n" + dig_lookup(args.target))

    if args.nmap:
        print("[+] Running Nmap scan...")
        report.append("\n\n--- NMAP ---\n" + nmap_scan(args.target))

    print("\n[+] Saving report...")
    filename = save_report(args.target, "\n".join(report))
    print(f"[+] Report saved to {filename}")

if __name__ == "__main__":
    main()
