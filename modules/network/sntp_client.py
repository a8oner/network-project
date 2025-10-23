import socket
import struct
import time
import datetime

class SNTPClient:
    def __init__(self):
        # List of NTP servers to use
        self.ntp_servers = ['pool.ntp.org', 'time.nist.gov']

    def get_ntp_time(self, server):
        # Get time from NTP server
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            client.settimeout(10)
            
            packet = bytearray(48)
            packet[0] = 0x1b
            
            client.sendto(packet, (server, 123))
            data, address = client.recvfrom(1024)
            client.close()
            
            if len(data) < 48:
                return None
            
            transmit_timestamp = struct.unpack('!I', data[40:44])[0]
            transmit_fraction = struct.unpack('!I', data[44:48])[0]
            
            ntp_time = transmit_timestamp + (transmit_fraction / 2**32)
            system_time = ntp_time - 2208988800
            
            return system_time, server
        except:
            return None

    def compare_times(self, ntp_time):
        # Compare NTP time with local system time
        local_time = time.time()
        difference = abs(ntp_time - local_time)
        
        print(f"NTP: {datetime.datetime.fromtimestamp(ntp_time)}")
        print(f"Local: {datetime.datetime.fromtimestamp(local_time)}")
        print(f"Diff: {difference:.3f}s")
        
        if difference < 1.0:
            print("Status: SYNCHRONIZED")
        else:
            print("Status: NOT SYNCHRONIZED")

    def run(self):
        # Main menu for SNTP client
        print("1. Single Server 2. Multiple Servers")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            server = input("Server: ").strip() or "pool.ntp.org"
            result = self.get_ntp_time(server)
            if result:
                ntp_time, server_name = result
                self.compare_times(ntp_time)
            else:
                print("Failed to get time")
        elif choice == '2':
            for server in self.ntp_servers:
                result = self.get_ntp_time(server)
                if result:
                    ntp_time, server_name = result
                    print(f"Time from {server_name}")
                    self.compare_times(ntp_time)
                    break
            else:
                print("No server available")
        