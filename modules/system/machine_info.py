import socket
import platform
import json
from datetime import datetime

class MachineInfo:
    def __init__(self):
        # Store machine hostname
        self.hostname = None

    def get_basic_info(self):
        # Get basic machine information
        try:
            self.hostname = socket.gethostname()
            ip = socket.gethostbyname(self.hostname)
            print(f"Hostname: {self.hostname}")
            print(f"IP: {ip}")
            return {'hostname': self.hostname, 'ip': ip}
        except Exception as e:
            print(f"Error: {e}")
            return None

    def get_remote_info(self, hostname):
        # Get IP address for remote hostname
        try:
            ip = socket.gethostbyname(hostname)
            print(f"{hostname} -> {ip}")
            return ip
        except Exception as e:
            print(f"Error: {e}")
            return None

    def get_system_info(self):
        # Get detailed system information
        info = {
            'platform': platform.platform(),
            'system': platform.system(),
            'release': platform.release(),
            'python_version': platform.python_version()
        }
        print("System Info:")
        for key, value in info.items():
            print(f"  {key}: {value}")
        return info

    def test_ports(self):
        # Test common network ports
        ports = [80, 443, 22, 21, 25]
        print("Port tests:")
        for port in ports:
            try:
                service = socket.getservbyport(port, 'tcp')
                print(f"  Port {port}: {service}")
            except OSError:
                print(f"  Port {port}: unknown")

    def save_info(self, filename="machine_info.json"):
        # Save machine information to JSON file
        try:
            data = {
                'timestamp': datetime.now().isoformat(),
                'hostname': self.hostname,
                'system_info': self.get_system_info()
            }
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"Saved to {filename}")
        except Exception as e:
            print(f"Save error: {e}")

    def run(self):
        # Main menu for machine information
        print("1. Basic Info 2. Remote Host 3. System Info 4. Port Test 5. Save")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            self.get_basic_info()
        elif choice == '2':
            hostname = input("Hostname: ").strip()
            if hostname:
                self.get_remote_info(hostname)
        elif choice == '3':
            self.get_system_info()
        elif choice == '4':
            self.test_ports()
        elif choice == '5':
            self.save_info()
        