import socket
import termcolor

def scan_ports_range(ipaddress, ports):
    for port in range(1, ports):
        scan_port(scan_port(ipaddress, port))

def scan_port(ipaddress, port):
    try:
        sock = socket.socket()
        sock.connect((ipaddress, port))
        print("[+] Port Opened : " + str(port))
        sock.close()
    except:
        print("[-] Port Closed : " + str(port))
    get_inputs()

def read_multiple_ips(targets, port):
    print("\nScanning multiple ports...")
    for ip_addr in targets.split(','):
        scan_port(ip_addr, port)

def read_multiple_ports(targets, ports):
    print("\nScanning multiple ports...")
    for port in ports.split(','):
        scan_port(targets, port)

def get_inputs():
    targets = input("\nEnter targer Ip addresses to scan : ")
    ports = int(input("\nEnter ports to Scan: "))

    if ',' in targets:
        read_multiple_ips(targets, ports)
    elif ',' in ports:
        read_multiple_ports(targets, ports)
    else:
        scan_port(targets, ports)

get_inputs()
