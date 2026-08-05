import socket
import json
import time
from concurrent.futures import ThreadPoolExecutor

# --- CONFIGURATION ---
TARGET_HOST = "scanme.nmap.org"  
START_PORT = 1
END_PORT = 500             
MAX_THREADS = 50           
TIMEOUT = 1.0              
OUTPUT_FILE = "scan_results.json"


def scan_port(ip: str, port: int) -> dict:
    """Attempts to connect to a specific TCP port."""
    result = {"port": port, "status": "closed"}
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(TIMEOUT)
    
    try:
        response = s.connect_ex((ip, port))
        if response == 0:
            result["status"] = "open"
    except Exception as e:
        result["status"] = f"error: {str(e)}"
    finally:
        s.close()
        
    return result


def run_scanner():
    print(f"[*] Starting Multi-Threaded Port Scanner...")
    
    try:
        target_ip = socket.gethostbyname(TARGET_HOST)
        print(f"[*] Target resolved: {TARGET_HOST} ({target_ip})")
    except socket.gaierror:
        print(f"[!] Error: Could not resolve hostname '{TARGET_HOST}'.")
        return

    print(f"[*] Scanning ports {START_PORT} to {END_PORT} using {MAX_THREADS} threads...\n")
    
    start_time = time.time()
    open_ports = []
    all_results = []

    ports_to_scan = range(START_PORT, END_PORT + 1)
    
    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = [executor.submit(scan_port, target_ip, port) for port in ports_to_scan]
        
        for future in futures:
            res = future.result()
            all_results.append(res)
            if res["status"] == "open":
                open_ports.append(res["port"])
                print(f"[+] Port {res['port']:5d} : OPEN")

    elapsed_time = round(time.time() - start_time, 2)

    print("-" * 50)
    print(f"[*] Scan completed in {elapsed_time} seconds.")
    print(f"[*] Open Ports Found: {len(open_ports)}")
    if open_ports:
        print(f"[*] List of Open Ports: {open_ports}")
    print("-" * 50)

    report = {
        "target": TARGET_HOST,
        "target_ip": target_ip,
        "ports_scanned": f"{START_PORT}-{END_PORT}",
        "scan_duration_seconds": elapsed_time,
        "open_ports_count": len(open_ports),
        "open_ports": open_ports,
        "details": [r for r in all_results if r["status"] == "open"]
    }

    with open(OUTPUT_FILE, "w") as f:
        json.dump(report, f, indent=4)
        
    print(f"[*] Results saved to '{OUTPUT_FILE}' successfully!")


if __name__ == "__main__":
    run_scanner()
