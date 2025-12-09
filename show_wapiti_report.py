import subprocess
import webbrowser
from pathlib import Path

# ---------------------------------------------
# 1. TARGET: Your Google Gruyere Instance
# ---------------------------------------------
TARGET_URL = "https://google-gruyere.appspot.com/661858026464271139050104392058098807000/"

# ---------------------------------------------
# 2. OUTPUT REPORT NAME
# ---------------------------------------------
REPORT_NAME = "juice_wapiti_report.html"

# ---------------------------------------------
# 3. Run Wapiti
# ---------------------------------------------
def run_wapiti(url, report_name):
    print("[+] Running Wapiti scan...")

    command = [
        "wapiti",
        "-u", url,
        "-o", report_name,
        "-f", "html"
    ]

    try:
        subprocess.run(command, check=True)
        print("[+] Wapiti scan completed.")
    except Exception as e:
        print("[!] Error running Wapiti:", e)


# ---------------------------------------------
# 4. Find and open the report
# ---------------------------------------------
def open_report(report_name):
    report_path = Path(report_name)

    if report_path.is_file():
        print("[+] Report found:", report_path.resolve())
        print("[+] Opening report in your web browser...")
        webbrowser.open_new_tab(report_path.resolve().as_uri())
    else:
        print("[!] Report not found. Did Wapiti generate it?")


# ---------------------------------------------
# MAIN FLOW
# ---------------------------------------------
if __name__ == "__main__":
    run_wapiti(TARGET_URL, REPORT_NAME)
    open_report(REPORT_NAME)
