import socket
import sys
from datetime import datetime
if len(sys.argv) == 2:
    target = sys.argv[1]
else:
    print("Usage: python scanner.py <IP_ADDRESS>")
    sys.exit()

# 2. Set up standard terminal colors for a hacker aesthetic
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"
print("-" * 50)
print(f"Scanning Target: {target}")
print(f"Time Started:    {str(datetime.now())}")
print("-" * 50)
ports = [21, 22, 23, 25, 53, 80, 110, 443, 3389, 8080]

try:
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) # Fast scan speed
        
        result = s.connect_ex((target, port))
        
        if result == 0:
            print(f"[{GREEN}OPEN{RESET}]  Port {port:<5} - Service active")
        else:
            print(f"[{RED}CLOSED{RESET}] Port {port:<5}")
            
        s.close()

except KeyboardInterrupt:
    print("\nExiting script.")
    sys.exit()
