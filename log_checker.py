# Simple Log Checker
# Author: Romain Peiffer
# Purpose: Basic log analysis placeholder

import os

SUSPICIOUS_KEYWORDS = ["ERROR", "WARNING", "FAILED", "UNAUTHORIZED"]

def check_logs(file_path):
    try:
        with open(file_path, "r") as log_file:
            lines = log_file.readlines()

        print("Suspicious log entries:\n")

        for line in lines:
            for keyword in SUSPICIOUS_KEYWORDS:
                if keyword in line.upper():
                    print(line.strip())
                    break

    except FileNotFoundError:
        print("Log file not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "sample.log")
    check_logs(log_path)