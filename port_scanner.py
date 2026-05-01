import socket
import datetime
target = input("Enter target IP address to scan: ")
print(f"\nScanning {target}. . .")
print(f"Scan started at {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

open_ports = []

for port in range(1, 8085):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((target, port))
    if result == 0:
        open_ports.append(port)
        try:
            service =socket.getservbyport(port)
        except:
            service = "unknown"
        print(f"[OPEN] Port {port} ({service})")
    sock.close()

print(f"\n--- Scan Complete ---")
print(f"Host scanned: {target}")
print(f"Open ports found: {len(open_ports)}")

if open_ports:
    print(f"Open ports: {open_ports}")
else:
    print("No open ports found in random 1-1024")

with open("scan_report.txt", "w") as report:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report.write(f"--- Port Scan Report ---\n")
    report.write(f"Generated: {now}\n")
    report.write(f"Host scanned: {target}\n")
    report.write(f"Ports scanned: 1-8084\n\n")
    if open_ports:
        for port in open_ports:
            try:
                service = socket.getservbyport(port)
            except:
                servoce = "unknown"
            report.write(f"[OPEN] Port {port} ({service})\n")
    else:
        report.write("No open ports found\n")
    report.write(f"\nTotal open ports: {len(open_ports)}\n")
    report.write("--- Scan Complete ---\n")

print("Report saved to scan_report.txt")