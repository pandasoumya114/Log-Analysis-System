import os
from collections import Counter

# -----------------------------
# Configuration
# -----------------------------
MAX_FILE_SIZE_MB = 100
LOG_FILE = "access.log"  # log file should be in same folder

# -----------------------------
# Utility Functions
# -----------------------------
def is_valid_file(file_path):
    """Check if the file exists and is within the size limit."""
    if not os.path.exists(file_path):
        print(f"❌ File '{file_path}' not found.")
        return False

    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        print(f"❌ File size ({size_mb:.2f} MB) exceeds 100 MB limit.")
        return False

    return True


def parse_log_line(line):
    """
    Parse a typical Apache/Nginx log line.
    Example:
    192.168.1.10 - - [24/Oct/2025:10:12:33 +0530] "GET /index.html HTTP/1.1" 200 2326
    """
    try:
        parts = line.split()
        if len(parts) < 9:
            return None, None, None, None

        ip = parts[0]
        method = parts[5].strip('"')
        url = parts[6]
        response_code = parts[8]
        return ip, method, url, response_code

    except Exception:
        return None, None, None, None


def analyze_log(file_path):
    """Analyze the log file and extract insights."""
    ip_counter = Counter()
    url_counter = Counter()
    response_counter = Counter()

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            ip, method, url, response_code = parse_log_line(line)
            if ip and response_code:
                ip_counter[ip] += 1
                url_counter[url] += 1
                response_counter[response_code] += 1

    return ip_counter, url_counter, response_counter


def display_top_results(counter, title, top_n=10):
    print(f"\n🔹 Top {top_n} {title}:")
    print("-" * 50)
    if not counter:
        print("No data found.")
        return
    for item, count in counter.most_common(top_n):
        print(f"{item:<30} {count} times")


# -----------------------------
# Main Program
# -----------------------------
def main():
    print("=== Log Analysis System ===")

    if not is_valid_file(LOG_FILE):
        return

    print("📊 Processing log file...")
    ip_data, url_data, response_data = analyze_log(LOG_FILE)

    display_top_results(ip_data, "IP Addresses")
    display_top_results(url_data, "URLs Accessed")
    display_top_results(response_data, "Response Codes")

    print("\n✅ Analysis Complete!")


if __name__ == "__main__":
    main()
