# 🛰️ AutoRecon — Automated Reconnaissance Tool

**Author:** Dilshad ([@cool5102](https://github.com/cool5102))  
**Category:** Python Cybersecurity / Network Automation  

---

## 🔍 Overview

AutoRecon is a Python-based reconnaissance automation tool that gathers information about a **domain or IP address** using:

- `whois` → Registration and ownership info  
- `dig` → DNS record lookup (A, MX, NS)  
- `nmap` *(optional)* → Top-20 port scan  

The tool automatically saves results into timestamped reports under the `/results/` directory.

---

## ⚙️ Features
✅ WHOIS lookup for domain registration info  
✅ DIG lookup for DNS records (A, MX, NS)  
✅ Optional Nmap scan for top 20 ports  
✅ Saves all results in organized report files  
✅ Works on Windows, Linux, and macOS  

---

## 🧠 Requirements

You need the following installed on your system:

### 🪟 **Windows**
| Tool | How to Install |
|------|----------------|
| **Python 3.x** | [Download](https://www.python.org/downloads/) |
| **Chocolatey** | Run this in **Administrator PowerShell:**<br>`Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))` |
| **WHOIS** | `choco install whois -y` |
| **DIG** | `choco install bind-toolsonly -y` |
| **Nmap** *(optional)* | `choco install nmap -y` |

After installing BIND tools, add them to your PATH if needed:


💡 Troubleshooting

Error: 'whois' is not recognized
→ Install it using choco install whois -y or sudo apt install whois

Error: 'dig' is not recognized
→ Install via choco install bind-toolsonly -y or sudo apt install dnsutils

Error: 'nmap' not found
→ Install via choco install nmap -y or sudo apt install nmap

⚠️ Disclaimer

This tool is made for educational and authorized security testing only.
Never use it on systems you don’t own or have explicit permission to test.
