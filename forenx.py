import os
import hashlib
from datetime import datetime

REPORT_FILE = "reports/forensic_report.txt"

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except:
        return "ACCESS_DENIED"

def scan_directory(path):
    with open(REPORT_FILE, "w") as report:
        report.write("FORENX DIGITAL FORENSIC REPORT\n")
        report.write(f"Scan Time: {datetime.now()}\n\n")

        for root, dirs, files in os.walk(path):
            for file in files:
                full_path = os.path.join(root, file)
                size = os.path.getsize(full_path)
                modified = datetime.fromtimestamp(os.path.getmtime(full_path))
                file_hash = calculate_hash(full_path)

                report.write(f"File: {full_path}\n")
                report.write(f"Size: {size} bytes\n")
                report.write(f"Last Modified: {modified}\n")
                report.write(f"SHA256: {file_hash}\n")
                report.write("-" * 50 + "\n")

    print("[+] Forensic analysis completed.")
    print(f"[+] Report saved at {REPORT_FILE}")

if __name__ == "__main__":
    target = input("Enter directory path for forensic analysis: ")
    scan_directory(target)
