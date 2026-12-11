import socket
import termcolor
from colorama import Fore, Back, Style, just_fix_windows_console

def scan_port(ipaddress, port):
    try:
        sock = socket.socket()
        sock.connect((ipaddress, port))
        print("[+] Port Opened : " + str(port))
        sock.close()
    except:
        print("[-] Port Closed : " + str(port))


def read_multiple_ports(targets, ports):
    print("\nScanning multiple ports...")
    for port in ports.split(','):
        scan_port(targets, port)

def read_multiple_ips(targets, port):
    print("\nScanning multiple Ips...")
    for ip_addr in targets.split(','):
        scan_port(ip_addr, port)

def scan_ports_range(ipaddress, ports):
    print("\nScanning ports in 1 to ...")
    for port in range(1, ports+1):
        scan_port(ipaddress, port)

def get_inputs():
    targets = input("\nEnter targer Ip addresses to scan : ")
    ports = int(input("Enter ports to Scan: "))
    isRange = input("Do you want to scan all ports from 1 to " + str(ports) +" [y/n] ? : ")

    if isRange == "y":
        scan_ports_range(targets, ports)
    else:
        if ',' in targets:
            read_multiple_ips(targets, ports)
        else:
            scan_port(targets, ports)

    get_inputs()


get_inputs()