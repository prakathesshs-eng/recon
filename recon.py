import socket
import sys#importing things
if len(sys.argv) < 2:
    print("Please provide an IP address.")# example :use python recon.py 192.168.1.1
    sys.exit()
target_ip = sys.argv[1]
print("Starting scan on target:", target_ip)
print("---------------------------------")
ports_to_check = [21, 22, 80, 443]
for port in ports_to_check:#scanning loop
    network_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    connection_result = network_socket.connect_ex((target_ip, port))
    if connection_result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is CLOSED")
    network_socket.close()
print("--------------")
print("Scan finished.")